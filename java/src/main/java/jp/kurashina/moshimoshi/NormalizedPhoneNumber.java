package jp.kurashina.moshimoshi;

import java.util.Optional;

public final class NormalizedPhoneNumber {
    private final String national;
    private final String digits;
    private final String international;
    private final String type;

    NormalizedPhoneNumber(String national, String digits, String international, String type) {
        this.national = national;
        this.digits = digits;
        this.international = international;
        this.type = type;
    }

    public String getNational() { return national; }
    public String getDigits() { return digits; }
    public Optional<String> getInternational() { return Optional.ofNullable(international); }
    public String getType() { return type; }
}
