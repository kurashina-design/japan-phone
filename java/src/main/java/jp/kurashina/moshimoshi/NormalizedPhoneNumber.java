package jp.kurashina.moshimoshi;

import java.util.Objects;
import java.util.Optional;

/** A valid Japanese phone number in fixed notations. Two results are equal when all their fields are equal. */
public final class NormalizedPhoneNumber {
    private final String national;
    private final String digits;
    private final String international;
    private final PhoneNumberType type;

    NormalizedPhoneNumber(String national, String digits, String international, PhoneNumberType type) {
        this.national = national;
        this.digits = digits;
        this.international = international;
        this.type = type;
    }

    /** Domestic notation with hyphens, such as {@code 03-5253-8111}. */
    public String getNational() { return national; }

    /** Digits only, with the leading 0, such as {@code 0352538111}. */
    public String getDigits() { return digits; }

    /** E.164 notation such as {@code +81352538111}; empty for 0120, 0800, and 0570 numbers. */
    public Optional<String> getInternational() { return Optional.ofNullable(international); }

    /** The kind of number. */
    public PhoneNumberType getType() { return type; }

    @Override
    public boolean equals(Object other) {
        if (this == other) return true;
        if (!(other instanceof NormalizedPhoneNumber)) return false;
        NormalizedPhoneNumber that = (NormalizedPhoneNumber) other;
        return national.equals(that.national) && digits.equals(that.digits)
            && Objects.equals(international, that.international) && type == that.type;
    }

    @Override
    public int hashCode() {
        return Objects.hash(national, digits, international, type);
    }

    @Override
    public String toString() {
        return "NormalizedPhoneNumber{national=" + national + ", digits=" + digits
            + ", international=" + international + ", type=" + type + "}";
    }
}
