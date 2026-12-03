// numbers.js holds the same table as numbers.tsv, so the package needs no file access
// and runs unchanged in Node.js, browsers, and other JavaScript runtimes.
import { create } from "./core.js";
import table from "./numbers.js";

export const { normalize, isValid, extract } = create(table);
