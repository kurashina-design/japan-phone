import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// An SMS sign-in form accepts voice mobile numbers only.
for (String input : new String[] {"090-1234-5678", "070-1000-0000", "03-5253-8111", "050-1234-5678", "0120-123-456"}) {
  String type = PhoneNumbers.normalize(input).map(NormalizedPhoneNumber::getType).orElse(null);
  String verdict = "mobile".equals(type) ? "send a code by SMS" : "ask for a mobile number";
  System.out.println(input + " (" + type + "): " + verdict);
}
