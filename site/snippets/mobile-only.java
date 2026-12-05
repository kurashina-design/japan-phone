import jp.kurashina.japanphone.JapanPhoneNumber;
import jp.kurashina.japanphone.JapanPhoneType;
import jp.kurashina.japanphone.JapanPhone;

// An SMS sign-in form accepts voice mobile numbers only.
for (String input : new String[] {"090-1234-5678", "070-1000-0000", "03-5253-8111", "050-1234-5678", "0120-123-456"}) {
  JapanPhoneType type = JapanPhone.normalize(input).map(JapanPhoneNumber::getType).orElse(null);
  String verdict = type == JapanPhoneType.MOBILE ? "send a code by SMS" : "ask for a mobile number";
  System.out.println(input + " (" + type + "): " + verdict);
}
