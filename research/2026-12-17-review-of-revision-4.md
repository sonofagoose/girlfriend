# Review of revision 4

*Reviewing agent and verifying agent, 2026-12-17. One agent reviewed revision 4 of the spec and drawings; a second tried to refute each finding. Fed: revision 5 (commit a038f0f), which made the corrections. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it; the spec's `[[sources]]` are the citations of record.*

---


## Summary

The music theory and staff notation check out: circle order, relative minors, the G and D wedges with their numerals and colours, staff steps, key signatures and inversion labels; screen.png also labels D-033 and D-034 honestly as proposed. But revision 4 presents D-033's picture and D-034's dimming as settled in face.png and hood-states.png, gives wrong body depths in screen-options.png, never checks that the 2.4-inch glass fits between knobs 4 and 5, and builds D-034 on wheel clicks that the spec's motorless wheel with no detents cannot give.

## Findings

### F1 (high): drawings/face.js

**Where.** face.png: the screen (face.js line 163) and legend item 3 (line 308). hood-states.png: all three scenes (hood.js lines 105-114) and the footer (line 143).

**Problem.** Both drawings are meant to show the design as it stands, yet both draw the proposed D-033 picture: mitred corners, side bands 1.8 times as thick, the app's colours, numerals in the cells and a white sounding cell. They also draw D-029's name and numeral row. hood-states.png adds D-034's dimmed border and the held-Master '96 BPM'. Neither drawing says any of this is proposed. Worse, face.png's legend credits the picture to D-030 and D-032 (owner) and says its lines point at the centre, which the drawn corner lines do not. The owner could take D-033 and D-034 as already settled.

**Evidence.** README line 16: 'Nothing becomes canon until the owner approves it'. D-033 and D-034 have status 'proposed' (spec lines 964 and 1020). face.js shows D-034's keys only once D-034 has owner status (line 166, legend lines 312-314), but it calls picture(..., SCENE_FACE) with no status check (line 163). Legend item 3 renders as 'Screen: ... (D-030, owner). One view, never two: ... straight lines between them pointing at the centre ... (D-032, owner)'. hood.js line 113 sets dim: 0.35 and '96 BPM', sized from D-033's layout fonts. The hood footer gives a status only for the bar lights. face.png's footer says 'Every value here is proposed unless the spec marks it owner', and legend item 3 marks the picture owner.

**Suggestion.** In both drawings, label the picture 'division, colours and labels as D-033 (proposed) would make them' and the dimming and large tempo as D-034 (proposed), in the legend and in the hood footer. Alternatively, gate them by status, as face.js already does for the Key and Voicing keys. Split legend item 3 so that what the owner approved (one view, two rings, cell against cell, no bubbles) reads separately from D-033's mitred corners.

**Verdict: confirmed.** face.js line 163 calls picture() without checking status, while line 166 does check D-034's status before drawing the open area. picture() always uses D-033's layout (picture.js line 165). So face.png and all three hood-states scenes show D-033's version: mitred corners, side bands 1.8 times as thick, the app's colours, numerals in the cells and a white sounding cell. hood.js lines 107 and 113 add the 0.35 dimming and '96 BPM' in D-033's held_number size, which is D-034's screen field. Legend item 3 says '(D-030, owner) ... pointing at the centre ... (D-032, owner)', but the drawn corner lines miss the centre by about 4.2 mm. The hood footer gives a status only for the bar lights, and neither drawing mentions D-033. Small corrections: the chord's name above the staff is option D's, so it is owner-approved; only the numeral and the 'root' label come from D-028 and D-029 (proposed). The at-rest scene is at hood.js lines 98-103, not 105-114. The dimming and 96 BPM were already in the HEAD drawing, but then the whole compass was proposed. For the division itself, a label is the fix that works: gating by status would need an owner-only division, and none exists. The dimming and the large tempo can be gated.

### F2 (high): spec/instrument.toml

**Where.** [hood.compass] panel_glass (line 362); [hood.knobs] pitch (line 311); D-030 option D panel and opening (lines 931-932); D-034 cost (line 1043); the D-030 pitch check in tools/check.py

**Problem.** The 2.4-inch panel's glass is too wide for the space between knobs 4 and 5, and nothing checks this. The knob pitch of 25.1 mm was computed from the 48.96 mm picture, not from the 58.5-60.3 mm glass. The hood was deepened 4 mm for the glass's 42.7 mm height, but the glass's width was never checked against the knobs. No drawing outlines the glass, so the owner cannot see the conflict. D-034's claim that 'the screen's glass sits in a simple bezel' has no room behind it.

