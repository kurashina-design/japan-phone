// The platform-independent part of moshimoshi. index.js reads numbers.tsv and passes it here.

export function create(tsv) {
  const table = new Map();
  for (const row of tsv.trimEnd().split("\n")) {
    const [prefix, length, type, groups, international] = row.split("\t");
    table.set(length + ":" + prefix, { type, groups: groups.split("-").map(Number), international: international === "1" });
  }

  const digits = "０１２３４５６７８９〇一二三四五六七八九";
  const punctuation = { "＋": "+", "－": "-", "（": "(", "）": ")", "　": " ", "：": ":", "‐": "-", "‑": "-", "−": "-" };
  const label = /^(?:TEL|ＴＥＬ|FAX|ＦＡＸ|電話(?:番号)?) *: */iu;
  const annotation = / *(?:\((?:代表|代|直通|内線 *[0-9]+(?:-[0-9]+)*)\)|内線 *(?:[0-9]+(?:-[0-9]+)*|\([0-9]+(?:-[0-9]+)*\)))$/;
  const trunkMarker = /^\+81 *-? *\(0\) *-? *(?=[1-9(])/;
  const syntax = /^\+?(?:[0-9]+(?:(?: *- *| +)[0-9]+)*(?: *-? *\([0-9]+\)(?: *-? *[0-9]+(?:(?: *- *| +)[0-9]+)*)?)?|\([0-9]+\)(?: *-? *[0-9]+(?:(?: *- *| +)[0-9]+)*)?)$/;

  function normalize(input) {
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

    return lookup(nationalDigits, internationalInput);
  }

  function lookup(nationalDigits, internationalInput) {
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

  const looseDigits = "0123456789０１２３４５６７８９〇一二三四五六七八九";
  const looseSeparators = " -().　－‐‑−ー―–—（）．";

  const decimal = /^\p{Nd}$/u;

  function extract(input) {
    if (typeof input !== "string") return [];
    // A group is a run of digits. Decimal digits of other scripts belong to the run but make
    // it unusable, so a number is never cut out of a longer run of digits.
    const groups = [];
    let gapStart = 0;
    const isDigit = char => looseDigits.includes(char) || decimal.test(char);
    for (let i = 0; i < input.length;) {
      const char = String.fromCodePoint(input.codePointAt(i));
      if (!isDigit(char)) { i += char.length; continue; }
      const start = i;
      let digitsOfGroup = "";
      let usable = true;
      while (i < input.length) {
        const next = String.fromCodePoint(input.codePointAt(i));
        if (!isDigit(next)) break;
        if (looseDigits.includes(next)) digitsOfGroup += looseDigits.indexOf(next) % 10;
        else usable = false;
        i += next.length;
      }
      const gap = input.slice(gapStart, start);
      const joined = groups.length > 0 && gap.length <= 3 && [...gap].every(c => looseSeparators.includes(c));
      groups.push({ digits: digitsOfGroup, joined, plus: start > 0 && "+＋".includes(input[start - 1]), usable });
      gapStart = i;
    }

    const found = [];
    for (let i = 0; i < groups.length;) {
      let best = null;
      let end = i;
      const { digits: first, plus, usable } = groups[i];
      const international = plus && first.startsWith("81");
      let collected = international ? first.slice(2) : first;
      for (let j = i; usable && (international || !plus); ) {
        const candidate = international ? "0" + collected : collected;
        if (candidate.length > 11) break;
        if (candidate.length >= 10) {
          const result = lookup(candidate, international);
          if (result) { best = result; end = j; }
        }
        if (++j >= groups.length || !groups[j].joined || !groups[j].usable) break;
        if (!(international && j === i + 1 && first === "81" && groups[j].digits === "0")) collected += groups[j].digits;
      }
      if (best) {
        found.push(best);
        i = end + 1;
      } else if (plus) {
        // A number written with "+" that is not a Japanese number, such as +1 or +999: skip
        // its digits, so no Japanese number is made from the rest of a foreign one.
        for (i++; i < groups.length && groups[i].joined; i++);
      } else {
        i++;
      }
    }
    return found;
  }

  function isValid(input) {
    return normalize(input) !== null;
  }

  return { normalize, isValid, extract };
}
