import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// SMS gateways and CRMs usually expect E.164. libphonenumber reads the same form.
for (String input : new String[] {"090-1234-5678", "03-5253-8111", "050-3818-1250", "0120-123-456"}) {
  System.out.println(input + " -> " + PhoneNumbers.normalize(input).get().getInternational().orElse("(domestic only)"));
}
