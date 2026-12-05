import jp.kurashina.japanphone.JapanPhoneNumber;
import jp.kurashina.japanphone.JapanPhone;

// Store only the digits, and add the hyphens when you show the number.
// The groups come from the numbering table: you cannot place them by counting digits.
for (String digits : new String[] {"0352538111", "0499823111", "0942210000", "0570123456", "0120950178"}) {
  System.out.println(digits + " -> " + JapanPhone.normalize(digits).get().getNational());
}
