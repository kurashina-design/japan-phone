import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { normalize, isValid, extract } from "../nodejs/index.js";
import table from "../nodejs/numbers.js";

// The package loads numbers.js; it must be the exact table in numbers.tsv.
assert.equal(table, readFileSync(new URL("../nodejs/numbers.tsv", import.meta.url), "utf8"), "numbers.js differs from numbers.tsv");

const fixtures = JSON.parse(readFileSync(new URL("./cases.json", import.meta.url), "utf8"));
for (const { input, expected } of fixtures) {
  const result = normalize(input);
  const fields = result === null ? null : [result.national, result.digits, result.international, result.type];
  assert.deepEqual(fields, expected, JSON.stringify(input));
  assert.equal(isValid(input), expected !== null, JSON.stringify(input));
}
for (const input of [undefined, 9012345678, true, {}, []]) {
  assert.equal(normalize(input), null);
  assert.equal(isValid(input), false);
}
console.log(`Node.js: ${fixtures.length} common cases passed`);

const extractFixtures = JSON.parse(readFileSync(new URL("./extract-cases.json", import.meta.url), "utf8"));
for (const { input, expected } of extractFixtures) {
  const fields = extract(input).map(result => [result.national, result.digits, result.international, result.type]);
  assert.deepEqual(fields, expected, JSON.stringify(input));
}
for (const input of [undefined, 9012345678, {}]) assert.deepEqual(extract(input), []);
console.log(`Node.js: ${extractFixtures.length} extract cases passed`);
