import test from "node:test";
import assert from "node:assert/strict";
import { listingURL } from "../src/merchant-link.js";
import { calculateImpactSplit } from "../src/impact-math.js";

const example = "https://collab.buildly.io/marketplace/app/publisher";
test("Only canonical hosted marketplace listings are exported", () => {
  assert.equal(listingURL(example), example + "/");
  for (const bad of ["http://example.org", example.replace(".io/",".io.example.com/"),
    example + "/ogc-checkout/", example + "?ref=pay", example + "#secret",
    example + '"><script>', example + "/../", example + "%2f"]) {
    assert.throws(() => listingURL(bad));
  }
});
test("Round the treasury share as in deployed checkout", () => {
  assert.equal(calculateImpactSplit("0.000003").contribution, "0.0000002");
});
