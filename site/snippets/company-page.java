import jp.kurashina.japanphone.JapanPhoneNumber;
import jp.kurashina.japanphone.JapanPhone;
import java.util.LinkedHashMap;
import java.util.Map;

// The contact section of a company page. The same number appears twice in different notations.
String page = "本社 TEL 03-5253-8111 / FAX 03-5253-8112\n"
    + "From overseas: +81-3-5253-8111\n"
    + "福岡支店 TEL 092-513-5612";

Map<String, JapanPhoneNumber> unique = new LinkedHashMap<>();
for (JapanPhoneNumber number : JapanPhone.extract(page)) unique.put(number.getDigits(), number);
for (JapanPhoneNumber number : unique.values()) System.out.println(number.getNational());
