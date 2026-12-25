// Loads the spec for the drawings, through tools/instrument.py, so they and the pages read the same thing.
const { execFileSync } = require('child_process');
const path = require('path');

const loadSpec = (...file) => JSON.parse(execFileSync('python3', [path.join(__dirname, 'instrument.py'), ...file], { maxBuffer: 1 << 26 }).toString());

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

module.exports = { loadSpec, decision, wrap, cap };