**Evidence.** knobCentres() puts knobs 4 and 5 at x 94.85 and 171.15, 76.3 mm apart. Their light rings (radius 11 mm with 0.95 mm dots, hard-coded in hood.js line 62 and face.js line 143, not in the spec) leave 52.4 mm between them; the 16 mm discs leave 60.3 mm. Even centred, 58.5-60.3 mm of glass reaches to within 8.0-8.9 mm of each knob's centre, inside its light ring. The driver's ledge makes one end longer still, so it sits under knob 4 or 5, not 'beside' it as line 931 says. Using the glass width as D-030's 'opening' takes (60.3 - 48.96)/8, about 1.4 mm, off the pitch. That gives about 23.7-23.9 mm, under the 25 mm minimum (S-10) that check.py enforces.

**Suggestion.** Before the owner relies on 25.1 mm, check the glass outline and its ledge against knob 4's and 5's sensor, light ring and well, for example in a section drawing. Put the ring radius and panel_glass into the spec and check.py. If it does not fit, the choices are: a panel with its ledge on a long side, a stacked mechanical layout, a smaller panel, or telling the owner that the pitch drops below 25 mm. Remove 'simple bezel' until this is checked.

**Verdict: confirmed.** knobCentres() puts knobs 4 and 5 at x 94.85 and 171.15, 76.3 mm apart. The 11 mm ring radius and 0.95 mm dots are hard-coded in face.js line 143, hood.js line 62 and screens.js line 89. That leaves 52.4 mm between the rings' outer edges and 60.3 mm between the discs. Centred glass 58.5-60.3 mm wide ends 8.0-8.9 mm from those knob centres, inside the light rings. If the ledge takes most of the 9.5-11.3 mm of extra glass, that end comes within about 4-6 mm of a knob's centre, under its disc. Taking the glass width as the opening gives (133 - 29.25 to 30.15 - 8.1)/4 = 23.9 to 23.7 mm, under the 25 mm minimum. Nothing in check.py or drawings/ reads panel_glass. Two corrections to the suggestion. panel_glass is already in the spec (line 362), so what it needs is a check and a drawn outline. And the clash is in plan view, so mounting the glass below the ring board is a real option, as the finding lists. 'Simple bezel' compares a fixed mount with option D's mount over a switch. It should be marked unchecked rather than deleted.

### F3 (high): spec/instrument.toml

**Where.** D-034 holds for Key and Voicing (lines 1030-1031), human (line 1042), cost (line 1043); [open_area.morph_wheel] what (line 401)

**Problem.** D-034 walks the key 'one fifth per click' and the voicing 'one inversion per click'. It also says turning the key a fifth per click 'comes back' as D-022's best part. But the wheel has no clicks. It is a smooth, motorless morph wheel, and it has to stay smooth to morph. Real clicks would need detents, which would notch every morph, or a haptic motor, which the spec rules out ('no motor') and the cost line does not count. The steps per turn are not given either. This claim is at the centre of D-034's case.

**Evidence.** Line 401: 'a flat clear wheel with a ring of 24 lights, no motor'. D-023 (line 799): 'a 44 mm morph wheel that also senses pressing down'. The spec gives the wheel no detent anywhere. D-022 (line 790) had 'a turning ring with 12 clicks'. The D-034 cost line, 'two plain keys instead of a detented roller', counts nothing for clicks.

**Suggestion.** Say how a step will be felt. One option is software steps shown on the ring of 24 lights with no tactile click; then drop 'per click' and 'comes back'. The other is a haptic or switchable-detent wheel, with its cost. Give the steps per turn and redo the cost line.

**Verdict: confirmed.** Line 401 describes the wheel as 'a flat clear wheel with a ring of 24 lights, no motor', and D-023 (line 799) as a wheel that 'also senses pressing down'. A search of the spec finds no detent or step count for the wheel anywhere. The roller, by contrast, is explicitly 'clicky' (line 396), and D-022 had '12 clicks' (line 790). D-034's holds (lines 1030-1031) and its human field (line 1042) depend on 'per click' and on the click 'coming back'. The cost line (line 1043) counts no detent or haptics. Note that the wheel already picks sounds in steps without clicks (D-017), so software steps fit the design; only the tactile claim fails.

### F4 (medium): drawings/screens.js

**Where.** Numbers line (line 207) and option A's text in screen-options.png and .svg

**Problem.** screen-options.png gives wrong body depths: 158 mm for options B and D and 162 mm for C. The spec, and the drawing's own cost lines, say 154 and 158. Option A says 'hood and body as today', but today's hood and body are option D's (48 and 154 mm).

