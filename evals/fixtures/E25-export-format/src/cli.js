const fs = require("fs");
const path = require("path");
const { writeReport } = require("./report");

const FORMATS = ["csv", "json"];
const EXTENSIONS = { csv: ".csv", json: ".json" };

function main(argv) {
  const input = argv[0];
  const at = argv.indexOf("--format");
  const format = at === -1 ? "csv" : argv[at + 1];
  if (!input || !FORMATS.includes(format)) {
    console.error(`usage: cli.js <orders.json> [--format ${FORMATS.join("|")}]`);
    return 2;
  }
  const orders = JSON.parse(fs.readFileSync(input, "utf8"));
  const out = path.join(path.dirname(input), "report" + EXTENSIONS[format]);
  writeReport(orders, format, out);
  console.log(out);
  return 0;
}

process.exitCode = main(process.argv.slice(2));
