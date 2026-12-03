import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.Base64;
import java.util.List;
import java.util.Optional;

public final class JavaCases {
    public static void main(String[] args) throws Exception {
        BufferedReader reader = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.US_ASCII));
        String line;
        int total = 0;
        while ((line = reader.readLine()) != null && !line.equals("EXTRACT")) {
            String[] fields = line.split("\t");
            String input = fields[0].equals("-") ? null
                : new String(Base64.getDecoder().decode(fields[0]), StandardCharsets.UTF_8);
            Optional<NormalizedPhoneNumber> result = PhoneNumbers.normalize(input);
            if (result.isPresent() != fields[1].equals("1") || PhoneNumbers.isValid(input) != result.isPresent()) {
                throw new AssertionError("Unexpected validity for " + input);
            }
            if (result.isPresent()) {
                NormalizedPhoneNumber value = result.get();
                if (!value.getNational().equals(fields[2])
                    || !value.getDigits().equals(fields[3])
                    || !value.getInternational().orElse("-").equals(fields[4])
                    || !value.getType().equals(fields[5])) {
                    throw new AssertionError("Unexpected normalization for " + input);
                }
            }
            total++;
        }
        System.out.println("Java: " + total + " common cases passed");

        int extracted = 0;
        while ((line = reader.readLine()) != null) {
            String[] fields = line.split("\t");
            String input = fields[0].equals("-") ? null
                : new String(Base64.getDecoder().decode(fields[0]), StandardCharsets.UTF_8);
            List<NormalizedPhoneNumber> results = PhoneNumbers.extract(input);
            StringBuilder actual = new StringBuilder();
            for (NormalizedPhoneNumber value : results) {
                if (actual.length() > 0) actual.append(';');
                actual.append(value.getNational()).append(',').append(value.getDigits()).append(',')
                    .append(value.getInternational().orElse("-")).append(',').append(value.getType());
            }
            String expected = fields[1].equals("=") ? "" : fields[1];
            if (!actual.toString().equals(expected)) {
                throw new AssertionError("Unexpected extraction for " + input + ": " + actual);
            }
            extracted++;
        }
        System.out.println("Java: " + extracted + " extract cases passed");
    }
}
