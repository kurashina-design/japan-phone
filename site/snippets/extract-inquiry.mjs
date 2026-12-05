import { extract } from "@kurashina-design/japan-phone";

// A message from a contact form.
const message = "お世話になっております。日中は090-1234-5678、夜は自宅の092-513-5612までご連絡ください。";

for (const number of extract(message)) console.log(number.type, number.national);
