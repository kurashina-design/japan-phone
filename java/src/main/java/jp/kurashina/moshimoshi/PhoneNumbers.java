package jp.kurashina.moshimoshi;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;
import java.util.Optional;
import java.util.regex.Pattern;

public final class PhoneNumbers {
    private static final String FULLWIDTH = "０１２３４５６７８９〇一二三四五六七八九＋－（）　：‐‑−";
    private static final String ASCII = "01234567890123456789+-() :---";
    private static final Pattern LINE_BREAK_OR_TAB = Pattern.compile("[\r\n\t\u2028\u2029]");
    private static final Pattern LABEL = Pattern.compile("^(?:TEL|ＴＥＬ|FAX|ＦＡＸ|電話(?:番号)?) *: *",
        Pattern.CASE_INSENSITIVE | Pattern.UNICODE_CASE);
    private static final Pattern ANNOTATION = Pattern.compile(
        " *(?:\\((?:代表|代|直通|内線 *[0-9]+(?:-[0-9]+)*)\\)|内線 *(?:[0-9]+(?:-[0-9]+)*|\\([0-9]+(?:-[0-9]+)*\\)))$"
    );
    private static final Pattern TRUNK_MARKER = Pattern.compile("^\\+81 *-? *\\(0\\) *-? *(?=[1-9(])");
    private static final Pattern SYNTAX = Pattern.compile(
        "\\+?(?:[0-9]+(?:(?: *- *| +)[0-9]+)*(?: *-? *\\([0-9]+\\)(?: *-? *[0-9]+(?:(?: *- *| +)[0-9]+)*)?)?"
        + "|\\([0-9]+\\)(?: *-? *[0-9]+(?:(?: *- *| +)[0-9]+)*)?)"
    );
    private static final Pattern COUNTRY_CODE = Pattern.compile("^\\+81[ -]*[1-9(]");
    private static final Pattern INTERNATIONAL_DIGITS = Pattern.compile("^\\+81[1-9]");
    private static final Map<String, Rule> TABLE = loadTable();

    private PhoneNumbers() {}

    public static Optional<NormalizedPhoneNumber> normalize(String input) {
        if (input == null || input.length() > 128 || LINE_BREAK_OR_TAB.matcher(input).find()) return Optional.empty();
        StringBuilder ascii = new StringBuilder(input.length());
        for (int i = 0; i < input.length(); i++) {
            char character = input.charAt(i);
            int mapped = FULLWIDTH.indexOf(character);
            ascii.append(mapped < 0 ? character : ASCII.charAt(mapped));
        }
        String value = ascii.toString().replaceAll("^ +| +$", "");
        value = LABEL.matcher(value).replaceFirst("");
        value = ANNOTATION.matcher(value).replaceFirst("");
        if (value.startsWith("(") && value.endsWith(")")) {
            value = value.substring(1, value.length() - 1).replaceAll("^ +| +$", "");
        }
        value = TRUNK_MARKER.matcher(value).replaceFirst("+81 ");
        if (!SYNTAX.matcher(value).matches()) return Optional.empty();

        boolean internationalInput = value.startsWith("+");
        if (internationalInput && !COUNTRY_CODE.matcher(value).find()) return Optional.empty();
        String compact = value.replaceAll("[ ()-]", "");
        if (internationalInput && !INTERNATIONAL_DIGITS.matcher(compact).find()) return Optional.empty();
        String digits = internationalInput ? "0" + compact.substring(3) : compact;

        for (int width = Math.min(6, digits.length()); width >= 3; width--) {
            Rule rule = TABLE.get(digits.length() + ":" + digits.substring(0, width));
            if (rule == null) continue;
            if (internationalInput && !rule.international) return Optional.empty();
            StringBuilder national = new StringBuilder();
            int offset = 0;
            for (int size : rule.groups) {
                if (offset > 0) national.append('-');
                national.append(digits, offset, offset + size);
                offset += size;
            }
            String international = rule.international ? "+81" + digits.substring(1) : null;
            return Optional.of(new NormalizedPhoneNumber(national.toString(), digits, international, rule.type));
        }
        return Optional.empty();
    }

    public static boolean isValid(String input) {
        return normalize(input).isPresent();
    }

    private static Map<String, Rule> loadTable() {
        InputStream stream = PhoneNumbers.class.getResourceAsStream("/moshimoshi/numbers.tsv");
        if (stream == null) throw new IllegalStateException("Missing moshimoshi/numbers.tsv");
        Map<String, Rule> table = new HashMap<>();
        try (BufferedReader reader = new BufferedReader(new InputStreamReader(stream, StandardCharsets.US_ASCII))) {
            String line;
            while ((line = reader.readLine()) != null) {
                String[] columns = line.split("\t");
                String[] sizes = columns[3].split("-");
                int[] groups = new int[sizes.length];
                for (int i = 0; i < sizes.length; i++) groups[i] = Integer.parseInt(sizes[i]);
                table.put(columns[1] + ":" + columns[0], new Rule(columns[2], groups, columns[4].equals("1")));
            }
        } catch (IOException exception) {
            throw new IllegalStateException("Cannot read moshimoshi/numbers.tsv", exception);
        }
        return table;
    }

    private static final class Rule {
        final String type;
        final int[] groups;
        final boolean international;

        Rule(String type, int[] groups, boolean international) {
            this.type = type;
            this.groups = groups;
            this.international = international;
        }
    }
}
