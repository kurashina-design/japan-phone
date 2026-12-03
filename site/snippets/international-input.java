import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// Numbers written for callers abroad.
String[] inputs = {"+81-(0)50-3818-1250", "+81 90-1234-5678", "+81-3-5253-8111", "+81 120 123 456", "+810352538111"};
for (String input : inputs) {
  System.out.println(input + " -> " + PhoneNumbers.normalize(input).map(NormalizedPhoneNumber::getNational).orElse("rejected"));
}
