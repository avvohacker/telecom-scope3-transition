'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { test } = require('node:test');

const { sourceUrl } = require('../docs/assets/search-url.js');

const ROOT = path.resolve(__dirname, '..');
const CORPUS = path.join(ROOT, 'docs', 'dist', 'v0.6', 'corpus.jsonl');
const REPO_BLOB = 'https://github.com/avvohacker/telecom-scope3-transition/blob/main/';

function loadChunks() {
  return fs
    .readFileSync(CORPUS, 'utf8')
    .split(/\r?\n/)
    .filter(Boolean)
    .map((line) => JSON.parse(line));
}

test('synthetic Summary chunks do not add an anchor', () => {
  const chunks = loadChunks();
  const summaries = chunks.filter(
    (chunk) => chunk.heading_path?.at(-1) === 'Summary'
  );
  const synthetic = summaries.filter(
    (chunk) => chunk.has_source_heading === false
  );
  const real = summaries.filter(
    (chunk) => chunk.has_source_heading === true
  );

  assert.equal(real.length, 1, 'expected one real Summary chunk');
  assert.equal(
    synthetic.length,
    summaries.length - real.length,
    'every Summary chunk must declare has_source_heading'
  );
  assert.ok(synthetic.length > 0, 'no synthetic Summary chunks found');
  for (const chunk of synthetic) {
    const url = sourceUrl(chunk, 'Summary', REPO_BLOB);
    assert.equal(url, REPO_BLOB + chunk.doc_path);
    assert.ok(!url.includes('#summary'));
  }
});

test('the company cards real Summary keeps #summary', () => {
  const chunks = loadChunks();
  const companySummary = chunks.find(
    (chunk) =>
      chunk.doc_id === 'S3-TEL-REF-04' &&
      chunk.heading_path?.at(-1) === 'Summary' &&
      chunk.has_source_heading === true
  );

  assert.ok(companySummary, 'company cards real Summary not found');
  assert.equal(
    sourceUrl(companySummary, 'Summary', REPO_BLOB),
    REPO_BLOB + companySummary.doc_path + '#summary'
  );
});
