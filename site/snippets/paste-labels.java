import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// Lines copied from web pages and email signatures.
String[] pasted = {
  "TEL：03-5253-8111（代表）",
  "電話番号：03-5253-8111（内線２１‐２１４）",
  "Ｔｅｌ： （092（513）5612） （直通）",
};
for (String line : pasted) {
  System.out.println(PhoneNumbers.normalize(line).map(NormalizedPhoneNumber::getNational).orElse(null));
}
