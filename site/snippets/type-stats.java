import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.Map;
import java.util.TreeMap;

String[] numbers = {
  "090-1234-5678", "080-1000-0000", "03-5253-8111", "092-513-5612", "050-3818-1250",
  "0120-123-456", "0800-123-4567", "0570-123-456", "03-1234-5678",
};

Map<String, Integer> counts = new TreeMap<>();
for (String input : numbers) {
  String type = PhoneNumbers.normalize(input).map(number -> number.getType().getValue()).orElse("invalid");
  counts.put(type, counts.getOrDefault(type, 0) + 1);
}
for (Map.Entry<String, Integer> count : counts.entrySet()) {
  System.out.println(count.getKey() + " " + count.getValue());
}
