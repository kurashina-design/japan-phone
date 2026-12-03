import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { normalize, isValid } from "../nodejs/index.js";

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
