package jp.kurashina.moshimoshi;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Arrays;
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
    // A run longer than this can never be part of a number ("+81" and ten digits is the longest), so
    // only its first digits are kept. This keeps long runs of digits linear in time.
    private static final int MAX_GROUP = 13;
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
        // A group is a run of digits. Decimal digits of other scripts belong to the run but make
        // it unusable, so a number is never cut out of a longer run of digits.
        List<String> groupDigits = new ArrayList<>();
        List<Boolean> groupJoined = new ArrayList<>();
        List<Boolean> groupPlus = new ArrayList<>();
        List<Boolean> groupUsable = new ArrayList<>();
        int gapStart = 0;
        for (int i = 0; i < text.length();) {
            int codePoint = text.codePointAt(i);
            if (!isDigit(codePoint)) {
                i += Character.charCount(codePoint);
                continue;
            }
            int start = i;
            StringBuilder digits = new StringBuilder();
            boolean usable = true;
            while (i < text.length() && isDigit(codePoint = text.codePointAt(i))) {
                int index = codePoint < 0x10000 ? LOOSE_DIGITS.indexOf(codePoint) : -1;
                if (index < 0) usable = false;
                else if (digits.length() < MAX_GROUP) digits.append((char) ('0' + index % 10));
                i += Character.charCount(codePoint);
            }
            boolean joined = !groupDigits.isEmpty() && start - gapStart <= 3;
            for (int k = gapStart; joined && k < start; k++) joined = LOOSE_SEPARATORS.indexOf(text.charAt(k)) >= 0;
            groupDigits.add(digits.toString());
            groupJoined.add(joined);
            groupPlus.add(afterPlus(text, start));
            groupUsable.add(usable);
            gapStart = i;
        }

        List<NormalizedPhoneNumber> found = new ArrayList<>();
        for (int i = 0; i < groupDigits.size();) {
            NormalizedPhoneNumber best = null;
            int end = i;
            String first = groupDigits.get(i);
            boolean plus = groupPlus.get(i);
            boolean international = plus && first.startsWith("81");
            StringBuilder collected = new StringBuilder(international ? first.substring(2) : first);
            for (int j = i; groupUsable.get(i) && (international || !plus); ) {
                String candidate = international ? "0" + collected : collected.toString();
                if (candidate.length() > 11) break;
                if (candidate.length() >= 10) {
                    Optional<NormalizedPhoneNumber> result = lookup(candidate, international);
                    if (result.isPresent()) {
                        best = result.get();
                        end = j;
                    }
                }
                if (++j >= groupDigits.size() || !groupJoined.get(j) || !groupUsable.get(j)) break;
                if (!(international && j == i + 1 && first.equals("81") && groupDigits.get(j).equals("0"))) {
                    collected.append(groupDigits.get(j));
                }
            }
            if (best != null) {
                found.add(best);
                i = end + 1;
            } else if (plus) {
                // A number written with "+" that is not a Japanese number, such as +1 or +999: skip
                // its digits, so no Japanese number is made from the rest of a foreign one.
                for (i++; i < groupDigits.size() && groupJoined.get(i); i++);
            } else {
                i++;
            }
        }
        return Collections.unmodifiableList(found);
    }

    // The zero of every set of decimal digits (Unicode category Nd) in Unicode 18.0. Each set is the
    // ten code points from its zero. The list is fixed here, not taken from the runtime, so that every
    // language and runtime version treats the same characters as digits.
    private static final int[] DECIMAL_ZEROS = {
        0x30, 0x660, 0x6f0, 0x7c0, 0x966, 0x9e6, 0xa66, 0xae6, 0xb66, 0xbe6, 0xc66, 0xce6, 0xd66,
        0xde6, 0xe50, 0xed0, 0xf20, 0x1040, 0x1090, 0x17e0, 0x1810, 0x1946, 0x19d0, 0x1a80, 0x1a90,
        0x1b50, 0x1bb0, 0x1c40, 0x1c50, 0xa620, 0xa8d0, 0xa900, 0xa9d0, 0xa9f0, 0xaa50, 0xabf0,
        0xff10, 0x104a0, 0x10d30, 0x10d40, 0x11066, 0x110f0, 0x11136, 0x111d0, 0x112f0, 0x11450,
        0x114d0, 0x11650, 0x116c0, 0x116d0, 0x116da, 0x11730, 0x118e0, 0x11950, 0x11bf0, 0x11c50,
        0x11d50, 0x11da0, 0x11de0, 0x11f50, 0x16130, 0x16a60, 0x16ac0, 0x16b50, 0x16d70, 0x1ccf0,
        0x1d7ce, 0x1d7d8, 0x1d7e2, 0x1d7ec, 0x1d7f6, 0x1e140, 0x1e2f0, 0x1e4f0, 0x1e5f1, 0x1e950,
        0x1fbf0
    };

    private static boolean isDigit(int codePoint) {
        if (codePoint < 0x30) return false;
        if (codePoint < 0x10000 && LOOSE_DIGITS.indexOf(codePoint) >= 0) return true;
        int index = Arrays.binarySearch(DECIMAL_ZEROS, codePoint);
        if (index < 0) index = -index - 2;
        return index >= 0 && codePoint < DECIMAL_ZEROS[index] + 10;
    }

    /** Whether a "+" comes before start, with at most three separators in between. */
    private static boolean afterPlus(String text, int start) {
        int k = start;
        while (k > 0 && start - k < 3 && LOOSE_SEPARATORS.indexOf(text.charAt(k - 1)) >= 0) k--;
        return k > 0 && "+＋".indexOf(text.charAt(k - 1)) >= 0;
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
