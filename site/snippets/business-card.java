import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// Text read from a business card printed in vertical writing, with kanji digits.
String card = "株式会社サンプル 営業部\n"
    + "電話 〇三（五二五三）八一一一\n"
    + "携帯 〇九〇－一二三四－五六七八";

for (NormalizedPhoneNumber number : PhoneNumbers.extract(card)) {
  System.out.println(number.getNational() + " " + number.getInternational().orElse(null));
}
