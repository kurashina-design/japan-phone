import { normalize } from "@kurashina-design/japan-phone";

// SMS gateways and CRMs usually expect E.164. libphonenumber reads the same form.
for (const input of ["090-1234-5678", "03-5253-8111", "050-3818-1250", "0120-123-456"]) {
  console.log(input, "->", normalize(input).international ?? "(domestic only)");
}
