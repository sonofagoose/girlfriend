# Audit, part 3: the experience

The owner's performance, walked through the design step by step, from switching it on to the last note. Done on 2026-12-19 against `spec/instrument.toml` at revision 8, with every proposed decision read as written. The performance is the one behind R-03, R-07, R-09, R-10 and R-12 to R-15.

This is a walk on paper. Nobody has played it. The counts are Claude's.

## What is counted

- **Press**: one push of a key, a knob or a bar that is not a note. The touch that hands a row to a track is one.
- **Hold**: a control kept down while something else is done.
- **Trip**: a hand leaves the 32 keys for the hood or the open area and comes back.
- **Look**: the eyes leave the music to find or check a control. The keys' lights, the bar lights and the screen's staff and circle are the music. The knobs and their rings are not.
- **Two hands**: a move that one hand cannot make.
- **No way**: the design at revision 8 has no control for it.

The right hand sits on the chord keys while chords are being found. That is its home in the design (D-002), so it is not counted as a trip.

## The walk, as the spec stands

| Step | What happens | Press | Hold | Trip | Look | Notes |
|---|---|---|---|---|---|---|
| 1. Switch on | The spec has no power control and no wake time. | 1 | | | | **Not designed.** A cold start is 3 to 8 seconds on the kind of processor that runs Sonido (`agents/electronics-core.md`). What the keys play at that moment is not written down either. |
| 2. Set the tempo | Four taps on Master, knob 8; it counts in (D-019). | 4 | | 1 | 1 | The first tap is also "stop on the bar". Harmless while nothing plays; not later. |
| 3. Pick a sound for the chords | Hold Chords, turn the wheel; the screen names the sound (D-017). | | 1 | 2 | 1 | Two hands: the knob is at the back left, the wheel at the front right. Letting go without turning a knob counts as a click, and mutes Chords (D-015's click rule). |
| 4. Find a progression | Left hand plays roots, right hand taps or holds chord keys (D-023, D-039). The keys light the chord's notes; the screen writes it on the staff with its name and numeral. | 0 to 2 a chord | | | | **This is the design at its best.** Eyes stay on the music. Elevenths and thirteenths are one finger once the chord keys are latched. |
| 5. Loop it | Capture, under a thumb (D-023). | 1 | | | | **Under-specified**: the spec does not say how many bars are taken or where the loop starts. No hand leaves the keys. |
| 6. Drums, played in | Hold Drums and touch a key: that row now plays Drums from there (D-017). Play the beat. Capture. | 2 | 1 | 1 | 1 | Two hands for the hold and the touch, or one hand stretched about 130 mm from knob to key. The keys go light under the fingers if D-045 is built. |
| 6b. Drums, ready-made | Start the owner's own beat, or a default one (R-13). | | | | | **No way.** |
| 7. Chords stop as drums come in | Click Chords: it mutes on the next bar (D-016). With Capture pressed in the same bar, both land together. | 1 | | 1 | 1 | Works. Two presses inside one bar, one at the hood, one under a thumb. |
| 8. Bass, played in | Hold Bass and touch a key; play; Capture. | 2 | 1 | 1 | 1 | Two hands again. The drum row is now a bass row, or the other row is: the player must keep count of which row plays what. The keys' colours show it (D-013). |
| 8b. Bass, automatic | A bass that follows the chords (R-12). | | | | | **No way.** And the spec does not say whether it would follow chords that are muted. |
| 9. Sing, one hand on the effects | Hold Mic for a moment: the wheel now morphs the microphone's effects (D-017). Sing; turn and press the wheel (D-023). | | 1 | 1 | 1 | One hand is enough, which the microphone in the other hand needs. The same trap as step 3: the hold counts as a click and mutes the microphone. Where "half wet, half dry" is set is not said; the wheel's half-way point would be it if one end of the morph is dry. |
| 9b. Loop the voice | | | | | | **No way**: Capture takes the keys only. |
| 10. Bring the chords back | Click Chords. Or give the keys back to Chords (hold Chords, touch a key) and play them. | 1 | 0 or 1 | 1 | 1 | Works. |
| 11. A tune over the loop | Hold Lead, touch a key on the back row, play. | 1 | 1 | 1 | 1 | Two hands. Or play single notes on the Chords sound with no hold at all. |
| 12. Hands off for a guitar solo | The loop carries on (R-07). The rings, the keys' colours and the bar lights show the whole state from a step away. | | | | | **Works, and nothing read shows as much at a glance** (part 4). The guitar's effects follow the wheel only if Line was held last, so that hold comes before the guitar is picked up. |
| 13. Loop 16 bars of guitar | | | | | | **No way**, and any way that needs a press needs a hand off the guitar. |
| 14. Mix throughout | One knob a part: turn, click, or push and turn (D-016). | 1 a move | | 1 a move | 1 a move | **The strongest part of the design** (R-14). One hand, no hold, nothing to remember. A closed filter shows nowhere. |
| 15. Change the tempo | Hold Master and turn the wheel (D-034), or hold Master and turn knob 1 (D-019). | | 1 | 1 | 1 | The wheel way is one hand. The knob way is two: knobs 1 and 8 are over 200 mm apart. What a looped voice or guitar does when the tempo moves is not said. |
| 16. The last note | Click Master: it stops on the bar. | 1 | | 1 | 1 | Works. Switching off, and what is kept, are not designed. |

### The count, as the spec stands

For the performance with drums and bass played in, one sound chosen, and the vocal, the tune and the solo once each. Mix moves are left out; each is one press or turn, one trip, one look.

| | Count |
|---|---|
| Presses | 14, plus the chord keys |
| Holds | 5 |
| Trips off the keys | 10 |
| Looks at the hood | 9 |
| Moves that need two hands | 4 (one sound, three splits) |
| Steps with no way to do them | 4 of the owner's own: a ready-made beat, the automatic bass, looping the voice, looping the guitar |
| Steps not designed | 2: switching on, and what Capture takes |

## What the walk shows

1. **Four of the performance's own steps cannot be done.** They are not hard to add. They were never drawn.
2. **The dearest move is "which track do these keys play".** Hold a knob at the back, touch a key at the front: two hands, a look, and it happens three or four times a song. Every time, the music waits for it. It is needed far less when a part can start without the keys being handed to it (below).
3. **Holding to look costs a mute.** Twice in this walk a hold that turns nothing is read as a click.
4. **The guitar has no foot.** Every looper a guitarist owns is worked by foot. Here a loop of guitar needs a hand.
5. **Capture has to be trusted blind.** Nothing shows what it will take before the press.
6. **What works, works very well**: finding chords with the eyes on the staff, the mix on eight knobs, and walking away with the whole state readable.

## The same walk with the audit's proposals

D-046 (what Capture takes), D-047 (click an empty track to fill it), D-048 (a footswitch), D-049 (a hold is never a click), D-057 (it sleeps, and wakes in about a second) and D-059 (what the keys play when it wakes). All proposed; none is canon.

| Step | With the proposals | Press | Hold | Trip | Look |
|---|---|---|---|---|---|
| 1. Wake | One press; lights at once, sound in about a second; the keys play what they played last. | 1 | | | |
| 2. Tempo | Four taps on Master. A second tap cancels the stop the first one asked for. | 4 | | 1 | 1 |
| 3. Pick a sound | Hold Chords, turn the wheel, as before. Letting go no longer mutes. Still two hands. | | 1 | 2 | 1 |
| 4. Find a progression | As before. The bar lights fill in red as the phrase grows, so the eye sees what Capture would take. | chord keys | | | |
| 5. Loop it | Capture. It takes the phrase the lights show, rounded to whole bars. | 1 | | | |
| 6b and 7. Drums in, chords out | Click the empty Drums knob: the beat starts on the bar. Click Chords in the same trip: the knobs are 50 mm apart. | 2 | | 1 | 1 |
| 8b. Bass | Click the empty Bass knob: it follows the chord loop, heard or muted. | 1 | | 1 | 1 |
| 9. Sing | Hold Mic to take the wheel; the hold no longer mutes. | | 1 | 1 | 1 |
| 9b. Loop the voice | Click the Mic knob after singing: the last phrase loops. | 1 | | 1 | 1 |
| 10. Chords back | Click Chords. | 1 | | 1 | 1 |
| 11. A tune | The keys never left Chords. Play. | | | | |
| 13. Loop the guitar | Press the footswitch after the phrase. | 1 (foot) | | | |
| 16. End | Click Master. | 1 | | 1 | 1 |

| | As the spec stands | With the proposals |
|---|---|---|
| Presses | 14 | 13, with all four missing steps now done |
| Holds | 5 | 2 |
| Trips off the keys | 10 | 9, two of them for steps that could not be done before |
| Looks at the hood | 9 | 8 |
| Moves that need two hands | 4 | 1 (choosing a sound) |
| Steps with no way | 4 | 0 |

Playing the drums and the bass in by hand stays possible and costs what it costs now: one hold and one touch each. The proposals do not remove it. They make it a choice.

## Where the hands and eyes still pay

- **Every mute is a look at the hood.** The screen sits in the middle of the knob row, so the glance passes the staff on its way. A foot could take the commonest one (mute or unmute the last part touched), if the owner wants a second footswitch.
- **Tap tempo is four presses at knob 8.** It could be four taps on any key while Master is held, which keeps one hand home. Not proposed; noted.
- **The right palm rests over the wheel and the capture bar** when the right hand plays the back row's top notes. Only the mock-up will say whether it brushes them.
- **In the hammock the hood is the far edge.** A reach to it crosses the back row. Keys playing Drums fire in their first millimetre, so drums are safer on the front row.
