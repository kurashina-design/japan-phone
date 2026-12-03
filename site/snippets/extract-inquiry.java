import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// A message from a contact form.
String message = "お世話になっております。日中は090-1234-5678、夜は自宅の092-513-5612までご連絡ください。";

for (NormalizedPhoneNumber number : PhoneNumbers.extract(message)) {
  System.out.println(number.getType() + " " + number.getNational());
}
