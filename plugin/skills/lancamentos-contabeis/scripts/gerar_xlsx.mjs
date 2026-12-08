#!/usr/bin/env node
/**
 * Gera o XLSX auditável da conciliação.
 *
 * Execute uma cópia deste arquivo em um diretório de trabalho que contenha
 * node_modules apontando para as dependências de workspace do Codex.
 */

import fs from "node:fs/promises";
import path from "node:path";
import { SpreadsheetFile, Workbook } from "@oai/artifact-tool";

function argValue(name, required = false) {
  const index = process.argv.indexOf(name);
  const value = index >= 0 ? process.argv[index + 1] : undefined;
  if (required && !value) throw new Error(`Argumento obrigatório ausente: ${name}`);
  return value;
}

function parseCsv(text) {
  const rows = [];
  let row = [];
  let cell = "";
  let quoted = false;
  for (let i = 0; i < text.length; i += 1) {
    const char = text[i];
    if (char === '"') {
      if (quoted && text[i + 1] === '"') {
        cell += '"';
        i += 1;
      } else {
        quoted = !quoted;
      }
    } else if (char === "," && !quoted) {
      row.push(cell);
      cell = "";
    } else if ((char === "\n" || char === "\r") && !quoted) {
      if (char === "\r" && text[i + 1] === "\n") i += 1;
      row.push(cell);
      if (row.some((value) => value !== "")) rows.push(row);
      row = [];
      cell = "";
    } else {
      cell += char;
    }
  }
  if (cell || row.length) {
    row.push(cell);
    rows.push(row);
  }
  if (!rows.length) return [];
  const headers = rows[0];
  return rows.slice(1).map((values) =>
    Object.fromEntries(headers.map((header, index) => [header, values[index] ?? ""])),
  );
}

function excelDate(value) {
  return new Date(`${value}T12:00:00`);
}

function applySheetBase(sheet) {
  sheet.showGridLines = false;
  sheet.freezePanes.freezeRows(1);
}

function applyTableStyle(sheet, rangeAddress, tableName) {
  const range = sheet.getRange(rangeAddress);
  range.format.borders = { preset: "inside", style: "thin", color: "#D9E2F3" };
  range.format.wrapText = false;
  const table = sheet.tables.add(rangeAddress, true, tableName);
  table.style = "TableStyleMedium2";
  table.showFilterButton = true;
}

function setHeaderStyle(range) {
  range.format.fill = "#1F4E78";
  range.format.font = { bold: true, color: "#FFFFFF" };
  range.format.rowHeight = 24;
}

const inputPath = argValue("--input", true);
const outputPath = argValue("--output", true);
const planPath = argValue("--plan");
const previewDir = argValue("--preview-dir");

const payload = JSON.parse(await fs.readFile(inputPath, "utf8"));
const metadata = payload.metadata ?? {};
const movements = payload.movements ?? [];
const accounts = planPath ? parseCsv(await fs.readFile(planPath, "utf8")) : [];

const workbook = Workbook.create();
const movementSheet = workbook.worksheets.add("Movimentacoes");
const classificationSheet = workbook.worksheets.add("Classificacao");
const pendingSheet = workbook.worksheets.add("Pendencias");
const summarySheet = workbook.worksheets.add("Resumo");
const accountsSheet = workbook.worksheets.add("Plano de contas");

const movementHeaders = [
  "Data",
  "Descrição original",
  "Descrição normalizada",
  "Documento",
  "Página",
  "Valor",
  "Natureza",
  "Status",
];
const movementRows = movements.map((movement) => [
  excelDate(movement.date),
  movement.description_original ?? "",
  movement.description_normalized ?? "",
  movement.document ?? "",
  Number(movement.source_page),
  Number(movement.amount),
  movement.nature ?? "",
  movement.status ?? "pendente",
]);
movementSheet.getRangeByIndexes(0, 0, 1, movementHeaders.length).values = [movementHeaders];
if (movementRows.length) {
  movementSheet.getRangeByIndexes(1, 0, movementRows.length, movementHeaders.length).values =
    movementRows;
  applyTableStyle(
    movementSheet,
    `A1:H${movementRows.length + 1}`,
    "MovimentacoesTable",
  );
}
setHeaderStyle(movementSheet.getRange("A1:H1"));
movementSheet.getRange(`A2:A${Math.max(2, movementRows.length + 1)}`).setNumberFormat("dd/mm/yyyy");
movementSheet.getRange(`F2:F${Math.max(2, movementRows.length + 1)}`).setNumberFormat(
  '#,##0.00;[Red]-#,##0.00',
);
movementSheet.getRange("A:A").format.columnWidth = 13;
movementSheet.getRange("B:C").format.columnWidth = 34;
movementSheet.getRange("D:D").format.columnWidth = 16;
movementSheet.getRange("E:H").format.columnWidth = 14;
applySheetBase(movementSheet);

