import jp.kurashina.japanphone.JapanPhoneNumber;
import jp.kurashina.japanphone.JapanPhone;

// A tel: link dials the same number from inside and outside Japan when it is in international form.
// Toll-free and 0570 numbers have no international form, so their link keeps the domestic digits.
for (String input : new String[] {"03-5253-8111", "090-1234-5678", "0120-123-456"}) {
  JapanPhoneNumber number = JapanPhone.normalize(input).get();
  String target = number.getInternational().orElse(number.getDigits());
  System.out.println("<a href=\"tel:" + target + "\">" + number.getNational() + "</a>");
}
