package jp.kurashina.moshimoshi;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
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
    private static final String LOOSE_DIGITS = "0123456789０１２３４５６７８９〇一二三四五六七八九";
    private static final String LOOSE_SEPARATORS = " -().　－‐‑−ー―–—（）．";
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

        return lookup(digits, internationalInput);
    }

    private static Optional<NormalizedPhoneNumber> lookup(String digits, boolean internationalInput) {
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

    public static List<NormalizedPhoneNumber> extract(String text) {
        if (text == null) return Collections.emptyList();
        List<String> groupDigits = new ArrayList<>();
        List<Boolean> groupJoined = new ArrayList<>();
        List<Boolean> groupPlus = new ArrayList<>();
        int gapStart = 0;
        for (int i = 0; i < text.length();) {
            if (LOOSE_DIGITS.indexOf(text.charAt(i)) < 0) {
                i++;
                continue;
            }
            int start = i;
            StringBuilder digits = new StringBuilder();
            while (i < text.length() && LOOSE_DIGITS.indexOf(text.charAt(i)) >= 0) {
                digits.append((char) ('0' + LOOSE_DIGITS.indexOf(text.charAt(i)) % 10));
                i++;
            }
            boolean joined = !groupDigits.isEmpty() && start - gapStart <= 3;
            for (int k = gapStart; joined && k < start; k++) joined = LOOSE_SEPARATORS.indexOf(text.charAt(k)) >= 0;
            groupDigits.add(digits.toString());
            groupJoined.add(joined);
            groupPlus.add(start > 0 && "+＋".indexOf(text.charAt(start - 1)) >= 0);
            gapStart = i;
        }

        List<NormalizedPhoneNumber> found = new ArrayList<>();
        for (int i = 0; i < groupDigits.size();) {
            NormalizedPhoneNumber best = null;
            int end = i;
            String first = groupDigits.get(i);
            boolean international = groupPlus.get(i) && first.startsWith("81");
            StringBuilder collected = new StringBuilder(international ? first.substring(2) : first);
            for (int j = i; ; ) {
                String candidate = international ? "0" + collected : collected.toString();
                if (candidate.length() > 11) break;
                if (candidate.length() >= 10) {
                    Optional<NormalizedPhoneNumber> result = lookup(candidate, international);
                    if (result.isPresent()) {
                        best = result.get();
                        end = j;
                    }
                }
                if (++j >= groupDigits.size() || !groupJoined.get(j)) break;
                if (!(international && j == i + 1 && first.equals("81") && groupDigits.get(j).equals("0"))) {
                    collected.append(groupDigits.get(j));
                }
            }
            if (best != null) {
                found.add(best);
                i = end + 1;
            } else {
                i++;
            }
        }
        return Collections.unmodifiableList(found);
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
                table.put(columns[1] + ":" + columns[0], new Rule(PhoneNumberType.fromValue(columns[2]), groups, columns[4].equals("1")));
            }
        } catch (IOException exception) {
            throw new IllegalStateException("Cannot read moshimoshi/numbers.tsv", exception);
        }
        return table;
    }

    private static final class Rule {
        final PhoneNumberType type;
        final int[] groups;
        final boolean international;

        Rule(PhoneNumberType type, int[] groups, boolean international) {
            this.type = type;
            this.groups = groups;
            this.international = international;
        }
    }
}