const classificationHeaders = [
  "Data",
  "Descrição",
  "Valor",
  "Código",
  "Conta sugerida",
  "Justificativa",
  "Confiança",
  "Situação",
];
const classificationRows = movements.map((movement) => [
  excelDate(movement.date),
  movement.description_normalized ?? movement.description_original ?? "",
  Number(movement.amount),
  movement.account_code ?? "",
  movement.account_name ?? "",
  movement.justification ?? "",
  movement.confidence ?? "baixo",
  movement.status ?? "pendente",
]);
classificationSheet
  .getRangeByIndexes(0, 0, 1, classificationHeaders.length)
  .values = [classificationHeaders];
if (classificationRows.length) {
  classificationSheet
    .getRangeByIndexes(1, 0, classificationRows.length, classificationHeaders.length)
    .values = classificationRows;
  applyTableStyle(
    classificationSheet,
    `A1:H${classificationRows.length + 1}`,
    "ClassificacaoTable",
  );
}
setHeaderStyle(classificationSheet.getRange("A1:H1"));
classificationSheet
  .getRange(`A2:A${Math.max(2, classificationRows.length + 1)}`)
  .setNumberFormat("dd/mm/yyyy");
classificationSheet
  .getRange(`C2:C${Math.max(2, classificationRows.length + 1)}`)
  .setNumberFormat('#,##0.00;[Red]-#,##0.00');
classificationSheet.getRange("A:A").format.columnWidth = 13;
classificationSheet.getRange("B:B").format.columnWidth = 34;
classificationSheet.getRange("C:D").format.columnWidth = 14;
classificationSheet.getRange("E:E").format.columnWidth = 34;
classificationSheet.getRange("F:F").format.columnWidth = 36;
classificationSheet.getRange(`F2:F${Math.max(2, classificationRows.length + 1)}`).format.wrapText =
  true;
classificationSheet
  .getRange(`A2:H${Math.max(2, classificationRows.length + 1)}`)
  .format.rowHeight = 32;
classificationSheet.getRange("G:H").format.columnWidth = 15;
applySheetBase(classificationSheet);

const pendingHeaders = ["Data", "Descrição", "Valor", "Motivo", "Ação necessária"];
const pendingRows = movements
  .filter((movement) => String(movement.status).toLowerCase() !== "conciliado")
  .map((movement) => [
    excelDate(movement.date),
    movement.description_original ?? "",
    Number(movement.amount),
    movement.pending_reason || "Classificação não confirmada",
    "Obter documento ou esclarecimento e submeter ao contador",
  ]);
pendingSheet.getRangeByIndexes(0, 0, 1, pendingHeaders.length).values = [pendingHeaders];
if (pendingRows.length) {
  pendingSheet.getRangeByIndexes(1, 0, pendingRows.length, pendingHeaders.length).values =
    pendingRows;
  applyTableStyle(pendingSheet, `A1:E${pendingRows.length + 1}`, "PendenciasTable");
}
setHeaderStyle(pendingSheet.getRange("A1:E1"));
pendingSheet.getRange(`A2:A${Math.max(2, pendingRows.length + 1)}`).setNumberFormat("dd/mm/yyyy");
pendingSheet
  .getRange(`C2:C${Math.max(2, pendingRows.length + 1)}`)
  .setNumberFormat('#,##0.00;[Red]-#,##0.00');
pendingSheet.getRange("A:A").format.columnWidth = 13;
pendingSheet.getRange("B:B").format.columnWidth = 34;
pendingSheet.getRange("C:C").format.columnWidth = 14;
pendingSheet.getRange("D:E").format.columnWidth = 42;
pendingSheet.getRange("D:E").format.wrapText = true;
applySheetBase(pendingSheet);

