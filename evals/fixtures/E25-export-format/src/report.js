const fs = require("fs");

const COLUMNS = ["id", "customer", "total"];

function writeReport(orders, format, out) {
  const rows = orders
    .filter((order) => order.status !== "cancelled")
    .map((order) => ({ id: order.id, customer: order.customer, total: (order.totalCents / 100).toFixed(2) }));
  let text;
  if (format === "json") {
    text = JSON.stringify(rows, null, 2) + "\n";
  } else {
    const quote = (value) => (/[",\n]/.test(String(value)) ? `"${String(value).replace(/"/g, '""')}"` : String(value));
    text = [COLUMNS, ...rows.map((row) => COLUMNS.map((column) => row[column]))]
      .map((line) => line.map(quote).join(","))
      .join("\n") + "\n";
  }
  fs.writeFileSync(out, text);
}

module.exports = { writeReport };
