import { extract } from "@kurashina-design/japan-phone";

// Text read from a business card printed in vertical writing, with kanji digits.
const card = `株式会社サンプル 営業部
電話 〇三（五二五三）八一一一
携帯 〇九〇－一二三四－五六七八`;

for (const number of extract(card)) console.log(number.national, number.international);