summarySheet.getRange("A1:B1").merge();
summarySheet.getRange("A1").values = [["Resumo da conciliação"]];
summarySheet.getRange("A1:B1").format.fill = "#1F4E78";
summarySheet.getRange("A1:B1").format.font = { bold: true, color: "#FFFFFF", size: 14 };
summarySheet.getRange("A1:B1").format.rowHeight = 30;
summarySheet.getRange("A2:A11").values = [
  ["Quantidade de movimentações"],
  ["Total de entradas"],
  ["Total de saídas"],
  ["Saldo inicial"],
  ["Saldo final calculado"],
  ["Saldo final informado"],
  ["Diferença"],
  ["Pendências"],
  ["Importação no Domínio"],
  ["Status"],
];
const lastMovement = Math.max(2, movements.length + 1);
summarySheet.getRange("B2").formulas = [[`=COUNTA('Movimentacoes'!A2:A${lastMovement})`]];
summarySheet.getRange("B3").formulas = [
  [`=SUMIF('Movimentacoes'!F2:F${lastMovement},">0",'Movimentacoes'!F2:F${lastMovement})`],
];
summarySheet.getRange("B4").formulas = [
  [`=-SUMIF('Movimentacoes'!F2:F${lastMovement},"<0",'Movimentacoes'!F2:F${lastMovement})`],
];
summarySheet.getRange("B5").values = [[Number(metadata.opening_balance ?? 0)]];
summarySheet.getRange("B6").formulas = [["=B5+B3-B4"]];
summarySheet.getRange("B7").values = [[Number(metadata.closing_balance ?? 0)]];
summarySheet.getRange("B8").formulas = [["=B6-B7"]];
summarySheet.getRange("B9").formulas = [
  [`=COUNTIF('Movimentacoes'!H2:H${lastMovement},"<>conciliado")`],
];
summarySheet.getRange("B10").values = [[
  metadata.domain_import_validated
    ? "VALIDADA NO DOMÍNIO"
    : "NÃO VALIDADA NO DOMÍNIO",
]];
summarySheet.getRange("B11").formulas = [
  ['=IF(AND(B8=0,B9=0,B10="VALIDADA NO DOMÍNIO"),"CONCLUÍDA","PENDENTE DE REVISÃO")'],
];
summarySheet.getRange("A2:A11").format.fill = "#D9EAF7";
summarySheet.getRange("A2:A11").format.font = { bold: true, color: "#1F1F1F" };
summarySheet.getRange("A2:B11").format.borders = {
  preset: "inside",
  style: "thin",
  color: "#B4C7E7",
};
summarySheet.getRange("B3:B8").setNumberFormat('#,##0.00;[Red]-#,##0.00');
summarySheet.getRange("A:A").format.columnWidth = 28;
summarySheet.getRange("B:B").format.columnWidth = 28;
summarySheet.showGridLines = false;

const accountHeaders = ["Código", "Nome", "Tipo", "Aliases"];
const accountRows = accounts.map((account) => [
  account.codigo ?? "",
  account.nome ?? "",
  account.tipo ?? "",
  account.aliases ?? "",
]);
accountsSheet.getRange("A1:D1").values = [accountHeaders];
if (accountRows.length) {
  accountsSheet.getRangeByIndexes(1, 0, accountRows.length, accountHeaders.length).values =
    accountRows;
  applyTableStyle(
    accountsSheet,
    `A1:D${accountRows.length + 1}`,
    "PlanoContasTable",
  );
}
setHeaderStyle(accountsSheet.getRange("A1:D1"));
accountsSheet.getRange("A:A").format.columnWidth = 14;
accountsSheet.getRange("B:B").format.columnWidth = 38;
accountsSheet.getRange("C:C").format.columnWidth = 18;
accountsSheet.getRange("D:D").format.columnWidth = 38;
applySheetBase(accountsSheet);

await fs.mkdir(path.dirname(outputPath), { recursive: true });
const exported = await SpreadsheetFile.exportXlsx(workbook);
await exported.save(outputPath);

const inspect = await workbook.inspect({
  kind: "table",
  range: "Resumo!A1:B11",
  include: "values,formulas",
  tableMaxRows: 12,
  tableMaxCols: 3,
});
console.log(inspect.ndjson);

const errors = await workbook.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A",
  options: { useRegex: true, maxResults: 100 },
  summary: "formula error scan",
});
console.log(errors.ndjson);

if (previewDir) {
  await fs.mkdir(previewDir, { recursive: true });
  for (const sheetName of [
    "Movimentacoes",
    "Classificacao",
    "Pendencias",
    "Resumo",
    "Plano de contas",
  ]) {
    const preview = await workbook.render({
      sheetName,
      autoCrop: "all",
      scale: 1.5,
      format: "png",
    });
    await fs.writeFile(
      path.join(previewDir, `${sheetName.replaceAll(" ", "-")}.png`),
      new Uint8Array(await preview.arrayBuffer()),
    );
  }
}
