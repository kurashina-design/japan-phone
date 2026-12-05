import { normalize } from "@kurashina-design/japan-phone";

const numbers = [
  "090-1234-5678", "080-1000-0000", "03-5253-8111", "092-513-5612", "050-3818-1250",
  "0120-123-456", "0800-123-4567", "0570-123-456", "03-1234-5678",
];

const counts = {};
for (const input of numbers) {
  const type = normalize(input)?.type ?? "invalid";
  counts[type] = (counts[type] ?? 0) + 1;
}
for (const type of Object.keys(counts).sort()) console.log(type, counts[type]);
