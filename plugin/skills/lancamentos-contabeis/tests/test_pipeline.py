import copy
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "movimentacoes-validas.json"
PLAN = ROOT / "tests" / "fixtures" / "plano-contas.csv"


def load_module(name, filename):
    path = ROOT / "scripts" / filename
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def fixture():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validator = load_module("validar_movimentacoes", "validar_movimentacoes.py")
        cls.classifier = load_module("classificar_movimentacoes", "classificar_movimentacoes.py")
        cls.ofx_validator = load_module("validar_ofx", "validar_ofx.py")
        cls.independent_validator = load_module(
            "validar_ofx_independente", "validar_ofx_independente.py"
        )
        cls.generator = load_module("gerar_ofx", "gerar_ofx.py")
        cls.reconciler = load_module("reconciliar_arquivos", "reconciliar_arquivos.py")
        cls.reporter = load_module("gerar_relatorio", "gerar_relatorio.py")

    def test_valid_payload_reconciles_totals_but_stays_pending(self):
        report = self.validator.validate_payload(fixture())
        self.assertEqual(report["movement_count"], 4)
        self.assertEqual(report["total_entries"], "150.00")
        self.assertEqual(report["total_exits"], "80.00")
        self.assertEqual(report["calculated_closing_balance"], "1070.00")
        self.assertEqual(report["difference"], "0.00")
        self.assertEqual(report["status"], "PENDENTE DE REVISAO")
        self.assertEqual(report["errors"], [])

    def test_missing_pdf_page_blocks_completion(self):
        payload = fixture()
        payload["movements"] = [
            movement for movement in payload["movements"] if movement["source_page"] == 1
        ]
        report = self.validator.validate_payload(payload)
        self.assertIn("Pagina(s) do extrato sem movimentacoes extraidas: 2", report["errors"])
        self.assertEqual(report["status"], "PENDENTE DE REVISAO")

    def test_duplicate_movement_is_reported(self):
        payload = fixture()
        payload["movements"].append(copy.deepcopy(payload["movements"][0]))
        report = self.validator.validate_payload(payload)
        self.assertTrue(any("Movimentacao duplicada" in item for item in report["errors"]))

    def test_unknown_party_remains_pending_and_never_uses_527_or_607(self):
        payload = fixture()
        movement = payload["movements"][-1]
        movement.update({"account_code": "", "account_name": "", "status": ""})
        accounts = self.classifier.load_accounts(PLAN)
        result = self.classifier.classify_movement(movement, accounts)
        self.assertEqual(result["status"], "pendente")
        self.assertEqual(result["account_code"], "")
        self.assertNotIn(result["account_code"], {"527", "607"})

    def test_ofx_contains_memo_name_signed_amounts_and_unique_fitids(self):
        payload = fixture()
        ofx = self.generator.generate_ofx(payload)
        self.assertIn("<CURDEF>BRL", ofx)
        self.assertIn("<MEMO>PIX RECEBIDO CLIENTE ALFA", ofx)
        self.assertIn("<NAME>PIX RECEBIDO CLIENTE ALFA", ofx)
        self.assertIn("<TRNAMT>-50.00", ofx)
        report = self.ofx_validator.validate_ofx_text(ofx)
        self.assertTrue(report["structurally_valid"])
        self.assertEqual(report["transaction_count"], 4)
        self.assertEqual(report["total_entries"], "150.00")
        self.assertEqual(report["total_exits"], "80.00")
        self.assertEqual(report["duplicate_fitids"], [])
        self.assertEqual(
            report["compatibility_status"],
            "ESTRUTURALMENTE VALIDO - IMPORTACAO NO DOMINIO NAO VALIDADA",
        )

    def test_duplicate_fitid_invalidates_ofx(self):
        ofx = self.generator.generate_ofx(fixture())
        first_fitid = self.ofx_validator.extract_tag_values(ofx, "FITID")[0]
        fitids = self.ofx_validator.extract_tag_values(ofx, "FITID")
        corrupted = ofx.replace(f"<FITID>{fitids[1]}", f"<FITID>{first_fitid}", 1)
        report = self.ofx_validator.validate_ofx_text(corrupted)
        self.assertFalse(report["structurally_valid"])
        self.assertEqual(report["duplicate_fitids"], [first_fitid])

    def test_independent_xml_parser_reads_every_transaction(self):
        ofx = self.generator.generate_ofx(fixture())
        report = self.independent_validator.parse_and_validate(ofx)
        self.assertTrue(report["valid"])
        self.assertEqual(report["transaction_count"], 4)
        self.assertEqual(report["unique_fitids"], 4)

    def test_reconciliation_matches_json_and_ofx(self):
        payload = fixture()
        ofx = self.generator.generate_ofx(payload)
        report = self.reconciler.reconcile(payload, ofx)
        self.assertTrue(report["matches"])
        self.assertEqual(report["missing_in_ofx"], [])
        self.assertEqual(report["unexpected_in_ofx"], [])

    def test_cli_writes_ofx_and_validation_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "extrato-dominio.ofx"
            validation = Path(tmp) / "validacao.json"
            rc = self.generator.main(
                [
                    "--input",
                    str(FIXTURE),
                    "--output",
                    str(output),
                    "--validation-report",
                    str(validation),
                ]
            )
            self.assertEqual(rc, 0)
            self.assertTrue(output.exists())
            self.assertTrue(validation.exists())

    def test_markdown_report_never_claims_unvalidated_domain_import(self):
        payload = fixture()
        movement_report = self.validator.validate_payload(payload)
        ofx = self.generator.generate_ofx(payload)
        ofx_report = self.ofx_validator.validate_ofx_text(ofx)
        reconciliation = self.reconciler.reconcile(payload, ofx)
        report = self.reporter.build_report(
            movement_report,
            ofx_report,
            reconciliation,
            reviewer=payload["metadata"]["reviewer"],
        )
        self.assertIn("PENDENTE DE REVISAO", report)
        self.assertIn("IMPORTACAO NO DOMINIO NAO VALIDADA", report)
        self.assertNotIn("COMPATIVEL COM O DOMINIO", report)


if __name__ == "__main__":
    unittest.main()
