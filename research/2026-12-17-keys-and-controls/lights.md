# Lighting the keys

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of six run together. Read pages, manuals, datasheets and patents. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---

REPORT: Lighting the keys (strand research; no design recommendations)

Budget: about 38 tool calls. Several makers' manual pages refused the fetch or returned 404; they are listed under "Not found". The handoff file's lines 4115-4135 (LUMI, nanoKEY, QuNexus, LinnStrument, Polyend, Exquis, Lumatone) are not repeated here.

## 1. How lit keys are built

- **Keyboard-lighting patents (generic computer keypads, not instruments)** [search]. They describe four approaches:
  - a planar translucent light-guide plate with cavities or microstructures that pull light out under each key, fed by one or a few LEDs (US8690368, WO2008027716);
  - a light guide between the LED and a transparent window in the cap (US11798760, Logitech);
  - a light-channelling membrane bored for the key shafts (US6217183);
  - an LED directly behind a translucent part of the cap (US8890720).
  No instrument-specific patent was found.
- **SK6812MINI-E, maker datasheet** (OPSCO Rev 04, Akizuki copy) [page] https://akizukidenshi.com/goodsaffix/sk6812mini-e.pdf
  - Package 3.2 x 2.8 x 1.78 mm; "5/12MA current version"; 256-level grey scale.
  - PWM "1.2 KHZ"; static current "1 mA"; supply 3.7-5.5 V; data rate 800 kbps.
  - At 12 mA per channel:

| Channel | Wavelength | Intensity | Luminous flux |
|---|---|---|---|
| Red | 620-625 nm | 400-700 mcd | 1.0-2.0 lm |
| Green | 520-530 nm | 1000-1500 mcd | 3.0-4.0 lm |
| Blue | 460-470 nm | 200-400 mcd | 0.5-1.0 lm |

  - A JLCPCB listing gives lower figures (R 160-320, G 815-1275, B 120-240 mcd) [search]. The sources disagree.
- **Mechanical keyboards (vendor blogs only)** [search]:
  - North-facing LEDs make top legends brighter.
  - South-facing LEDs give dim top shine-through behind opaque switch housings.
  - North-facing housings can collide with thick Cherry-profile caps.
  - No measured data was found.
- **LUMI** (already in the handoff): frosted acrylic, "BrightKey … inspired by Fresnel lenses".
- **Black-key "dead-front" techniques** (smoke-tinted polycarbonate, thin black over a white core, laser-etched paint): no maker source found.

## 2. Readability numbers

- **Sunlight-readable displays (vendor guidance)** [page] https://riverdi.com/blog/what-makes-a-monitor-sunlight-readable
  - Indoor monitors: 200-350 nits. Bright indoor areas: 500-1,000. Partial sun: 800-1,000. Full sun: "1,000–4,000+ nits" with low-reflection optics.
  - Plain glass reflects about 4-5%; AR coating brings it to about 1-2.5%.
  - Worked example: at 10,000 cd/m² ambient, a 4.5% reflection adds about 450 cd/m² to both black and white, so a 400-nit panel falls to about 2:1 contrast. With 1% reflection it is about 5:1.
  - Other vendors (Maple Systems): 400-700 nits in shade, 1,000+ in direct sun [search]. Juniper Systems: "no industry standard" for measuring display luminance [search].
- **Rough lit-key luminance** [mine]:
  - Inputs: datasheet flux R+G+B ≈ 4.5-7 lm at full white; assumed 50% cap transmission; a front-key top of 21 x 52 mm ≈ 1.1e-3 m²; Lambertian spread (L = Φ/πA).
  - Result: ≈ 650-1,000 cd/m² at full white; ≈ 65-100 cd/m² for a 10% "dim guide" level.
  - Ambient comparison, using my own unverified figures (direct sun ≈ 100,000 lux [memory]; matte white reflectance ≈ 0.8): a milky white cap in sun reflects about 25,000 cd/m², so a 1,000-nit lit key gives a contrast near 1.04:1 and is effectively invisible. In shade at ≈ 10,000 lux the cap reflects ≈ 2,500 cd/m². Indoors at 500 lux it reflects ≈ 130 cd/m², so lights read well.
  - Conclusion of this arithmetic: a high-reflectance (white) lit surface is the main limit on daylight readability; a low-reflectance (dark) lit surface keeps contrast far better.
