// Loads the spec for the drawings, through tools/instrument.py, so they and the pages read the same thing.
const { execFileSync } = require('child_process');
const path = require('path');

const loadSpec = () => JSON.parse(execFileSync('python3', [path.join(__dirname, 'instrument.py')], { maxBuffer: 1 << 26 }).toString());

const decision = (spec, id) => spec.decisions.find((d) => d.id === id);

// A line of text, broken into rows of so many letters at most.
function wrap(text, most) {
  const rows = [];
  for (const word of String(text).split(/\s+/)) {
    const last = rows.length - 1;
    if (last >= 0 && `${rows[last]} ${word}`.length <= most) rows[last] += ` ${word}`; else rows.push(word);
  }
  return rows;
}

const cap = (s) => String(s).charAt(0).toUpperCase() + String(s).slice(1);

// Small numbers read better as words.
const inWords = (n) => 'zero one two three four five six seven eight nine ten eleven twelve'.split(' ')[n] || String(n);

module.exports = { loadSpec, decision, wrap, cap, inWords };
