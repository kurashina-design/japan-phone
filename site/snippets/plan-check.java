import jp.kurashina.moshimoshi.PhoneNumbers;

// A local exchange code never starts with 0 or 1, and every block must be in the MIC tables.
for (String input : new String[] {"03-5253-8111", "03-1234-5678", "092-513-5612", "092-123-4567", "0123-00-0000"}) {
  System.out.println(input + " " + (PhoneNumbers.isValid(input) ? "valid" : "invalid"));
}
