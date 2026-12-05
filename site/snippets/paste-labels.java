import jp.kurashina.japanphone.JapanPhoneNumber;
import jp.kurashina.japanphone.JapanPhone;

// Lines copied from web pages and email signatures.
String[] pasted = {
  "TEL：03-5253-8111（代表）",
  "電話番号：03-5253-8111（内線２１‐２１４）",
  "Ｔｅｌ： （092（513）5612） （直通）",
};
for (String line : pasted) {
  System.out.println(JapanPhone.normalize(line).map(JapanPhoneNumber::getNational).orElse(null));
}
