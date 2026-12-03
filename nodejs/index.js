import { readFileSync } from "node:fs";

const table = new Map();
for (const row of readFileSync(new URL("./numbers.tsv", import.meta.url), "utf8").trimEnd().split("\n")) {
  const [prefix, length, type, groups, international] = row.split("\t");
  table.set(length + ":" + prefix, { type, groups: groups.split("-").map(Number), international: international === "1" });
}

const digits = "０１２３４５６７８９〇一二三四五六七八九";
const punctuation = { "＋": "+", "－": "-", "（": "(", "）": ")", "　": " ", "：": ":", "‐": "-", "‑": "-", "−": "-" };
const label = /^(?:TEL|ＴＥＬ|FAX|ＦＡＸ|電話(?:番号)?) *: */iu;
const annotation = / *(?:\((?:代表|代|直通|内線 *[0-9]+(?:-[0-9]+)*)\)|内線 *(?:[0-9]+(?:-[0-9]+)*|\([0-9]+(?:-[0-9]+)*\)))$/;
const trunkMarker = /^\+81 *-? *\(0\) *-? *(?=[1-9(])/;
const syntax = /^\+?(?:[0-9]+(?:(?: *- *| +)[0-9]+)*(?: *-? *\([0-9]+\)(?: *-? *[0-9]+(?:(?: *- *| +)[0-9]+)*)?)?|\([0-9]+\)(?: *-? *[0-9]+(?:(?: *- *| +)[0-9]+)*)?)$/;

export function normalize(input) {
  if (typeof input !== "string" || input.length > 128 || /[\r\n\t\u2028\u2029]/.test(input)) return null;
  let value = input.replace(/[０-９〇一二三四五六七八九＋－（）　：‐‑−]/g, char =>
    digits.includes(char) ? String(digits.indexOf(char) % 10) : punctuation[char]
  ).replace(/^ +| +$/g, "");
  value = value.replace(label, "").replace(annotation, "");
  if (value.startsWith("(") && value.endsWith(")")) value = value.slice(1, -1).replace(/^ +| +$/g, "");
  value = value.replace(trunkMarker, "+81 ");
  if (/[^0-9+() -]/.test(value) || !syntax.test(value) || value.split("(").length > 2) return null;

  const internationalInput = value.startsWith("+");
  if (internationalInput && !/^\+81[ -]*[1-9(]/.test(value)) return null;
  const compact = value.replace(/[ ()-]/g, "");
  if (internationalInput && !/^\+81[1-9]/.test(compact)) return null;
  const nationalDigits = internationalInput ? "0" + compact.slice(3) : compact;

  for (let width = Math.min(6, nationalDigits.length); width >= 3; width--) {
    const rule = table.get(nationalDigits.length + ":" + nationalDigits.slice(0, width));
    if (!rule) continue;
    if (internationalInput && !rule.international) return null;
    let offset = 0;
    const national = rule.groups.map(size => {
      const part = nationalDigits.slice(offset, offset + size);
      offset += size;
      return part;
    }).join("-");
    return Object.freeze({
      national,
      digits: nationalDigits,
      international: rule.international ? "+81" + nationalDigits.slice(1) : null,
      type: rule.type
    });
  }
  return null;
}

export function isValid(input) {
  return normalize(input) !== null;
}
