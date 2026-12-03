import { readFileSync } from "node:fs";
import { create } from "./core.js";

export const { normalize, isValid, extract } = create(readFileSync(new URL("./numbers.tsv", import.meta.url), "utf8"));
