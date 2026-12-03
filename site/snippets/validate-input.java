import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.Optional;

// Values typed into a phone number field.
for (String input : new String[] {"03-5253-8111", "０３（５２５３）８１１１", "090--1234-5678", "03-1234-5678"}) {
  Optional<NormalizedPhoneNumber> number = PhoneNumbers.normalize(input);
  System.out.println(number.isPresent() ? "ok: " + number.get().getNational() : "error: " + input);
}
