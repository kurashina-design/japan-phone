import { normalize } from "@kurashina-design/japan-phone";

// A tel: link dials the same number from inside and outside Japan when it is in international form.
// Toll-free and 0570 numbers have no international form, so their link keeps the domestic digits.
function telLink(input) {
  const number = normalize(input);
  if (!number) return null;
  return `<a href="tel:${number.international ?? number.digits}">${number.national}</a>`;
}

for (const input of ["03-5253-8111", "090-1234-5678", "0120-123-456"]) console.log(telLink(input));
