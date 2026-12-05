import { normalize } from "@kurashina-design/japan-phone";

// Lines copied from web pages and email signatures.
const pasted = [
  "TEL：03-5253-8111（代表）",
  "電話番号：03-5253-8111（内線２１‐２１４）",
  "Ｔｅｌ： （092（513）5612） （直通）",
];
for (const line of pasted) console.log(normalize(line)?.national);
