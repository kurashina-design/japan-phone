import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.LinkedHashMap;
import java.util.Map;

// A customer list where the same numbers were typed in different ways.
String[] entries = {"03-5253-8111", "０３－５２５３－８１１１", "(03)5253-8111", "+81-3-5253-8111", "090-1234-5678", "09012345678"};

Map<String, Integer> counts = new LinkedHashMap<>();
for (String entry : entries) {
  String key = PhoneNumbers.normalize(entry).map(NormalizedPhoneNumber::getNational).orElse(entry);
  counts.put(key, counts.getOrDefault(key, 0) + 1);
}
for (Map.Entry<String, Integer> count : counts.entrySet()) {
  System.out.println(count.getKey() + ": " + count.getValue());
}
