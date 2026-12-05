import { normalize } from "@kurashina-design/japan-phone";

// Rows of a CSV file with a phone column. Rows that cannot be cleaned keep their value and are flagged.
const rows = [["1", "03(5253)8111"], ["2", "090 1234 5678"], ["3", "03-1234-5678"], ["4", "TEL:092-513-5612"]];

console.log("id,phone,status");
for (const [id, phone] of rows) {
  const number = normalize(phone);
  console.log([id, number ? number.national : phone, number ? "ok" : "check"].join(","));
}
