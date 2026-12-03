import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.Optional;

// Rows of a CSV file with a phone column. Rows that cannot be cleaned keep their value and are flagged.
String[][] rows = {{"1", "03(5253)8111"}, {"2", "090 1234 5678"}, {"3", "03-1234-5678"}, {"4", "TEL:092-513-5612"}};

System.out.println("id,phone,status");
for (String[] row : rows) {
  Optional<NormalizedPhoneNumber> number = PhoneNumbers.normalize(row[1]);
  String phone = number.map(NormalizedPhoneNumber::getNational).orElse(row[1]);
  System.out.println(row[0] + "," + phone + "," + (number.isPresent() ? "ok" : "check"));
}
