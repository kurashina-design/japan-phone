package jp.kurashina.moshimoshi;

/** The kind of a Japanese phone number. */
public enum PhoneNumberType {
    /** Fixed-line number with an area code, such as 03-5253-8111. */
    FIXED_LINE("fixed_line"),
    /** Voice mobile number: 060, 070, 080, or 090. */
    MOBILE("mobile"),
    /** IP phone number starting with 050. */
    IP_PHONE("ip_phone"),
    /** Toll-free number: 0120 or 0800. */
    TOLL_FREE("toll_free"),
    /** Unified number starting with 0570. */
    UNIFIED_NUMBER("unified_number");

    private final String value;

    PhoneNumberType(String value) {
        this.value = value;
    }

    /** The name shared with the Node.js and Python packages, such as {@code fixed_line}. */
    public String getValue() {
        return value;
    }

    /** Returns {@link #getValue()}, so the type prints the same as in the Node.js and Python packages. */
    @Override
    public String toString() {
        return value;
    }

    static PhoneNumberType fromValue(String value) {
        for (PhoneNumberType type : values()) {
            if (type.value.equals(value)) return type;
        }
        throw new IllegalArgumentException("Unknown phone number type: " + value);
    }
}
