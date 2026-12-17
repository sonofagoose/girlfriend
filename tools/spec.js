// Loads spec/instrument.toml for the drawing scripts.
// Python's built-in tomllib reads the TOML, so the scripts need no TOML package.
const { execFileSync } = require('child_process');
const path = require('path');

const SPEC = path.join(__dirname, '..', 'spec', 'instrument.toml');

function loadSpec(file = SPEC) {
  const py = 'import sys, json, tomllib; print(json.dumps(tomllib.load(open(sys.argv[1], "rb"))))';
  return JSON.parse(execFileSync('python3', ['-c', py, file]).toString());
}

const decision = (spec, id) => spec.decisions.find((d) => d.id === id);

// Word-wraps a line of text to a number of characters.
function wrap(text, width) {
  const out = []; let line = '';
  for (const word of String(text).split(/\s+/)) {
    if (line && (line + ' ' + word).length > width) { out.push(line); line = word; } else line = line ? line + ' ' + word : word;
  }
  if (line) out.push(line);
  return out;
}

const cap = (s) => String(s).charAt(0).toUpperCase() + String(s).slice(1);

module.exports = { loadSpec, decision, wrap, cap, SPEC };
