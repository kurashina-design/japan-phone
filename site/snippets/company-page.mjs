import { extract } from "@kurashina-design/japan-phone";

// The contact section of a company page. The same number appears twice in different notations.
const page = `本社 TEL 03-5253-8111 / FAX 03-5253-8112
From overseas: +81-3-5253-8111
福岡支店 TEL 092-513-5612`;

const unique = new Map();
for (const number of extract(page)) unique.set(number.digits, number);
for (const number of unique.values()) console.log(number.national);
