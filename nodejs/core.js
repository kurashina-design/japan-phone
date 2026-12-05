// The platform-independent part of japan-phone. index.js reads numbers.tsv and passes it here.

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
  // A run longer than this can never be part of a number ("+81" and ten digits is the longest), so
  // only its first digits are kept. This keeps long runs of digits linear in time.
  const maxGroup = 13;
  const looseSeparators = " -().　－‐‑−ー―–—（）．";

  // The zero of every set of decimal digits (Unicode category Nd) in Unicode 18.0. Each set is the
  // ten code points from its zero. The list is fixed here, not taken from the runtime, so that every
  // language and runtime version treats the same characters as digits.
  const decimalZeros = [
    0x30, 0x660, 0x6f0, 0x7c0, 0x966, 0x9e6, 0xa66, 0xae6, 0xb66, 0xbe6, 0xc66, 0xce6, 0xd66, 0xde6,
    0xe50, 0xed0, 0xf20, 0x1040, 0x1090, 0x17e0, 0x1810, 0x1946, 0x19d0, 0x1a80, 0x1a90, 0x1b50,
    0x1bb0, 0x1c40, 0x1c50, 0xa620, 0xa8d0, 0xa900, 0xa9d0, 0xa9f0, 0xaa50, 0xabf0, 0xff10, 0x104a0,
    0x10d30, 0x10d40, 0x11066, 0x110f0, 0x11136, 0x111d0, 0x112f0, 0x11450, 0x114d0, 0x11650,
    0x116c0, 0x116d0, 0x116da, 0x11730, 0x118e0, 0x11950, 0x11bf0, 0x11c50, 0x11d50, 0x11da0,
    0x11de0, 0x11f50, 0x16130, 0x16a60, 0x16ac0, 0x16b50, 0x16d70, 0x1ccf0, 0x1d7ce, 0x1d7d8,
    0x1d7e2, 0x1d7ec, 0x1d7f6, 0x1e140, 0x1e2f0, 0x1e4f0, 0x1e5f1, 0x1e950, 0x1fbf0
  ];
  const decimals = new Set(decimalZeros.flatMap(zero => Array.from({ length: 10 }, (_, offset) => String.fromCodePoint(zero + offset))));

  // Whether a "+" comes before start, with at most three separators in between.
  function afterPlus(input, start) {
    let k = start;
    while (k > 0 && start - k < 3 && looseSeparators.includes(input[k - 1])) k--;
    return k > 0 && "+＋".includes(input[k - 1]);
  }

  function extract(input) {
    if (typeof input !== "string") return [];
    // A group is a run of digits. Decimal digits of other scripts belong to the run but make
    // it unusable, so a number is never cut out of a longer run of digits.
    const groups = [];
    let gapStart = 0;
    const isDigit = char => looseDigits.includes(char) || decimals.has(char);
    for (let i = 0; i < input.length;) {
      const char = String.fromCodePoint(input.codePointAt(i));
      if (!isDigit(char)) { i += char.length; continue; }
      const start = i;
      let digitsOfGroup = "";
      let usable = true;
      while (i < input.length) {
        const next = String.fromCodePoint(input.codePointAt(i));
        if (!isDigit(next)) break;
        if (!looseDigits.includes(next)) usable = false;
        else if (digitsOfGroup.length < maxGroup) digitsOfGroup += looseDigits.indexOf(next) % 10;
        i += next.length;
      }
      const gap = input.slice(gapStart, start);
      const joined = groups.length > 0 && gap.length <= 3 && [...gap].every(c => looseSeparators.includes(c));
      groups.push({ digits: digitsOfGroup, joined, plus: afterPlus(input, start), usable });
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