- **Current draw for about 200 SK6812MINI-E LEDs** [mine; datasheet inputs]:
  - Full white: 200 x (3 x 12 + 1) mA ≈ 7.4 A at 5 V, about 37 W.
  - All off: 200 mA (about 1 W) from static current alone.
  - A dim guide at about 10% duty with a few keys at full: roughly 0.5-1 A.
- **Flicker**:
  - IEEE 1789 (as reported by the US DOE): no concern above 1,250 Hz; a stricter tier runs to 3,000 Hz [search] https://www.energy.gov/eere/ssl/articles/flicker-understanding-new-ieee-recommended-practice
  - The SK6812's 1.2 kHz PWM sits just under 1,250 Hz [mine].
  - Rolling-shutter banding has no standard minimum frequency; cameras can show flicker people do not see [search].
- **Outdoor or stage measurements for lit keys or pads**: none found, from makers or reviewers.

## 3. What existing instruments show

| Product (source read) | Root | In-scale | Out-of-scale | Played | Other |
|---|---|---|---|---|---|
| Push 3 manual §7.1, 7.3, 7.4.1 [page] ableton.com/en/push/manual | track colour | white | unlit (Chromatic); hidden (In Key) | green | selected pad = lighter shade of track colour |
| Move manual §9.1, 9.5 [page] ableton.com/en/move/manual | track colour | light grey | unlit | not stated | steps: white = filled, dim track colour = empty, green = playhead |
| Launchpad Pro scale-mode guide (Novation PDF) [page] | purple | pink | (not playable) | green, also lights duplicate pitches | red = out of MIDI range; setup page: root dark blue, scale light blue, unused dim blue |
| Launchpad X [search] | purple | blue | dim white | — | — |
| LinnStrument Panel Settings [page] rogerlinndesign.com | "Accent" (cyan by default) | "Main" (green left split, blue right split) | off | red by default | 10-colour palette; played-light animations "Cell/Same/Crosses/…/Sparkles"; custom pattern "C major scale with a different color for each scale note" is optional, not the default |
| NI Kontrol S MK3 [search; manual page 404] | brightest (MusicRadar) [search] | lit | unlit | — | colours are set per preset by the instrument developer, e.g. "Blue is layer A and red is layer B"; one global colour from 16 |
| ROLI LUMI [search; support page needs login] | factory colour ("Pro" mode) | white | — | on play, "all other keys dim down by 50%" | other modes: piano (white lit, black off), spectral rainbow per octave, user colours |
| Chordcat manual (pdftotext of the maker's PDF) [page] | — | chords in key: "Brightly lit" | chords out of key: "Dimly lit" | — | assignable keys "flash"; steps bright green = note, dim green = rest, white = playhead |
| Polyend Synth | — | — | — | — | zones blue/yellow/purple, root at a different brightness (from the handoff) |

The common pattern [mine, from the table]:
- Root is the one distinct colour (often the track colour).
- In-scale notes are neutral white or grey.
- Out-of-scale notes are unlit.
- Played notes are green or red.
- None of these products uses a hue per pitch class by default.

## 4. Evidence on colour coding

- **Rogers (1991)** via Wikipedia [page] https://en.wikipedia.org/wiki/Colored_music_notation. Elementary students who learned with colour-coded notation "scored significantly lower when sight-reading plain notation"; the colour group appeared to rely on the colours.
- **Rogers (1996)**, colour rhythmic notation with first and second graders: the colour group "scored somewhat higher".
- **Chute (1978)**, coloured instructional film: significantly higher scores.
- The evidence is old, small, and child-only. No adult or controlled study on lit keys was found [search].
- **Scriabin's clavier à lumières** used a circle-of-fifths spectral order (C red, G orange, D yellow, A green, E sky blue, B blue, F♯ bright blue, C♯ violet). Theosophy instead ran the spectrum chromatically [search].
- **Criticism of rainbow colour maps**: Borland and Taylor (2007) argue hue has no perceptual order ("cannot do this with the colored chips"), large parts of the rainbow are near-isoluminant, and the map misleads [search]. Counterpoint: "Rainbow Colormaps Are Not All Bad" (NOAA-hosted paper), which holds rainbows can work when luminance is controlled and ordering is not the task [search].
- **Colour-blind palettes**:
  - Okabe-Ito is an 8-colour set built to stay distinguishable for common colour-vision deficiencies; one source says "beyond 8, it is close to impossible" to find more readily distinguished colours [search].
  - About 8% of men and 0.5% of women have a colour-vision deficiency (one blog figure) [search].
- **Brightness levels**: no figure found for how many levels people tell apart at a glance. An FAA human-factors standard has a section titled "Don't use brightness coding as a redundant coding dimension" and a "maximum permissible color-coding set size" section; only the titles were seen [search].

## 5. Layering, held notes, occlusion

- **Layering methods found in sources**:
  - LUMI dims all other keys 50% on a played note [search].
  - LinnStrument chooses whether same-pitch pads light ("CELL/SAME") and offers animated played lights [page].
  - Launchpad lights all duplicate pitches green [page].
  - Push and Move keep the guide static and change hue for playing or selection [page].
  - nanoKEY animates arpeggio patterns (from the handoff).
  - Chordcat uses bright/dim/flash as three states [page].
- **Held notes, looping notes, light decay**: no maker documentation found.
- **Hand covering the key top** (lit front faces, edges, light between keys): no source found. NI puts its Light Guide above the keys rather than in them (from the handoff); no source states the reason.

## Not found

- Fetch refused (403): Launchpad X user guide, ROLI tips page.
- Login wall: ROLI support article.
- 404: NI MK3 Light Guide and scale manual pages.
- Fetched but unreadable: Chordcat manual via WebFetch, so it was read through pdftotext instead.
- Construction details not found for: Casio LK, Yamaha EZ, PopuPiano, The ONE, Lumatone, Exquis, ROLI Piano M, Push pads.
- Not searched for lack of budget: Korg Scale Guide, Polyend Synth and Yamaha/Casio lesson modes from their manuals; falling-note teaching keyboards.
- Dead-front black-key techniques from a maker source.
- Measured outdoor or stage brightness for any lit key or pad.
- A citable figure for distinguishable brightness levels.
- Any study on light visibility under a covering hand.

## Strongest evidence against the working assumption

1. **Milky white caps.** In daylight a matte white cap reflects ambient light at orders of magnitude above what one SK6812 can add, roughly 25,000 versus 1,000 cd/m² in sun [mine]. Vendor display guidance needs 1,000-4,000+ nits plus low reflectance for sunlight. White lit keys wash out first; dark low-reflectance lit areas hold contrast.
2. **Hue on the circle of fifths.** 12 hues exceed the ~8 colours that stay distinguishable under colour-vision deficiency (Okabe-Ito). Hue has no perceptual order (Borland and Taylor). Rogers (1991) found reliance on colour hurt plain reading. The only precedent is Scriabin's art piece. Every maker manual read codes by role instead (root = one colour, scale = neutral, out = unlit, played = green or red); per-pitch hue appears only as an optional custom pattern (LinnStrument).
3. **"Dim in-key, brighter tonic."** This puts two meanings on brightness levels alone. The FAA standard advises against redundant brightness coding [search, title only]. Makers that do use bright/dim (Chordcat, Launchpad setup page, LUMI dimming) use only two or three levels, and pair them with hue changes.
4. **One LED per key at 1.2 kHz PWM, with about 200 of them.** The PWM frequency sits below IEEE 1789's 1,250 Hz no-concern line, and camera banding is possible. The LEDs draw 200 mA even when dark and 7.4 A at full white [mine]. A single point LED under a 72 mm key needs a diffuser or light guide for evenness; LUMI used a Fresnel-type BrightKey and the patents use guide plates.
5. **Light only on the key top.** The playing hand covers the lit area. No source shows how other products solve this; NI moved its guide lights off the keys.