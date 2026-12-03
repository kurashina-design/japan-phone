import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.util.Base64;
import java.util.Optional;

/** Reads base64 inputs, one per line, and prints each result the way tests/crosscheck.py does. */
public final class CrossCheck {
    private static String fields(NormalizedPhoneNumber number) {
        return number.getNational() + "," + number.getDigits() + ","
            + number.getInternational().orElse("-") + "," + number.getType().getValue();
    }

    public static void main(String[] args) throws Exception {
        BufferedReader reader = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.US_ASCII));
        PrintStream out = new PrintStream(System.out, false, "UTF-8");
        String line;
        while ((line = reader.readLine()) != null) {
            if (line.isEmpty()) continue;
            String value = new String(Base64.getDecoder().decode(line), StandardCharsets.UTF_8);
            Optional<NormalizedPhoneNumber> number = PhoneNumbers.normalize(value);
            StringBuilder found = new StringBuilder();
            for (NormalizedPhoneNumber result : PhoneNumbers.extract(value)) {
                if (found.length() > 0) found.append(';');
                found.append(fields(result));
            }
            out.println((number.isPresent() ? fields(number.get()) : "=") + "\t" + (found.length() > 0 ? found : "="));
        }
        out.flush();
    }
}
