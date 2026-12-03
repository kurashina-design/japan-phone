// Reads base64 inputs, one per line, and prints each result the way tests/crosscheck.py does.
import { readFileSync } from "node:fs";
import { normalize, extract } from "../nodejs/index.js";

const fields = (result) => [result.national, result.digits, result.international ?? "-", result.type].join(",");
const lines = [];
for (const line of readFileSync(0, "ascii").split("\n")) {
  if (!line) continue;
  const value = Buffer.from(line, "base64").toString("utf8");
  const number = normalize(value);
  const found = extract(value).map(fields).join(";");
  lines.push(`${number ? fields(number) : "="}\t${found || "="}`);
}
process.stdout.write(lines.join("\n") + "\n");
