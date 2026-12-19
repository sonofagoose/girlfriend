# Second review of revision 4

*Reviewing agent, 2026-12-17. An independent read of revision 4 against revision 3. Fed: revision 5 (commit a038f0f). Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it; the spec's `[[sources]]` are the citations of record.*

---

Review of revision 4 (6c4baab against b98ea0c). Read-only; nothing changed. tools/check.py passes ("revision 4, 37 decisions 13 owner, 23 proposed, 1 superseded"); tree clean. Files: spec/instrument.toml, tools/check.py, drawings/ (screen.png, face.png, hood-states.png).

MUST-FIX

1. spec D-034.rules[2] gets its source backwards: "A hold takes the wheel only once its key is fully down, and wheel steps within about 40 ms of pressing or letting go count for the job the turn began in… (S-27)". Li 2005 (S-27) found "93% of Mode-In errors were caused by late button pressing"; its 37 ms window, which halves them, counts steps from just *before* the press in the held mode. This rule gives those steps to morph instead, so it keeps the commonest error and stretches it to 40 ms after the press. screen.png's Rules line repeats it. Fix: "steps from about 40 ms before a hold's key lands count for the held job; steps within about 40 ms after letting go still count for it."

2. spec D-034.not_a_shift_key and its alternatives set aside the owner's first idea with a rule the owner never approved: "The interaction principle rules out a shift key." [interaction] has status "proposed", as does D-017, where "No shift key" also appears. The owner's quote in D-034 names "a shift button" first, and D-019.owner_quote floats "the big morph knob under a certain shift setting". No alternative offers a Shift key. Fix: write "Claude's proposed interaction principle avoids a shift key", and add the alternative "A Shift key, as the owner first suggested", with its costs.

3. spec D-034.rules[5] makes a music mistake: "a move to the relative minor or major shifts no notes, only which chords the keys play." Under D-033.minor_keys (natural minor) and rules[6] ("the key's own chord on each of its seven notes"), C major and A minor put the same chord on every note. Only the home chord, the numerals and the name change, so the wheel press spent on this flip changes nothing the seven notes play. Fix: say so, or define minor with a major V.

SHOULD-FIX

4. An owner decision depends on a proposal. D-030.history records "the knobs 25.1 mm apart", which fits only with D-037 (proposed): the 58.5–60.3 mm glass is wider than the 52.4 mm gap. tools/check.py line 127 accepts glass_mount from hood.compass.proposed, so the check passes only on a proposed value. D-030.amended_by = ["D-032", "D-034"] also leaves out D-033 (staff 1.65 to 1.53 mm), D-036 ("amends D-030's option D") and D-037. Fix: add them, plus a history line: "found after the choice: 25.1 mm holds only with the glass under the light board (D-037, proposed)". Have check.py say the pass is conditional.

5. D-034.not_a_shift_key's evidence is selective and partly unsourced: "The complaints the research found are about unmarked combinations… and about holds that need two hands (S-28)." The research summary also lists "pattern-wiping FUNC slips, accidental tempo bumps, touch-triggered mode jumps, stuck modes", which named holds can suffer too. The complaints about two-handed holds come from Elektronauts posts that are not in S-28. Fix: list them all and cite the posts.

6. D-035.why: "only a motor gives one wheel both". Its own ratchet ("clicks or free spin") and brake ("clicks and stops") alternatives do too. Fix: "only a motor gives each job its own click and push-back".

7. D-036.what: "The Bass track is written an octave above its sound, as bass parts are." On a grand staff with the chords at pitch this misstates the lowest note. A bass G2 under C3-E3-G3 sounds C/G but is written as G3, so the staff reads as root position while D-029 names it C/G. The 8vb rule that follows already handles low notes. Fix: drop the sentence.

8. The key signature differs from the owner's app, and nothing says so. D-033.spelling: "The key signature on the staves uses the same sharps or flats"; screen.png callout 7: "The key signature follows the key." The owner's app screenshots, in C, show Em with one sharp, F with one flat and C with none: the signature follows the chord. Fix: name the difference in D-033, or follow the app.

9. The drawing labels understate what is proposed:
   - screen.png's header calls D-033 only "the division and sizes".
   - Callouts 1 and 2 (the app's colours; the sounding chord lit white) come from D-033 but carry no tag.
   - Callout 3 puts D-033's "Every key keeps its place, C at the top" under D-031's owner tag.
   - Callouts 6 (D-029) and 7 (D-036), and the subhead "D-034: Key above Voicing…", lack "proposed".
   - face.png's "Drawn as proposed: …(D-033)" leaves out the lines, the colours and the white chord.
   Fix: add "(D-0xx, proposed)" tags, and make the header say "division, sizes, colours and lines".

10. D-033.alternatives[0] (the literal layout) gives only its cost. By [decisions.literal] its middle is 31.84 mm wide against 25.85, about 6 mm more room for the staves, which the owner wanted (D-030.owner_quote_2). Fix: add "but a middle about 6 mm wider".

11. D-034.placement: the guidance "guards against accidental presses… no standard covers a thumb that holds one control…". That deals with the keys against the wheel, but Key and Voicing are two thumb buttons 1 mm apart, exactly the 25 mm rule's case (S-23). Fix: say so, and add it to the mock-up test.

NITS

12. Q-15.decides, D-034.human and S-22: "reviewers and owners call it the standout feature". One owner wrote "a standout feature"; MusicRadar's quote lacks the word.
13. D-033.legibility: "33 to 37 cm (S-25)". S-25 has only Boccardo's 37 cm; the 33 is Chen 2022 and Boccardo 2023, from the notes. Add them.
14. [hood.compass.proposed].daylight: "IPS panels of this size reach 850 to 1200 nits". Standard ones reach 320–480 (S-30); write "bright versions", as Q-08 does.
15. D-034.rules[3], "Pressing the wheel counts only under Key", reads as banning the morph press at rest (D-023). Write "Among the holds, …".
16. screen.png's Rules line says "8 more in the spec" but lists 7; chords in the key is missing.
17. D-037: "window is cut a little larger than the picture" eats into the 1.72 mm, and check.py ignores the window; state its margin. Its alternatives[2], "The 2-inch panel: fits beside the rings", is unsourced, and D-030 says those figures were "not checked against a datasheet": the same picture-versus-glass trap.
18. D-032.what drops the owner's "colored" (owner_quote_2). D-033 colours 6 of the 24 cells, as the app does; say that is how "colored" was read.

CHECKED, NOTHING FOUND
- Owner records D-030, D-031 and D-032: faithful, apart from 18.
- README.
- hood-states.png: dims only if D-034 is the owner's; its tempo display predates revision 4.
- Music in all the drawings: spellings, key signatures, KEY_STEPS, IV6 for C/E in G, minor-key colours against the app.
- Arithmetic: D-033's legibility and literal fonts, the 4.16 mm corner miss, side cells 31–44% larger, D-037, 99 mm, 4.29° cogging, the 4.4× trackball rise.
- Sources: S-25, S-26, S-29 and S-30 figures; S-23 and S-24 values; S-28's Digitakt and Polyend claims; HP-5.

Background: the memory notes on no-drift and the canonical spec were read; they match the task. Worth saving (from the owner's app screenshots): the app's key signature follows the chord, not the key.