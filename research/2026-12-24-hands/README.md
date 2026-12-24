# The owner's hands, 2026-12-24

Claude asked what the owner's hands do when the roots are down and they look for the top note (Q-24). The owner answered on 2026-12-24, and asked for more than one way of playing. Their words are R-36 in the spec:

> Dude... I might put a root on the bass via pinky and then on the upper keyboard maybe play the 3rd and 5th of the chord and then maybe solo or melody with my right hand on the right side of the upper keyboard.. Like.. embrace the true possibility space of what this hardware could enable with all it's potential... Be ambitious.

So: the little finger on the front row, which the owner calls the bass; the other fingers of the left hand on the third and fifth, on the back row; the right hand on a tune at the right of the back row. All ten fingers are on keys.

## What it changes

- **D-080** had the right hand rest on the wheel and the eight "for a whole song". The owner's right hand plays, as D-002, the owner's own decision, said from the start. The wheel and the eight still lie under that hand, within 40 mm of its keys (Claude's sums).
- **D-079** had the instrument fill the inside of the chord. The owner may play the third and fifth themselves, so filling is one case and not the rule.

**The owner's later reply (R-38, the same day):** a part that carries on when the hands stop is refused, and so is anything that guesses. The border that moves with the left hand is such a guess; a border set by touch (D-017) is what remains. See `../2026-12-24-sessions-and-metres/`.

## The direction proposed in reply

Not a decision. Nothing here is in the design sections, and the owner had not reacted when this was written.

**Play it like a piano. It hears a band.** See `three-players.png`.

1. **Three players under two hands.** The front row is the bass, in a bass sound. The back row under the left hand is the chords. The back row to the right of the left hand is the lead. The key lights wear the three colours (D-013), and the border between chords and lead moves with the left hand.
2. **It listens instead of asking.** The root has a row of its own, so the instrument reads the chord from what is played and never has to guess the root. The staff writes it, the chord's notes glow brighter under the right hand, and everything already looping follows the left hand (D-062). The eight add colour to what the hand plays, or give the whole chord when the hand is busy (R-05).
3. **Play as much of it as you like; it plays the rest.** The root alone gives the chord in the key. The root and a tune give the filling of D-079. No little finger, and the bass follows the chords (R-12).
4. **One take is three loops.** When it sits (R-23), the bass, the chords and the tune stay as three loops on three knobs, to mute, re-sound or play again one at a time.
5. **More of what the hardware can do.** Every key reads its depth, so each note can have its own pressure: lean on one note of a chord and only that note opens up. The right thumb is over the wheel while the right hand solos. And the voice can be a hand: sing, and the third and fifth under the fingers become the harmony voices; hum a tune, and it lands on the lead track and lights on the keys.

**Production power.** Arrangement: a pianist's take split into the parts of a band, which follow new chords. Sound: three at once, and pressure for each note. Sampling: the voice harmonised by the fingers, or turned into the lead.

**Hard problems.** Still three, all hardware, and no new part. It leans harder on two of them: three colours that read under two hands in daylight (HP-3), and a key whose bottom can be leaned into (HP-2).

## What is unsure

- **The moving border.** If the instrument guesses wrongly which hand a note belongs to, the player hears the wrong sound. The fallback is a border set by touch (D-017).
- **Twenty keys for two hands.** The top eight keys of the back row, C5 to G5, lie beyond the front row and are always free for the right hand; it gets more when the left hand sits low. Two full octaves, C4 to B5, would make the body 304 mm wide, 1 mm inside the Orchid's 305 (Claude's sums).
- **How a part passes from the hands to the instrument** when both hands are on the keys: a click (D-081), a thumb on the wheel, the pedal, or simply letting go. This is Q-25, asked on 2026-12-24.
- None of it has been tried, by hand or in a simulation.

## Files

| File | What it is |
|---|---|
| `three-players.png` | The owner's hands as described, on the face at the 3D model's sizes: key of C, a C chord, the tune on E5. |
| `three-players.js` | The script behind it. It uses the drawing code in `../2026-12-22-model/picture/`. |
