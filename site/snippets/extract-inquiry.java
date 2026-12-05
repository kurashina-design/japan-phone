import jp.kurashina.japanphone.JapanPhoneNumber;
import jp.kurashina.japanphone.JapanPhone;

// A message from a contact form.
String message = "お世話になっております。日中は090-1234-5678、夜は自宅の092-513-5612までご連絡ください。";

for (JapanPhoneNumber number : JapanPhone.extract(message)) {
  System.out.println(number.getType() + " " + number.getNational());
}