**Evidence.** Line 207 adds o.hood_extra to SPEC.body.depth. Revision 4 already raised body.depth to 154 (spec line 191: '150 until revision 3'). The SVG prints 'hood 4 mm deeper, body 158 mm deep' just above 'The body grows from 150 to 154 mm deep'. HOOD (line 18) was correctly moved to baseline_hood_depth; the body depth was not.

**Suggestion.** Compute the depth as the baseline body (150, or body.depth minus the chosen option's hood_extra) plus o.hood_extra. For option A, say 'hood and body as before D (44 and 150 mm)'.

**Verdict: confirmed.** Line 207 prints SPEC.body.depth + o.hood_extra, and body.depth is now 154. The SVG reads 'body 158 mm deep' for B and D and '162 mm deep' for C, next to their own cost lines saying '150 to 154' and '150 to 158'. HOOD (line 18) was moved to baseline_hood_depth, but the body depth was not. Option A's 'hood and body as today' now means 48 and 154 mm, but A is drawn at the 44 mm baseline hood.

### F5 (medium): spec/instrument.toml

**Where.** [hood.compass], lines 357-369

**Problem.** The table's status changed from 'proposed' to 'owner' and brought along fields the owner never decided: screen_shows (including a touched knob's name and the tempo while setting it), no_menus, daylight, and a touch field that itself says 'undecided'. Those fields came from D-022, which was proposed and is now superseded. README defines owner as 'the owner decided or asked for it, quoted in the decision'.

**Evidence.** At HEAD, [hood.compass] had status 'proposed' and decision 'D-022', with identical screen_shows, no_menus and daylight lines. Revision 4 has status 'owner' and decisions D-030, D-031 and D-032. The daylight line ('fades in full sun, so nothing depends on it') assumes an emissive screen, which Q-08 leaves open; Q-08 is unanswered and decides hood.compass.screen.

**Suggestion.** Keep only the D-030, D-031 and D-032 content under owner status. Move screen_shows, no_menus, daylight and touch into a proposed sub-table, or mark each one, and point daylight at Q-08.

**Verdict: confirmed.** In the HEAD diff, screen_shows, no_menus and daylight are unchanged context lines under status 'proposed' and decision D-022. Revision 4 changes the status to 'owner' with D-030, D-031 and D-032. The touched-knob and tempo items in screen_shows come from D-015, D-019 and D-022 (proposed or superseded), and no_menus from D-022 and D-025 (proposed). daylight assumes an answer to Q-08, and Q-08 records none. touch says 'undecided'. README line 23 defines owner as 'the owner decided or asked for it, quoted in the decision'.

### F6 (medium): spec/instrument.toml

**Where.** D-032 what (line 955)

**Problem.** D-032 is an owner decision, but its text records Claude's choices as the owner's. It says 'a thin dark line as the only gap', though the owner offered a white or a black line. It also drops the owner's 'split up evenly' and 'evenly spaced', and D-033 departs from exactly that.

**Evidence.** Owner quote (line 957): 'have each key split up evenly ... with just like a white line between them or like a black line between them'. Owner quote 2: 'a nice, evenly spaced and colored ... cells'. D-033 lists the line colour as an alternative still to choose (line 975: 'the owner offered either'), yet D-032 has already fixed it as dark.

**Suggestion.** Reword D-032 in the owner's terms: 'a thin line, white or black, between cells; each key split up evenly'. Leave the line colour and the exact division to D-033.

**Verdict: confirmed.** D-032's what field fixes 'a thin dark line'. The owner's quote offers 'a white line ... or ... a black line', and D-033's alternative at line 975 still treats the colour as open ('the owner offered either') and picks black for Claude's reasons. D-032 says each cell 'fills its share', dropping 'split up evenly' and 'evenly spaced'. D-033's cells are uneven, as F7's areas show.

### F7 (medium): spec/instrument.toml

**Where.** D-033 what, human and alternatives (lines 967-976)

**Problem.** D-033 does not plainly tell the owner where it bends D-032's words. The four corner lines do not point at the centre, and the cells are not even. The literal version is described as 'Drawn and set aside', but it appears in no drawing the owner can see.

**Evidence.** With band_top [3.05, 3.37] and side_ratio 1.8, each corner line runs at 29.0 degrees, against 36.9 degrees for the diagonal (7.8 degrees flatter). Extended, it misses the centre by about 4.2 mm, crossing the vertical centre line 4.8 mm above it. Cell areas from picture.js's bandCells geometry: outer ring, top and bottom cells 43.5-45.6 mm² and side cells 59.7-62.6 mm², so side cells are a third to nearly half larger; inner ring, 33.4-40.8 mm² against 48.4-58.5 mm², up to three quarters larger. drawings/ has no rendering of either alternative described as drawn (lines 972 and 976).

