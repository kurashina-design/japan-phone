import { normalize } from "@kurashina-design/japan-phone";

// Store only the digits, and add the hyphens when you show the number.
// The groups come from the numbering table: you cannot place them by counting digits.
for (const digits of ["0352538111", "0499823111", "0942210000", "0570123456", "0120950178"]) {
  console.log(digits, "->", normalize(digits).national);
}
