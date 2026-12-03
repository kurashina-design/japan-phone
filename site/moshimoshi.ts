// The site's copy of "@kurashina-design/moshimoshi": the package's own core with the package's own table.
import type * as Api from "../nodejs/index.js";
import { create } from "../nodejs/core.js";
import table from "../nodejs/numbers.tsv?raw";

export type { NormalizedPhoneNumber, PhoneNumberType } from "../nodejs/index.js";

const api = create(table) as typeof Api;

export const normalize = api.normalize;
export const isValid = api.isValid;
export const extract = api.extract;