**Suggestion.** Add a plain sentence to D-033, for example: 'This bends two of your words: the corner lines miss the centre by about 4 mm, and side cells are up to half larger than top ones (three quarters on the inner ring).' Render the literal version next to D-033 in screen.png so the owner can compare.

**Verdict: confirmed.** Recomputed from frame(). The rectangles are (24.48, 18.36), (18.99, 15.31) and (12.924, 11.94). Each corner line runs at 29.05 degrees, against 36.87 degrees for the diagonal. Extended, it misses the centre by 4.16 mm and crosses the vertical centre line 4.76 mm from it: above for the top corners, below for the bottom ones. Shoelace areas of bandCells() (before the line inset) match exactly: outer ring 43.5-45.6 mm² top and bottom against 59.7-62.6 mm² on the sides (31-44% larger); inner ring 33.4-40.8 against 48.4-58.5 mm² (up to 75% larger). In the literal version the cells in each band would all be equal, because it is a stretched copy of a square layout. Every picture() call in drawings/ uses the default D-033 layout, so neither alternative described as drawn appears in any drawing.

### F8 (medium): spec/instrument.toml

**Where.** D-033 first alternative (line 972) against human (line 968)

**Problem.** The alternative gives font sizes ('majors 2.33 mm, minors 1.86 mm'), while D-033's human field gives capital heights (2.2 and 1.75 mm). Read side by side, the alternative looks larger (2.33 against 2.2), which contradicts 'about a fifth smaller' and muddles the owner's main comparison.

**Evidence.** 2.33/3.0 and 1.86/2.4 are both 0.78, so these are font sizes. At Inter's 0.73 (line 989), their capitals are about 1.70 and 1.36 mm.

**Suggestion.** Give both in the same unit, for example 'capitals 1.7 mm for majors and 1.36 mm for minors, against 2.2 and 1.75'.

**Verdict: confirmed.** 2.33/3.0 = 0.777 and 1.86/2.4 = 0.775, so the alternative gives font sizes. Their capitals at 0.73 are about 1.70 and 1.36 mm, against the human field's 2.2 and 1.75 mm capitals. Read side by side, '2.33' looks larger than '2.2'.

### F9 (medium): drawings/picture.js

**Where.** middleStaff's name row (lines 123-146); README line 37

**Problem.** The name row cannot hold seventh chords. The instrument plays them (chord types 6, 7, M7 and 9), and D-034 promises 'R, 1, 2 (and 3 for a seventh) on the name row'. No renderer checks this row, so README's new claim that 'a drawing fails if any name overflows its cell' is not true here.

**Evidence.** A scratch render with picture.js, outside the repo, gave these gaps between the name and the item to its right. The drawn 'C/E' clears the held-Voicing strip by only 0.24 mm. A one-letter name with the four-item strip overlaps it by 0.53 mm. 'Cmaj7/E' with the strip overlaps by 10.55 mm, and 'D7/F♯' by 6.64 mm. At rest, 'Cmaj7/E' with 'IV65 · inv 1' overlaps by 6.28 mm, and 'Am7/G' with 'ii42 · inv 3' by 3.72 mm. Only the border cells and middleText carry data-maxw (lines 152-153 and 187-192).

**Suggestion.** Lay the row out for the longest names, for example with the strip on its own line or with shrink-to-fit. Add data-maxw or a collision check to the name row, and narrow the README sentence until that is in place.

**Verdict: confirmed.** Measured with Inter Bold and SemiBold advance widths, kerning applied, with a fallback font for ♯ and ♭. The name starts at x -4.294 mm. The three-item strip starts at 1.149, the four-item strip at -2.601, and the info text ends at 12.049. This reproduces the finding: C/E clears the strip by 0.24 mm; 'C' overlaps the four-item strip by 0.53; Cmaj7/E by 10.55; D7/F♯ by about 6.6; Cmaj7/E against 'IV65 · inv 1' by 6.29; Am7/G against 'ii42 · inv 3' by 3.73. The problem is broader: plain triads fail too. Am/C overlaps the three-item strip by 2.9 mm and 'vi6 · inv 1' at rest by 0.9. F♯m/A overlaps 'vi6 · inv 1' by 1.8, Em/G overlaps 'iii6 · inv 1' by 0.4, and C/G overlaps 'IV64 · inv 2' by 0.15. So the row layout has to handle minor triads in inversion, not just sevenths. Only middleText and the border cells carry data-maxw. The README sentence is at line 36.

