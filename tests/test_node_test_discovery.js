'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { test } = require('node:test');

const ROOT = path.resolve(__dirname, '..');
const WORKFLOW = path.join(ROOT, '.github', 'workflows', 'pages.yml');
const JOB_NAME = 'test-node';

function readTestNodeJob(workflow) {
  const marker = `\n  ${JOB_NAME}:`;
  const start = workflow.indexOf(marker);
  assert.notEqual(start, -1, `${JOB_NAME} job not found in the workflow`);

  const afterMarker = workflow.slice(start + marker.length);
  const nextJob = afterMarker.search(/\n  [a-z][a-z0-9-]*:[ \t]*\n/);
  return nextJob === -1 ? afterMarker : afterMarker.slice(0, nextJob);
}

function readNodeTestGlob(workflow) {
  const job = readTestNodeJob(workflow);
  const commands = [];
  for (const match of job.matchAll(/^[ \t]*run:[ \t]*(node[ \t]+--test\b.+)$/gm)) {
    commands.push(match[1].trim());
  }

  assert.equal(
    commands.length,
    1,
    `expected one "node --test" step in ${JOB_NAME}, found ${commands.length}`
  );

  const quoted = commands[0].match(/(["'])([^"']+)\1[ \t]*$/);
  assert.ok(
    quoted,
    `the Node test glob must be the final, quoted argument: ${commands[0]}`
  );
  return quoted[2];
}

test('the Node workflow discovers tests in subdirectories', () => {
  assert.equal(
    typeof path.matchesGlob,
    'function',
    'Node 22.5 or newer is required for path.matchesGlob'
  );

  const workflow = fs.readFileSync(WORKFLOW, 'utf8').replace(/\r\n/g, '\n');
  const glob = readNodeTestGlob(workflow);

  assert.ok(glob.includes('**'), `the Node test glob is not recursive: ${glob}`);
  assert.ok(
    path.matchesGlob('tests/fixtures/nested/example.test.js', glob),
    `the Node test glob misses nested test files: ${glob}`
  );
  assert.ok(
    path.matchesGlob('tests/example.test.js', glob),
    `the Node test glob misses top-level test files: ${glob}`
  );
  assert.ok(
    !path.matchesGlob('docs/example.test.js', glob),
    `the Node test glob escapes the tests directory: ${glob}`
  );
});
