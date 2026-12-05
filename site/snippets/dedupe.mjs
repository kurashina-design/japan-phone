import { normalize } from "@kurashina-design/japan-phone";

// A customer list where the same numbers were typed in different ways.
const entries = ["03-5253-8111", "０３－５２５３－８１１１", "(03)5253-8111", "+81-3-5253-8111", "090-1234-5678", "09012345678"];

const counts = new Map();
for (const entry of entries) {
  const key = normalize(entry)?.national ?? entry;
  counts.set(key, (counts.get(key) ?? 0) + 1);
}
for (const [number, count] of counts) console.log(`${number}: ${count}`);