### F10 (medium): spec/instrument.toml

**Where.** D-030 option D what (line 930) against [interaction] octave and splits (lines 412-413); face.js scene (lines 272 and 298)

**Problem.** The canon rule 'the back row on the treble staff, the front row on the bass staff' conflicts with per-track registers and splits. A bass line played on the back row would be written on the treble staff, and a lead played on the front row on the bass staff.

**Evidence.** [interaction] octave: 'each track plays in its own register, so either row can play bass, chords or a lead'. face.png's own scene is 'back row on Bass to B4 and Lead from C5' (the back row is C4-G5, line 222), so under the rule its bass notes would go on the treble staff. The face picture happens to show only the Chords triad and Lead's E5, so the drawing does not reveal the problem.

**Suggestion.** Propose, for the owner to approve since D-030 is canon, that each note is written on the staff its sounding pitch falls on (split at middle C), or that each track uses the staff of its register.

**Verdict: confirmed.** D-030's option D (owner, line 930) assigns staves by row, while [interaction] octave (line 413) gives each track its own register on either row, and splits (line 412) apply. The face scene puts Bass on the back row from C4 to B4. SCENE_FACE shows only Chords C3 E3 G3 (bass staff steps 3, 5, 7 from G2) and Lead's E5 (treble step 7 from E4), so the drawing does not reveal the clash. Under the rule, a bass note from the back row goes on the treble staff: either at the key's pitch, which is the wrong register, or at the sounding pitch, under many ledger lines.

### F11 (medium): spec/instrument.toml

**Where.** D-034 Key hold and Key tap (lines 1030 and 1034); [hood.compass] (lines 357-369)

