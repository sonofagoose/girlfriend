# Ring-lit encoders, loop indicators, displays, wheels and strips

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of six run together. Read pages, manuals, datasheets and patents. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---

## Research report: ring-lit encoders, loop indicators, displays, wheels and strips

Tags: [page] = read on the fetched page; [search] = seen only in a search summary; [mine] = my own arithmetic or inference; [memory] = my unverified recall. About 40 tool calls were used.

### 1. Endless encoders with light rings

| Device | What was found | Tag |
|---|---|---|
| monome arc (2025) | "sixty-four segment light ring", "sixteen-step brightness per LED", "1024 ticks per revolution", "a single pushbutton". Feel is set by a set screw on a D-shaft, tightened "so the friction barely allows it to move", then backed off; the knob sits on plastic or metal washers. Knob diameter is not stated. https://monome.org/docs/arc/ and /docs/arc/tuning | [page] |
| arc size | 4 rings across a 259 mm wide body, about 69 mm deep (ModularGrid) | [search] |
| arc pitch | About 60–65 mm between knob centres, from 259 mm ÷ 4 | [mine] |
| Midi Fighter Twister | 16 endless encoders "each with a push state, plus a full ring of LEDs" and 2 full-colour LEDs (https://djtechtools.com/midi-fighter-twister/). A forum reply says they are "not stepped… a jog wheel type of endless encoder which goes fluently" (forum.djtechtools.com/t/…/71464). | [page] |
| Twister specs | 11-position ring; body 154×154×57 mm, about 550 g | [search] |
| Twister pitch | 38 mm or less, from 154 mm ÷ 4 | [mine] |
| Twister problems | Forum threads describe uneven CC steps (the 256-step encoder value is reduced to 128 MIDI values), feedback that stops until the unit is reconnected, and press-to-reset landing off-centre. No reports of encoder hardware failing were found. | [search] |
| Intech EN16 | 16 encoders in a 106×106 mm module, one RGB indicator LED per encoder rather than a ring. The detent version has 20 detents per revolution. | [search] |
| EN16 pitch | About 26.5 mm, from 106 mm ÷ 4. This matches the low end of the working assumption's pitch. | [mine] |
| Faderfox EC4 | "16 gridless push encoders", "resolution = 72 pulses per revolution", "4 x 20 character OLED-display", 180×105×70 mm, 350 g. http://www.faderfox.de/ec4.html | [page] |
| Roto-Control | 8 touch-sensitive motorised knobs with haptic detents and end stops set in software ("snap to three positions", "turn endlessly"), "no wobble", "practically silent" motors, "cannot be powered from USB alone". There is a colour display under each knob, but it shows labels only: "often impossible to tell what the value is by looking at the knob position". https://www.soundonsound.com/reviews/melbourne-instruments-roto-control | [page] |
| Roto-Control specs | 341×112×44 mm; contactless optical sensors rated for more than 50 million cycles; 9 IPS LCDs | [search] |
| Roto-Control pitch | 42.6 mm or less, from 341 mm ÷ 8 | [mine] |
| BCR2000 / X-Touch Mini | LED rings of about 13–15 segments; knobs about 15–20 mm | [memory] |
| Electra One, Akai Force / APC | Not researched | — |

**Encoder parts**
- **Bourns PEC11R** (12 mm body), datasheet read [page]:
  - Rotational life "30,000 cycles min."; switch life "20,000 cycles min."
  - Detent torque 30–90 gf·cm; running torque 10–70 gf·cm
  - Detent options: none (12, 18 or 24 pulses), 18, 24 or 12 detents
  - Switch travel 0.5 ± 0.3 mm
  - Shaft lengths 15, 20, 25 or 30 mm; the push-switch version comes only in 15 or 20 mm
  - https://www.bourns.com/docs/Product-Datasheets/PEC11R.pdf
- **Alps EC12E**: life 15,000 cycles without detent and 30,000 with detent [search]. Alps EC10E body height 4.5 mm [search].
- **MT6701 magnetic angle sensor**: 14-bit angle over I²C or SSI; ABZ output programmable from 1 to 1024 pulses per revolution; "Contactless Knob" is listed as an application [search].
- **SmartKnob (open-source project)**:
  - BLDC gimbal motor with a 32 mm rotor; MT6701 "highly recommended"
  - "240x240 round LCD (GC9A01), protected by 39.5mm watch glass on rotor"
  - Press sensed by "PCB flexure and SMD resistors used as strain gauges"
  - Cheap motors show "moderate to severe cogging"
  - https://github.com/scottbez1/smartknob [page]
- The contactless parts carry no wear rating of the kind mechanical encoders do. Roto-Control's optical sensor is rated above 50 million cycles, against 30,000 for the mechanical parts [mine, from the figures above].

### 2. Human factors

The FAA Human Factors Design Standard, Exhibit 6.1.5.4.1, reproduces MIL-STD-1472F (https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch6_Controls_and_visual_indicators.pdf) [page]:

- **Fingertip grasp:** height 13–25 mm, diameter 10–100 mm.
- **Thumb-and-finger encircled:** diameter 25–75 mm.
- **Torque:** at most 32 mN·m for knobs up to 25 mm diameter.
- **Separation between adjacent edges, one hand operating knobs individually:** 25 mm minimum, 50 mm optimum.
- **Two hands operating at the same time:** 50 mm minimum, 125 mm optimum.
- "If panel space is limited, knobs may approximate the minimum values, with their resistance as low as possible, but not so low that they might be turned by vibration or by a mere touch."
- Where moving one knob by accident while turning another is undesirable but not critical, the "optimum" separation should be used. Where it is critical, "a secondary knob control movement shall be required", for example pressing the knob down to engage it.
- When the position of a knob matters, it should have a pointer, shape coding or another indicator (6.1.5.4.4 and 6.1.5.4.6).
- Size coding needs diameters at least 13 mm apart, or thicknesses at least 10 mm apart.
- "Rapid operation": protection against accidental operation "shall not preclude operation within the time required."

Not found: error rate measured against knob spacing, reach and visibility on sloped panels, snag guards, and breakage reports.

### 3. Loop and position indicators

**Boss RC-505mkII owner's manual** (https://www.adorama.com/col/productManuals/BSRC505MK2.pdf) [page]:
- **Track button colours:** "Lit red Recording / Lit green Playing / Lit yellow Overdubbing / Unlit Stopping".
- **One press, empty track:** Recording → Playback → Overdubbing.
- **One press, track with a phrase:** Playback → Overdubbing.
- **Stop:** the stop button stops the track; "long-press… (two seconds or longer), the track is cleared."
- **Loop indicators:** "Indicates the track's status, loop position and playback level." The SYSTEM menu has an INDICATOR setting for what the ring shows.
- **Undo/redo:** the button shows "Lit green Undo available / Lit red Redo available"; you press a track's button to choose the target; MARK SET marks an overdub.
- **Per-track settings:** MEASURE (number of measures) and LOOP SYNC (tracks either line up at the start or loop each at its own length).
- A Roland addendum says the ring "normally… indicates LOOP POSITION. When stopped, it changes to indicate whether data exists" [search].
- The number of ring segments was not found.

**Sound On Sound review of the RC-505mkII** [page]:
- "Hit the pad again and, depending on your preferences, the track will switch to overdub or playback."
- 128×64 monochrome LCD; "the bottom row isn't always readable" unless viewed nearly from above.
- Black encoders disappear into the black panel; encoders have sharp edges; faders roughly twice as long as the original model's.

**Boss RC-500 colour scheme** [search]: blue = no phrase, red = recording, green = playing, yellow = overdubbing, white = phrase exists, blinking = selected track.

**Singular Sound Aeros manual, firmware 3.4.2** [page]:
- Playhead "flashes on each beat and flashes brighter on each measure".
- Thin white beat lines and thick white measure lines appear only in quantised mode; the end of the loop is a thick red line.
- Each track has its own "track clock".
- In quantised mode, new tracks are forced to whole-number multiples or unit fractions of the base track ("12 measures… 1, 2, 3, 4, 6, 12, 24, 36").
- Mute can act immediately, at the end of the measure or at the end of the loop.

**Ableton Push manual** [page]: "a small progress bar will appear under the track name in the display to show the playback position of each playing clip."

**Chase Bliss Blooper** [search]: shows slot numbers by counting LED blinks; 16 loop slots.

Not reached: RC-202, monome mlr on arc (the arc study only shows how to draw a playhead segment with `a:segment()` [search]), Pigtronix, Sheeran Looper X, Headrush, EHX 95000, OP-1 tape, any device with 16 LEDs for bars, and written interviews with solo loop performers.

### 4. Displays

- **Round AMOLED 1.43", 466×466:**
  - JX943 datasheet: 450 nits full white; module 43.20×43.20×2.55 mm; active area Ø36.35 mm [search]
  - Waveshare boards: 350 or 600 cd/m², by version [search]
  - Gesight: 700 cd/m² [search]
- **Sharp Memory LCD LS027B7DH01 (2.7", 400×240):**
  - Panel draws 50 µW for a static image and under 175 µW when changing [search]
  - Sharp calls this model transflective; Azumo sells it with a front light that draws 6–225 mW and calls it usable "from dark spaces to bright, direct sunlight" [search]
- **Stretched bar LCDs** found are 10.3–48" (1920×720, 1920×158 and so on); none is near 250 mm long and under 36 mm tall [search].
- **Small strip OLED:** 256×64, 3.12", about 88×28 mm outline [memory].
- **Outdoor readability:** generally said to need about 1000 nits or more for an emissive display in direct sun [memory, not verified].
- **Roto-Control:** IPS LCDs that show labels but no values (criticised) [page].
- **Faderfox EC4:** 4×20 OLED [page].
- Not reached: e-paper strips, LED dot-matrix, OP-1 field, norns, Playdate, M8, Push 3 panel specs, and user comments on them.

### 5. Touch strips, pads and wheels

- **Push 2 touch strip:** has white LEDs. A forum report says the centre sits "slightly above the two amber lights", which makes zero bend hard to hit [search]. In mod-wheel mode the value stays where the finger left it; in pitch-bend mode it returns to centre [search].
- **Kaoss Pad KP3:** an 8×8 grid of 64 LEDs under the pad (press-copy repost); KP3+ body 210×226×49 mm [search]. Sensor type and pad size were not found.
- **Accidental touches:**
  - Capacitive sensors can fire on "close proximity" rather than a deliberate touch (DigiKey) [search]
  - A Maschine Jam user says you "wouldn't be able to rest your palm or fingers on the controller without triggering something" if the pads were velocity-sensitive [search]
- **Pressing down on a knob:** SmartKnob senses it with strain gauges on a flexing PCB [page].
- Not reached: large lit jog wheels, force-sensing XY pads, and what performers say about morphing effects with one hand.

### Not found
- Knob diameters and heights for arc, Twister, Roto-Control and EN16
- Midi Fighter Twister encoder part number
- Ring segment counts for the RC-505mkII and Twister (Twister only at [search] level)
- Electra One, Akai Force and APC knob specs
- PEC11R switch actuation force (the value did not extract from the PDF)
- Alps EC12E height
- Studies of error rate against knob spacing
- Transport and snagging protection, and breakage reports
- The rest of the looper list above; performers' interviews
- The OP-1 tape display
- Bar displays about 250 mm long
- E-paper strips
- KP3 sensor type
- Lit jog wheels
- No site refused a fetch.

### Strongest evidence against the working assumption
1. **Spacing.** MIL-STD-1472F asks for at least 25 mm between the edges of knobs turned one at a time with one hand, and 50 mm as the optimum [page]. With 17 mm knobs at 26–31 mm pitch, the gap is 9–14 mm. Meeting the 25 mm minimum needs about 42 mm pitch, so 8 knobs would take about 336 mm, more than the 250 mm hood [mine]. The working assumption's spacing matches dense controllers (EN16 about 26.5 mm [mine from search]), not the standard. The standard's remedy where accidental turning is critical is a secondary action such as push-to-engage [page].
2. **Height.** The standard's minimum knob height for a fingertip grip is 13 mm [page], so "squat" knobs fall below it.
3. **A ring shows only one thing.** The RC-505mkII uses one ring for status, loop position and playback level, and needs a system setting to choose what it shows [page]. Roto-Control was criticised because the knob position does not tell you the value [page]. A 16-LED ring that shows bar position cannot also show the knob's value without switching modes [mine]. For comparison, the arc ring has 64 segments with 16 brightness levels each [page].
4. **The round display may not fit.** A 1.43" round AMOLED module is 43.2 mm across [search], wider than the 36 mm tall hood, and it would take up a knob position, which pushes the pitch even tighter [mine].
5. **Daylight.** Round AMOLEDs are rated 350–700 nits [search], below the roughly 1000 nits usually cited for direct sun [memory]. A reflective memory LCD reads well in sun but needs a front light (6–225 mW) for a dark stage [search].
6. **Wear.** Mechanical encoders are rated for 30,000 rotation cycles and 20,000 switch cycles (PEC11R [page]). Contactless sensing is rated above 50 million cycles (Roto-Control [search]).

No memory items were used and none are proposed.