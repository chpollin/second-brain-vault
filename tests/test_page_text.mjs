// The English method page stands in docs/index.html, the German text in PAGE_DE of
// docs/content.js. Both must cover the same keys, so neither language loses a statement.

import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

globalThis.location = { search: "" };
const { HTML_KEYS, PAGE_DE } = await import("../docs/content.js");
const html = readFileSync(new URL("../docs/index.html", import.meta.url), "utf8");

const pageKeys = new Set([...html.matchAll(/data-t(?:-label|-alt|-src|-content)?="([^"]+)"/g)].map((match) => match[1]));

test("every marked element has a German entry", () => {
  assert.deepEqual([...pageKeys].filter((key) => !(key in PAGE_DE)), []);
});

test("every German entry belongs to a marked element", () => {
  assert.deepEqual(Object.keys(PAGE_DE).filter((key) => !pageKeys.has(key)), []);
});

test("markup is allowed only for declared keys", () => {
  const marked = Object.entries(PAGE_DE).filter(([key, value]) => /<[a-z]/i.test(value) && !HTML_KEYS.has(key));
  assert.deepEqual(marked, []);
});

test("no middle dot as separator in page text", () => {
  assert.equal(html.includes("·"), false);
  assert.equal(Object.values(PAGE_DE).some((value) => value.includes("·")), false);
});

const explorerHtml = readFileSync(new URL("../docs/explorer.html", import.meta.url), "utf8");
const decisionJs = readFileSync(new URL("../docs/decision.js", import.meta.url), "utf8");
const deBlock = decisionJs.match(/const DE = (\{[\s\S]*?\n\});/);
const decisionDe = deBlock ? new Function(`return ${deBlock[1]};`)() : {};
const explorerKeys = new Set(
  [...explorerHtml.matchAll(/data-t(?:-label)?="([^"]+)"/g)].map((match) => match[1]),
);

test("every marked element in explorer.html has a German entry in decision.js", () => {
  assert.deepEqual([...explorerKeys].filter((key) => !(key in decisionDe)), []);
  assert.deepEqual(Object.keys(decisionDe).filter((key) => !explorerKeys.has(key)), []);
  assert.equal(explorerHtml.includes("·"), false);
  assert.equal(Object.values(decisionDe).some((value) => value.includes("·")), false);
});

test("every data-key object in explorer.html exists in the built docs/explorer.json manifest", () => {
  const manifest = JSON.parse(readFileSync(new URL("../docs/explorer.json", import.meta.url), "utf8"));
  assert.equal(manifest.schemaVersion, 2);
  const htmlKeys = [...explorerHtml.matchAll(/data-key="([^"]+)"/g)].map((match) => match[1]);
  assert.ok(htmlKeys.length > 0);
  for (const key of htmlKeys) {
    const entry = manifest.evidence[key];
    assert.ok(entry, `missing manifest entry for data-key='${key}'`);
    assert.ok(entry.quote && entry.line > 0 && entry.url.startsWith("https://github.com/"));
  }
});