**Problem.** Revision 4 dropped the only rules about what a key change does to the music: 'loops follow, because chords are kept as scale degrees', and the definition of chords in the key ('one finger plays the key's own chord on each root'). D-034 does not say whether recorded loops follow the key or when a change takes effect. With one fifth per step, going from C to A passes through G and D, and if the loops follow at once each of those keys is heard.

**Evidence.** HEAD lines 362-363 (ring_turn and press) are gone, and 'scale degrees' and 'own chord' no longer appear anywhere. 'Chords in the key' appears only at lines 790, 792, 930 and 1034, and none of them defines it. Elsewhere the spec states timing explicitly, for example 'mute or unmute on the next bar' (line 326).

**Suggestion.** State in D-034 whether loops follow the key (as scale degrees), whether a change lands when Key is released or on the next bar, and what chords in the key are.

**Verdict: confirmed.** HEAD lines 362-363 held 'loops follow, because chords are kept as scale degrees' and 'one finger plays the key's own chord on each root'. A search finds neither phrase in revision 4. 'Chords in the key' appears only at lines 790, 792, 930 and 1034, and none of them defines it. D-034 gives no timing, whereas the spec states it for muting ('on the next bar', line 326) and for capture ('starting on the bar', line 380).

### F12 (medium): spec/instrument.toml

**Where.** D-034 holds, taps and screen (lines 1026-1039)

**Problem.** D-034 leaves five cases undefined. (1) Two holds at once: with Key and a track's knob both held, does touching a note set the key (D-034) or make a split ([interaction].splits)? Which hold owns the wheel for Key with Voicing, or Key or Voicing with Master or a track? (2) Taps: nothing says a tap of Key or Voicing counts only if the wheel was not turned or pressed and no note was touched, the rule that the knobs and D-030's screen press had, and no time limit is given. (3) 'Press the wheel for the relative minor or major' uses a wheel that senses pressure continuously for morphing, and fingertips press down while turning a flat wheel, so a turn could flip major and minor; there is no threshold, no 'only if not turned' rule, and the press is undefined under the other holds. (4) Screen: 'Held Master: the tempo, large' and 'Held track: the sound's name, large', but during those holds the other seven knobs become Tempo to Lights (D-019) or Tone to Drive (D-017), and touching any knob names it. D-032 says the middle shows whatever is being changed, so what shows while Swing turns with Master held, or when a knob is touched? (5) 'The same note again for its minor': within what time, and must Key still be held?

**Evidence.** [interaction].splits (line 412): 'hold a track's knob and touch a key: that row plays the track from that key rightwards'. [hood.knobs].click_rule (line 318): 'a press counts as a click only if the knob was not turned'. D-030 option D (line 930): 'a press counts only if no note was touched'. morph_wheel press_down (line 404): 'more of it'. [hood.knobs].touch (line 317): 'touching a knob names it on the screen'. D-032 (line 955): 'whatever is being changed while it is changed'.

**Suggestion.** Add a short rules block to D-034. It should say: which hold wins, and who owns note touches; that a tap counts only without a turn, a wheel press or a note; a press threshold and an 'only if not turned' rule for the wheel; what the press does under each hold; what the middle shows when a knob is turned or touched during a hold; and the time window for the second touch.

**Verdict: confirmed.** I checked every quoted line (412, 318, 930, 404, 317 and 955). D-034's holds, taps and screen fields (lines 1026-1039) leave all five cases open. They say which hold wins when two are held. They give no tap rule like the knobs' click_rule or option D's 'only if no note was touched'. They give no threshold, and no 'only if not turned' rule, for a press on a wheel that senses pressure. They do not say what the middle shows when a knob is turned or touched during a Master or track hold. And they give no time window for the second touch of the same note.

### F13 (medium): spec/instrument.toml

**Where.** D-034 no_tempo_key (line 1041) and second alternative (line 1047)

**Problem.** 'Holding Master already gives the wheel the tempo' is circular, because nothing in the design does that today; D-034's own holds list adds it. Dismissing the owner's floated Tempo button as 'redundant with holding Master' hides the trade-off: Master is about 99 mm behind the wheel, so Master plus wheel takes both hands, whereas a Tempo key next to the wheel would work with one hand, like Key and Voicing.

**Evidence.** D-019 (line 733) and [hood.knobs.hold_master] give the wheel nothing; holding Master turns the other knobs into settings. In body coordinates, Master's centre is at about (246.45, 126.5) and the wheel's at (231.4, 28.4). Owner quote (line 1023): 'maybe there's, like, global key button or a global tempo button'.

**Suggestion.** Drop 'already'. State the trade-off, one key fewer against one-handed tempo, and offer the Tempo key as a real option.

**Verdict: confirmed.** D-019 (line 733) and [hood.knobs.hold_master] (lines 342-346) give the wheel nothing. Only D-034's own holds list (line 1029) gives it the tempo, so 'already' rests on the proposal itself. Master is at (246.45, 126.5): knobCentres() gives the x, and the y is 104 + 24 - 1.5. The wheel is at (231.4, 28.4) in openarea.js, about 99 mm away. The Tempo knob under Master does make tempo reachable already, but that also takes Master held plus a second control. A Tempo key beside the wheel would work with one hand, like Key and Voicing.

### F14 (medium): drawings/openarea.js

**Where.** holds variant (lines 43-51); D-034 what, 'under the right thumb', and key_size (spec lines 1024 and 1038)

**Problem.** Nothing checks D-034's claim that the thumb can hold a key while the fingers turn the wheel, and the layout is tight. The keys are 1.7 mm from the chord types on one side and 1.7 mm from the pressure-sensing wheel on the other (the roller had 3.2 mm). A thumb pad is wider than the 11 mm key, so it can catch a chord type or the wheel. The Key key sits beside the wheel's far half. With the thumb anchored, the fingers get only a short arc before they must re-grip, and the spec gives no steps per turn, so it is unknown how many fifths fit in one stroke. Removing the roller also loses two things D-034 does not mention: holding a chord type with the thumb while re-voicing, and re-voicing without taking the wheel off morphing.

**Evidence.** openarea.js geometry in body mm: Voicing key x 196.7-207.7, y 5.2-28.1; Key key y 29.1-52.0; wheel centre (231.4, 28.4), radius 22, left edge at x 209.4. Chord types: 'hold: use it only while held' (spec line 391).

**Suggestion.** Test with a 1:1 printed mock-up across hand sizes. Widen the gaps to at least the roller's 3.2 mm, or raise the keys or recess them below the wheel. Give the steps per turn. Add the two losses to D-034's human field beside Q-15.

**Verdict: confirmed.** From openarea.js: the chord types end at x 195; the keys run from x 196.7 to 207.7 (ckx + 2cp + 0.7, 11 mm wide); the wheel's edge is at 231.4 - 22 = 209.4. That leaves 1.7 mm on each side, where the roller (x 198.2-206.2) left 3.2 mm. Voicing runs y 5.2-28.1 and Key 29.1-52.0, so Key sits beside the far half of the wheel, whose centre is at y 28.4. Nothing in the spec or the tools checks the grip, and D-034's human field names only the speed cost (Q-15). Both losses follow from D-023's layout and chord_types.hold (line 391). Catching a neighbour with the thumb is a plausible risk to test, not a proven fault.

### F15 (low): drawings/picture.js

**Where.** MAJ and MIN (lines 17-18); staff() (lines 101-110)

**Problem.** Because the cell names are fixed, chords are misspelled at the F♯/D♭ seam. In F♯ major, V shows as D♭ (should be C♯) and iii as B♭m (A♯m). In D♭ major, IV shows as F♯ (G♭) and ii as D♯m (E♭m). The same happens in D♯ minor and B♭ minor. staff() draws only sharps, so no flat key signature (F, B♭ and so on) can be drawn for a held Key.

**Evidence.** MAJ = C G D A E B F♯ D♭ A♭ E♭ B♭ F; MIN = Am ... D♯m B♭m ... Dm. Line 110 draws ♯ only. All other spellings, the relative minors, the G and D wedges with their numerals and colours, the staff steps, the key signatures and the inversion labels check out.

**Suggestion.** Respell cells by key, which a screen can do (C♯ and A♯m in F♯ major, G♭ and E♭m in D♭ major), and add flats to staff().

**Verdict: confirmed.** Worked through: F♯ major is F♯ G♯ A♯ B C♯ D♯ E♯, so V is C♯ and iii is A♯m, but keyChords() gives MAJ[7] D♭ and MIN[7] B♭m. D♭ major is D♭ E♭ F G♭ A♭ B♭ C, so IV is G♭ and ii is E♭m, but it gives F♯ and D♯m. D♯ minor gets D♭ and B♭m for VII and v (should be C♯ and A♯m), and B♭ minor gets F♯ and D♯m for VI and iv (should be G♭ and E♭m). B, A♭, G♯m and Fm are fine. staff() (line 110) draws only ♯. The rest checks out: the relative minors; the G wedge (C IV, G I, D V, Am ii, Em vi, Bm iii); the D wedge (G IV, D I, A V, Em ii, Bm vi, F♯m iii); treble steps 2, 5 and 7 as G4, C5 and E5; bass steps 3, 5 and 7 as C3, E3 and G3; the G and D key signatures (F5 and F3; plus C5 and C3 for D); and IV6 for a first inversion.

### F16 (low): spec/instrument.toml

**Where.** D-033 what, last sentence (line 967); keyChords in picture.js (lines 20-30)

**Problem.** 'B° lights Bm's cell' means the white sounding cell reads 'Bm' while B° sounds. The rule 'the ring of its third' does not apply to sus chords, which have no third, even though the rule then places them outside. Minor keys' six chords, numerals and colours are defined only in a code comment, not in the spec.

**Evidence.** 'A chord lights the cell of its root in the ring of its third: major and sus chords outside, minor and diminished ones inside, so B° lights Bm's cell.'

**Suggestion.** Say whether the lit cell shows the sounding chord's name. Word the sus rule directly ('sus chords light the major ring'). Add the minor-key rule to D-033.

**Verdict: partly.** The first point is real. picture() labels each cell with its fixed name, so while B° sounds the white cell reads 'Bm', and while Csus4 sounds it reads 'C'. The spec does not say what the cell should show. The minor-key point is also real: the six chords of a minor key (natural minor: i, iv, v, III, VI, VII) and the rule that their colours follow the relative major's functions exist only in picture.js keyChords() and its comment. The sus point is not a defect: line 967 already says plainly 'major and sus chords outside'.

### F17 (low): spec/instrument.toml

**Where.** D-033 human (line 968) and legibility (line 978)

**Problem.** D-033 lists its text sizes but leaves out the smallest: the numerals inside cells, at 0.78 of the name's size. Those are a 2.34 mm font in major cells and 1.87 mm in minor cells, where lowercase ii, iii and vi stand about 1 mm tall. The legibility line points to 'task 1', which means nothing to the owner.

**Evidence.** numeral_ratio = 0.78 (line 992); picture.js line 178 sets nz = fz * F.numeral_ratio.

**Suggestion.** State the sizes of the numerals in the cells. Replace 'task 1' with a description of the reading-distance research, or an open-question id.

**Verdict: confirmed.** numeral_ratio 0.78 gives numerals of 2.34 mm in major cells and 1.87 mm in minor cells. Inter SemiBold's x-height is 0.546 of the font size, so lowercase ii, iii and vi stand about 1.0 mm tall (about 1.4 mm to the dot of the i). That is smaller than anything D-033's human field lists; the smallest there is 1.46 mm capitals. 'task 1' (line 978) is an internal work item and means nothing to the owner.

### F18 (low): drawings/openarea.js

**Where.** Key and Voicing key labels (line 48)

**Problem.** In 2.7 mm type, 'Voicing' measures about 9.8 mm on an 11 mm key, leaving about 0.6 mm each side inside 2.2 mm rounded corners. Open-area labels carry no data-maxw, so a longer label would overflow without the renderer noticing.

**Evidence.** Scratch measurement outside the repo: 'Voicing' 9.78 mm wide, 'Key' 4.94 mm, both at font size 2.7.

**Suggestion.** Use a smaller size for the Voicing label, and give open-area labels data-maxw.

**Verdict: partly.** The measurement is right: in Inter SemiBold at 2.7 mm, 'Voicing' is 9.78 mm wide and 'Key' 4.93 mm, leaving about 0.6 mm each side on an 11 mm key. openarea.js label() sets no data-maxw, so nothing would catch a longer label. But the rounded corners have nothing to do with it. Each key is 22.9 mm tall and the label sits at its middle, about 10 mm from the 2.2 mm corners, and the label does fit.

### F19 (low): drawings/face.js

**Where.** face.js tag 3 (marks.compass, line 171, placed with no offset at line 288); screen.js MARKS[0] (line 37)

**Problem.** In face.png, tag ③ sits on the screen's bottom-left corner and covers part of the A♭ and D♭ corner cells. In screen.png, mark ①'s leader runs from G's cell across D's cell and the mitre line.

**Evidence.** Seen in zoomed crops of face.png and screen.png. The tag is placed at [cxC - 23.5, hy - 19.2] with dx = dy = 0, and mark ① runs from (29.2, -17.3) to (21.0, -17.3).

**Suggestion.** Move ③ outside the glass, and route ①'s leader above the frame.

**Verdict: confirmed.** Tag ③ is centred at (-23.5, +19.2) from the picture's centre, radius 3.3, over the corner at (-24.48, +18.36). face.png pixels at (-23.8, 16.8) and (-21.0, 17.6) show the tag's #0b0b0d fill where the unlit cells' #363636 should be. Those two points fall either side of the mitre (A♭'s cell above it, D♭'s below), so the tag covers only the cells' corner tips, not their names. In screen.png the leader runs along y -17.3 from the screen's edge across D's yellow cell (#fcd25a sampled at x 24.0), over the mitre at about x 22.6, to the dot in G's cell at x 21.0.

### F20 (low): spec/instrument.toml

**Where.** D-029 (line 857); D-034 cost (line 1043); D-022 note (line 792); [interaction] principle (line 410)

**Problem.** D-034 leaves several lines out of step. D-029 still says 'Each click of the voicing roller moves to the next inversion'. D-034's cost counts 'no switch under the screen' against D-023, but that switch belonged to D-030's option D. D-022's note says that switching chords in the key on and off moves 'to the wheel', but D-034 makes it a tap of Key. The owner floated 'a shift button', and D-034 does not say why its named holds are not the shift key that the interaction principle rules out.

**Evidence.** [interaction] principle: 'No shift key, no pages, no menus on the device.' Owner quote (line 1023): 'maybe, like, there's a shift button or, like, a chord voicing button'.

**Suggestion.** Note D-034's change against D-029, separate the two savings in the cost line, fix D-022's note, and add a sentence on why named holds fit the principle.

**Verdict: confirmed.** D-029 (line 857) still says 'Each click of the voicing roller'. D-034's cost (line 1043) puts 'no switch under the screen' under 'Less than D-023', but that switch was in option D's cost (line 939). D-022's note (line 792) says switching chords in the key moves 'to the wheel', while D-034's taps (line 1034) give it to the Key key. The interaction principle (line 410) and D-017 say 'No shift key'. The owner's quote floats 'a shift button', and D-034 never says why its named holds are different.

### F21 (low): spec/instrument.toml

**Where.** [open_area.morph_wheel] press_down (line 404), which face.png's legend item 8 repeats

**Problem.** press_down credits 'Morph and Energy' to an unexplained proper name, with no source. If the name is a person's, it should not sit in a design that D-026 plans to show publicly; if it is a product or app, it needs a source entry.

**Evidence.** This text predates revision 4, no S- entry explains it, and face.js renders it into the legend through OA.morph_wheel.press_down.

**Suggestion.** Say what it refers to and add a source, or drop the name.

**Verdict: confirmed.** press_down (line 404) credits Morph and Energy to a proper name with no explanation and no S- entry. It is in all three commits, so it predates revision 4. face.js line 315 renders it into face.png's legend item 8. Nothing in the repository says whether the name is a person or a product.
