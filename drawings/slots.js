// The eight free slots (D-060, the owner's) as the drawings show them: one example session and how a slot's
// ring times its loop as a pie (D-060). Shared by drawings/face.js and drawings/hood.js. Edit the spec, not this.
// The example follows the owner's own words (R-24): chords in knob 3 for 16 bars, drums in knob 1 for 4,
// guitar in knob 4 for 8; the rest is Claude's example. A slot's colour is open (Q-22): until it is decided the
// drawings colour a slot by the kind of sound it holds, with the colours D-024 and D-041 gave the old tracks.

// kind: the old track whose colour stands in for the kind of sound; bars: the loop's length; state.
const SLOTS = [
  { n: 1, what: 'Drums', kind: 'drums', bars: 4, state: 'playing' },
  { n: 2, what: 'Bass', kind: 'bass', bars: 16, state: 'playing' },
  { n: 3, what: 'Chords', kind: 'chords', bars: 16, state: 'playing' },
  { n: 4, what: 'Guitar', kind: 'line', bars: 8, state: 'playing' },
  { n: 5, what: 'empty', kind: null, bars: 0, state: 'empty' },
  { n: 6, what: 'Voice', kind: 'mic', bars: 8, state: 'muted' },
  { n: 7, what: 'empty', kind: null, bars: 0, state: 'empty' },
  { n: 8, what: 'empty', kind: null, bars: 0, state: 'empty' },
];

// Where each loop is in its own cycle, 0 to 1, at a moment given in bars and beats (4 beats a bar).
function cycle(slot, bar, beat) {
  if (!slot.bars) return 0;
  const beats = slot.bars * 4, now = bar * 4 + beat + 0.5;
  return (now % beats) / beats;
}

// The ring's lights for a slot: lights up to the loop's place are on, the one at the place brightest (D-060).
// Returns [{ on, head }] for n lights.
function pie(slot, n, bar, beat) {
  const c = cycle(slot, bar, beat), head = Math.min(n - 1, Math.floor(c * n));
  return Array.from({ length: n }, (_, j) => ({ on: slot.state !== 'empty' && j <= head, head: slot.state !== 'empty' && j === head }));
}

module.exports = { SLOTS, cycle, pie };
