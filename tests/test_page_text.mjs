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

test("every curated evidence selector in decision.js resolves to a line in docs/example", () => {
  const decisionMatch = decisionJs.match(/const decision = '([^']+)';/);
  const specsMatch = decisionJs.match(/const specs = (\{[\s\S]*?\n\});/);
  assert.ok(decisionMatch && specsMatch, "decision path and specs must be present");
  const specs = new Function("decision", `return ${specsMatch[1]};`)(decisionMatch[1]);
  for (const [key, [relPath, prefix]] of Object.entries(specs)) {
    const text = readFileSync(new URL(`../docs/${relPath}`, import.meta.url), "utf8").replace(/\r\n/g, "\n");
    const found = text.split("\n").some((line) => line.includes(prefix));
    assert.ok(found, `decision.js spec '${key}' prefix not found in docs/${relPath}: ${prefix}`);
  }
});
