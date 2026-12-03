export type PhoneNumberType = "fixed_line" | "mobile" | "ip_phone" | "toll_free" | "unified_number";

export interface NormalizedPhoneNumber {
  readonly national: string;
  readonly digits: string;
  readonly international: string | null;
  readonly type: PhoneNumberType;
}

export function normalize(input: string | null | undefined): NormalizedPhoneNumber | null;
export function isValid(input: string | null | undefined): boolean;
export function extract(input: string | null | undefined): NormalizedPhoneNumber[];
