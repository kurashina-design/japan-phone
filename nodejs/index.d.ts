export type JapanPhoneType = "fixed_line" | "mobile" | "ip_phone" | "toll_free" | "unified_number";

export interface JapanPhoneNumber {
  readonly national: string;
  readonly digits: string;
  readonly international: string | null;
  readonly type: JapanPhoneType;
}

export function normalize(input: string | null | undefined): JapanPhoneNumber | null;
export function isValid(input: string | null | undefined): boolean;
export function extract(input: string | null | undefined): JapanPhoneNumber[];
