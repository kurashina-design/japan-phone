import { normalize } from "@kurashina-design/japan-phone";

// Values typed into a phone number field.
for (const input of ["03-5253-8111", "０３（５２５３）８１１１", "090--1234-5678", "03-1234-5678"]) {
  const number = normalize(input);
  console.log(number ? `ok: ${number.national}` : `error: ${input}`);
}
