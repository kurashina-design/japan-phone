import { normalize } from "@kurashina-design/japan-phone";

// An SMS sign-in form accepts voice mobile numbers only.
for (const input of ["090-1234-5678", "070-1000-0000", "03-5253-8111", "050-1234-5678", "0120-123-456"]) {
  const number = normalize(input);
  const verdict = number?.type === "mobile" ? "send a code by SMS" : "ask for a mobile number";
  console.log(`${input} (${number?.type}): ${verdict}`);
}
