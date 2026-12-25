# Key widths and mechanisms

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-18. Read standards, anthropometric data, patents, prices and reviews; quotes checked against direct copies where marked. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---

# Keys research report (A1–C)

**Labels.** [MINE] marks my own measurement or arithmetic; no source states it. [WF] marks a quote I got only through the WebFetch extractor; a direct re-fetch was refused, so it is not checked character by character. Every other quote was matched against a direct copy of the page or PDF in this session (whitespace collapsed). Nothing in the repository was touched.

## Answers to the owner's two questions

**1. Have the widths really been worked out?** Partly. The 21 mm white pitch (147 mm octave) sits between the two reduced piano standards that adults play: DS6.0 at 152.4 mm (21.8 mm pitch) and DS5.5 "7/8" at 140.7 mm (20.1 mm). It is wider than the common 136 mm mini keys (19.4 mm). [MINE]

- **Black-key width (8.5 mm).** This is exactly a piano's proportion. A piano's black-key top is 9.48–10.11 mm on a 23.6 mm pitch, a ratio of 0.40–0.43. The spec's 8.5/21 is 0.405. A piano black key scaled to 147 mm would be 8.4–9.0 mm, so 8.5 mm sits at the narrow end of that range. [MINE]
- **Room between black keys.** The spec's own derived gaps are 16.58 mm (C#–D#) and 15.56 mm (F#–G#, G#–A#). These are equal to or larger than a full piano's 15.3–16.5 mm (the spec's own comparison figure). So the shrink comes out of the white key fronts and the black keys, not out of the finger room between black keys.
- **Fingers against those gaps.** The finger part that sits between black keys is narrower than the DIP joint, so DIP-joint breadth is an upper bound. At the 15.56 mm gap: women's 95th percentile (index/middle 14.9/15.2 mm) and men's median (15.5/15.8 mm) fit, or nearly fit. Men's 95th percentile (17.1/17.2 mm) exceeds both gaps. That is equally true on a full piano. [MINE]
- **Tapering.** Piano black keys taper by about 1 mm per side from base to top, so a piano has about 2 mm more room at black-key-top height. The spec's straight-sided keys do not gain that. The spec's lower black keys (6.5 mm vs about 12.5 mm on a piano) reduce how much finger is in the gap at all. [MINE]
- **What the evidence does and doesn't settle.** No source measures fingertip-pad breadth, slipping off narrow black keys, or any "ideal" width. The research measures octave span, comfort, muscle activity (EMG) and pain. Adults adapt to smaller keyboards "within a few hours" and switch back and forth. Settling 8.5 mm against 9–10 mm needs a physical mock-up test, not more literature.

**2. Pivot or straight down?** Physics (sourced in US7186907): on a pivoted key, the force needed is inversely proportional to distance from the pivot, and travel is proportional to it.

- **The black-key penalty on a 50 mm key.** Compare pressing mid-black (37.5 mm from the front) with mid-white-front (12.5 mm). [MINE]

| Pivot distance from key front | Black-key force vs white | Black-key travel (4 mm at white front) |
|---|---|---|
| 50 mm (at the key's own tail) | 3.0× | 1.33 mm |
| 75 mm | 1.67× | — |
| 100 mm | 1.40× | 2.86 mm |
| 150 mm | 1.22× | 3.27 mm |

- **Commercial comparison.** On a Fatar TP/9 synth keybed, I measured from Fatar's 1:1 drawing about 1.4–1.5× at the front of the black keys and about 2.2× at their middle. [MINE]
- **What a pivot would cost here.** To stay at or below about 1.4×, the front-row levers must pivot at least 100 mm behind their own front, which means running under the back row. The spec's parallelogram gives 1.0× anywhere on the key. That matches Xkey reviews: keys depress "in exactly the same way no matter where you press".
- **Weighted feel has two parts.**
  - Static weight: piano downweight about 50 g, upweight about 25–28 g, balance weight 35–40 g.
  - Inertia: about 300 g of reflected hammer mass; about 600 g for a whole piano action (US8865989).
- **The cheap route to inertia.** Reflected inertia grows with the square of the lever ratio. One 10 g mass on a 5:1 lever gives about 50 gf of gravity "downweight" (sourced example in US5585582) and about 250 g of effective mass [MINE], with no spring. The catch: the mass must swing ratio × travel, about 20 mm for 4 mm of key travel [MINE].
- **Short travel changes the target.** At the same final key speed, 4 mm of travel needs 2.5× the acceleration of a piano's 10 mm dip. So roughly 0.4× the piano's effective mass (about 120–250 g) gives similar inertial resistance. [MINE, simple kinematics]
- **Cheapest commercial pivot.** Molded flex tabs (living hinges) are used in budget minis [WF]. Polypropylene hinges survive more than 1 million flexes in tests.

## A1 — Finger breadth anthropometrics

**Answer.** The best reachable primary dataset is AIST's Japanese hand data (327 men, 203 women; uses ISO 7250-1 item numbers). From it, in mm, 5th/50th/95th percentile, men | women:

| Measure | Men | Women |
|---|---|---|
| Thumb IP joint breadth | 18.4/20.1/22.0 | 16.2/17.5/19.1 |
| Index PIP breadth | 16.4/18.0/19.4 | 14.5/16.0/17.2 |
| **Index DIP breadth** | 14.1/15.5/17.1 | 12.7/13.8/14.9 |
| Middle PIP breadth | 16.7/18.1/19.7 | 14.9/16.0/17.1 |
| **Middle DIP breadth** | 14.4/15.8/17.2 | 13.1/14.0/15.2 |
| Ring PIP breadth | 15.5/17.0/18.6 | 13.8/15.0/16.1 |
| Ring DIP breadth | 13.6/14.8/16.3 | 12.2/13.1/14.1 |
| Little PIP breadth | 13.6/14.9/16.4 | 12.0/13.2/14.3 |
| Little DIP breadth | 12.1/13.4/14.9 | 10.8/11.7/12.7 |
| Index DIP depth (thickness) | 11.7/13.0/14.4 | 10.6/11.5/12.5 |
| Middle DIP depth | 12.2/13.6/15.4 | 10.9/11.9/13.0 |
| Little DIP depth | 10.2/11.5/13.1 | 9.1/10.1/11.4 |

US data:
- FAA survey: index breadth at the PIP joint (5/50/95), men 19/21/23 mm, women 16/18/21 mm.
- NIOSH-hosted hand model (100 adults, 50 men and 50 women): index DIP mean 17.0 mm (SD 1.9); 10th/50th/90th 15/17/19 mm. Index PIP 19.4 mm (SD 2.0); 10th 17, 90th 22.
- US Army ratios to the index finger: DIP middle 1.00, ring 0.93, little 0.85.

The US mixed-sex DIP values run about 1.5–3 mm above AIST's (different population and method) [MINE]. ANSUR II's public data has no finger breadths. No dataset gives fingertip-pad breadth.

Claims:
- AIST dataset scope — https://www.airc.aist.go.jp/dhrt/hand/data/list.html — "本データは、91項目の手の寸法の統計量です。すべて伝統的な方法により計測しました。"
- Index DIP item maps to ISO 7250-1 4.3.6 — https://www.airc.aist.go.jp/dhrt/hand/data/all.pdf — "B07．第２指遠位関節幅／Index finger breadth, distal (4.3.6. Of ISO 7250-1)"
- Sample size — same URL — "被験者数 N 327 203 530"
- Index DIP 5th and 95th percentile rows (M, F, M+F) — same URL — "5 14.1 12.7 13.0"; "95 17.1 14.9 16.9"
- Index DIP depth, 95th percentile — same URL — "95 14.4 12.5 14.2"; definition "示指を伸ばした状態での、示指の遠位指節間関節の厚み。"
- FAA index width (cm; columns 1st/5th/50th/95th/99th) — https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/App_B_Tech_Ops_Anthropometrics.pdf — "Index Finger Width (Breadth). The breadth of the index finger, measured at the proximal interphalangeal joint."; "Men cm 1.8 1.9 2.1 2.3 2.4"; "Women cm 1.5 1.6 1.8 2.1 2.2"
- US hand model (Ergonomics 2008, NIOSH copy; columns mean (SD), then 10/25/50/75/90th) — https://stacks.cdc.gov/view/cdc/188402/cdc_188402_DS1.pdf — "This resulted in a full dataset for 100 subjects (50 male and 50 female)"; "Distal interphalangeal width 17.0 ( 1.9) 15.0 16.0 17.0 18.0 19.0"; "Proximal interphalangeal width 19.4 ( 2.0) 17.0 18.4 19.0 21.0 22.0"; "DIP and PIP breadth and depth were measured with callipers on only digit 2"; "DIP breadth 1.00 0.93 0.85"
- ANSUR II scope — https://www.openlab.psu.edu/ansur2/ — "93 measures for over 6,000 adult US military personnel (4,082 men and 1,986 women)". [MINE] The male public CSV's hand columns are only handbreadth, handcircumference, handlength, palmlength, thumbtipreach, wristcircumference and forearmhandlength.

## A2 — Piano dimensions, reduced-size standards, research

**Answer.**
- **Piano.** Octave 164–165 mm; white key about 23.5 mm.
- **Black keys.** Measured tops 9.48–10.11 mm; 11.20–12.10 mm at the white-key surface [WF, patent]. Wikipedia's "13.7 mm" black-key figure conflicts with those measurements; prefer the patent.
- **DS sizes.** 6.5" = 165.1 mm, 6.0" = 152.4 mm, 5.538" = 140.7 mm ("7/8"). Black keys keep the conventional natural/sharp ratio, which puts DS5.5 tops at about 8.1–8.6 mm [MINE].
- **Research.** Smaller keyboards gave:
  - narrower hand-span angles (5° and 10° less);
  - less pain (DS6.0 vs DS6.5);
  - changed muscle activity (EMG);
  - strong preference for smaller sizes;
  - in a survey of 22 users, more than half rated accuracy among the skills that improved "considerably" or "dramatically".
- **Adaptation** takes a few hours, and players switch back and forth.
- **No published accuracy or speed numbers.** Stanford measured speed, accuracy and key velocity but reports no figures.
- **Who fits a full piano.** About 13% of women and 76% of men can play fast octaves comfortably on a standard keyboard.

Claims:
- Piano octave — https://en.wikipedia.org/wiki/Musical_keyboard — "Modern piano keyboards ordinarily have an octave span of 164–165 mm (6.46–6.50 in)"
- Piano white key — same — "white keys about 23.5 mm (0.93 in) at the base, disregarding space between keys"
- Wikipedia's conflicting black-key figure — same — "the width of black keys averaging 13.7 mm (0.54 in)"
- Wikipedia on 7/8 — same — "A 7/8 size (140 mm (5.5 in) octave span) keyboard"
- DS sizes — https://dsstandardfoundation.org/the-standards/ — "DS6.5™ Conventional Keyboard 6.500″ 16.51cm 48.25” DS6.0® Universal Keyboard 6.000″ 15.24cm 44.53” DS5.5® 7/8th Keyboard 5.538″ 14.06cm 41.10”"
- DS octave definition — same — "the distance from the center of one C key to the center of the next C key"
- DS black keys keep piano proportion — same — "close to the natural/sharp ratio found on conventional keyboards"
- Measured piano black keys [WF] — https://patents.google.com/patent/CA2921912A1/en
  - Prior-art table: black-key tops 9.48–10.11 mm (Steinway B 9.70; Yamaha C3 10.10); 11.20–12.10 mm at the white-key plane (Steinway B 11.65); white-key gap about 1.10 mm; white sections between black keys 13.10 mm (C, D, E) and 12.40 mm (F, G, A, B).
  - Proposal: black keys slimmed at the base (C#/D# 11.10 mm; F#/G#/A# 10.40 mm), tops kept at 9.90 mm, motivated by "the difficulty experienced by many pianists with a sturdy build, with large fingers".
- 2006 pilot on 7/8 keyboard (Med Probl Perform Art 21(1)) — https://digitalcommons.unl.edu/musicfacpub/7 — "each of the two participants was connected to an 8-channel electromyography system"; "The maximal angle of hand span while playing a difficult piece was about 5° smaller radially and 10° smaller ulnarly for the 7/8 keyboard"; "small-handed pianists preferred the smaller keyboard and were able to transition between it and the conventional keyboard"
- Comparative studies — https://paskpiano.org/comparative-studies-using-different-keyboards/ — "All pianists preferred the DS5.5® keyboard based on their overall feeling of comfort"; "significant reduction in pain when using the DS6.0® compared with the DS6.5 keyboard"; "Results based on EMG data confirmed that piano key size does affect muscular activity of selected muscles"; "expressed a preference for playing on one of the two smaller sizes"
- Adaptation and survey — https://paskpiano.org/summary-of-feedback/ — "Almost without exception, they adapt very quickly to the stretto keyboard – generally within a few hours."; "the pianist is able to swap back and forth between different sized keyboards as needed"; "conducted a survey of 22 pianists who play, or have played, stretto keyboards"; "Other skills for which more than 50% of those who responded rated the perceived degree of improvement as ‘considerable’ or ‘dramatic’ were:" (the list includes "accuracy")
- Switching sizes — https://paskpiano.org/real-world-practicalities/ — "people almost always adapt to the smaller size remarkably quickly"; "They can also switch back and forth between sizes with little or no practice."
- Hand-span survey and 6.0" vs 6.5" study — https://humanperformance.stanford.edu/news/are-your-hands-too-small-or-is-the-piano-too-big/ — "A 2015 survey of 473 adult pianists found that only about 13 percent of women have a hand span large enough to play repeated, fast octaves comfortably on the standard keyboard, whereas 76% of men do."; "The researchers measured speed, accuracy, and MIDI key velocity, a proxy for force and volume"; "The biggest gains in force and volume appeared in pianists whose comfortable reach tops out at an octave, with progressively smaller gains for ninth-span and tenth-span players."
- Error study, no figures — https://www.colorado.edu/music/2024/09/10/alternative-keyboard-offers-college-music-students-greater-reach — "featuring a six-inch octave instead of the standard six-and-a-half-inch octave"; "after 10 minutes of practice"
- Return to full size — https://www.esm.rochester.edu/news/2025/03/saving-small-hands-adaptive-keyboards-pave-the-way/ — "the reduced size doesn't affect their ability to go back to a full-size piano"; "cost upwards of $17,000"
- 2021 dissertation — https://scholarworks.iu.edu/iuswrrest/api/core/bitstreams/c9fd7db5-55e0-40e2-91b1-e04cef3b98bb/content — "The 7/8 size corresponds with the anthropometry figures, as it is 15% smaller than the standard keyboard."; "$14,800, or $9800 with the original action stack"; "the immediacy or near-immediacy of adapting to its size"
- 2002 presentation, no data — https://digitalcommons.unl.edu/musicpresentations/1 — "Support the seven-eighth-sized keyboard as a viable option to standard-sized keyboards."

## A3 — Mini and slim-key products

**Answer.** Reliable numbers exist for only two families:
- Nektar minis: 136 mm octave (19.4 mm pitch [MINE]), 7 mm white-key dip.
- Yamaha FSB slim keys: 160 mm octave (22.9 mm [MINE]), 140 mm deep key tops.

The rest:
- **CME Xkey / Xkey37:** full-width keys with narrow black keys, 3 mm or less of travel, and the whole key moves down level (no pivot). Reviewers found this fast and forgiving but less expressive.
- **Korg nanoKEY:** flat, with black keys the same width and height as the whites; reviewed as hard to play.
- **Korg microKEY 61:** a user found the black keys too short.
- **Korg Microstation:** its long mini keys made note positions hard to sense.
- **Yamaha reface:** "HQ" mini keys; the reviewer reported an hour of hand-ache.
- **No published dimensions found** for MiniLab/MicroLab, Launchkey Mini, MPK Mini, KeyStep 37 mk2, Korg mini keybeds, Roland, Teenage Engineering, or Orchid.
- **Orchid:** one octave of 12 all-black velocity keys, reviewed as cheap, light and spongy. Body 305 × 190 × 50 mm.

Claims:
- Nektar LX Mini — https://www.soundonsound.com/reviews/nektar-impact-lx-mini — "The mini‑keys, with a 136mm octave span"; "7mm white key dip"; "if you look for slight unevenness in spacing and height"
- Nektar GX Mini — https://www.soundonsound.com/reviews/nektar-impact-gxp-gx-mini — "The 25 keys, with a mere 136mm octave span, are velocity sensitive only"
- Yamaha CK61 — https://www.soundonsound.com/reviews/yamaha-ck61-ck88 — "It has a slightly narrow 160mm octave span (as does the YC61)"; "compact 14cm‑deep key tops"; "strong springy resistance in the first few millimetres of travel, before the key really falls"
- Xkey — https://www.soundonsound.com/reviews/cme-xkey — "offer 25 near full-sized keys (the black keys are narrow)"; "the entire key moves down regardless of where it is pressed along its length"; "This significantly changes the feel from a normal pivoted key, but is probably easier to adapt to than small keys with the wrong spacing, or squishy pressure pads."; "The entire travel length of the low-profile keys, however, is only 3mm or so"; "it is not easy to be expressively precise in exploiting it"
- Xkey37 — https://www.soundonsound.com/reviews/cme-xkey37 — "find the absence of anything like a pivot action, never mind a weighted action, a little disconcerting, I actually found it liberating and very forgiving of my somewhat limited technique."; "The short, less than 3mm key travel, and an action that results in the keys depressing in exactly the same way no matter where you press along their length, means you can get around the keys very quickly."
- Xkey, second review — https://www.musicradar.com/reviews/tech/cme-xkey-587392 — "The keys themselves are standard size and you get two octaves of them."; "The black keys are very slightly raised above the white ones, and all of them trigger consistently along their entire length"
- nanoKEY — https://musicradar.com/reviews/tech/korg-nanokey-186822 — "the black keys are the same width as the white and sit at the same height"; "makes it difficult to play"
- microKEY 61 user review — https://thomannmusic.com/korg_microkey_61_mkii_reviews.htm?rating=3 — "Narrow keys provide confort in terms of width"; "the key length makes it quite difficult to play when it comes to the black keys"; "the fingers come too close to the key end"
- microKEY2 (no dimensions) — https://www.korg.com/se/products/computergear/microkey2/page_1.php — "Natural Touch mini-keyboard"
- Microstation — https://www.soundonsound.com/reviews/korg-microstation — "I couldn't reliably sense the position of notes I was aiming for"; "fast and pleasantly springy"
- reface — https://www.soundonsound.com/reviews/yamaha-reface-series — "comparable action and velocity-responsiveness to their flagship Motif XF"; "After an hour or so of hand-ache and bum notes"; "Mini keys won't suit everyone."
- MicroLab mk3 (no dimensions) — https://www.soundonsound.com/reviews/arturia-microlab-mk3?amp — "It has a decent feel and resistance to it, it's relatively quiet and it plays much nicer than the Launchkey Mini"
- Launchkey Mini MkIII (no dimensions) — https://www.soundonsound.com/reviews/novation-launchkey-mini-mkiii?amp — "there's plenty of spring and resistance in a small amount of travel"
- MPK Mini MkIII (no dimensions) — https://www.soundonsound.com/reviews/akai-mpk-mini-mkiii — "The keyboard has been improved and is perfectly playable for me, especially compared with budget mini controllers."
- Polyend Keys — https://www.synthtopia.com/content/2026/08/27/polyend-keys-a-mechanical-qwerty-keyboard-for-musicians/ — "hot-swappable Kailh low-profile switches"; "three-octave piano layout"
- Orchid keyboard, maker — https://telepathicinstruments.com/products/orchid-orc-1 — "A single-octave, velocity-sensitive keyboard, used to determine the root note of chords."
- Orchid keyboard, review — https://www.musicradar.com/music-tech/digital-synths/telepathic-instruments-orchid-orc-1-review — "12 velocity-sensitive keys used for playing/root note selection."; "The keyboard feels cheap and lightweight, and the encoders feel a little flimsy."
- Orchid keyboard, second review [WF] — https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/ — "spongy touch"; "a light, inexpensive-feeling keybed"

## A4 — Black-key width needed; slipping evidence

**Answer.** I found no evidence, for or against, of fingertips slipping off narrow black keys.

The indirect evidence:
- Piano tops of 9.5–10.1 mm work for adults.
- DS5.5 scales black keys proportionally (about 8.1–8.6 mm [MINE]), and adults adapt in hours.
- Xkey pairs narrow black keys with full pitch, and its reviewer reports few wrong notes.
- Flat, equal-width black keys (nanoKEY) were reviewed as hard to play.
- The large-finger patent treats the gap between black keys as the binding constraint and slims the black keys at the base. The spec's straight-sided 8.5 mm keys already do that.

Computer-key analogues:
- 17–20 mm pitch.
- Strike surface of at least 12 mm. That rule is for keys whose whole top is the target, so it does not map directly onto black keys.
- 16 mm pitch performed measurably worse than 17 mm.
- 5 mm gaps between keys were more accurate than 1 mm gaps. The spec's black keys sit in gaps of 15.5 mm or more. [MINE]

The force profile the standard recommends rises for 40% of travel, drops over the next 20%, then rises again. The spec's click at two-thirds is close to that. [MINE]

Claims:
- Key spacing — https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf — "shall be within a range of 17 mm to 20 mm"
- Strike surface — same — "the horizontal strike surface should be at least 12 mm (0.47 in.) wide"
- Snap-point force profile — same — "increasing key force throughout the initial 40 percent of key displacement"; "Elimination of the breakaway force or the subsequent cushioning force can result in slower keying activity, higher error rates, and increased operator fatigue"
- Button force and travel ranges — same — "be between 0.25 N and 1.5 N (0.9 ounce-force and 5.4 ounce-force)"; "have a displacement between 1.0 mm and 6.0 mm"
- Key spacing study, large-fingered typists — https://stacks.cdc.gov/view/cdc/194970 — "finger breadth of > or = 2.3 cm"; "Productivity and usability ratings were significantly worse for the keyboard with spacing of 16 x 19 mm"; "The study findings support key spacing on a computer keyboard between 17 and 19 mm"
- Gap and pitch study — https://stacks.cdc.gov/view/cdc/216432 — "Accuracy was better for keyboards with a gap of 5 mm compared to a 1-mm gap (p = .04)."; "for keyboards with a pitch of 17 mm compared to a 16-mm pitch"
- Xkey37 wrong notes — https://www.soundonsound.com/reviews/cme-xkey37 — "The fact that the keys are normal width, however, means you don’t frequently end up with a fistful of wrong notes, as is often the case with compact keyboards featuring miniature keys."

## B1 — Commercial keybeds

**Answer.**
- **Fatar keybeds sold by Doepfer:**
  - Synth action 61TP/9S: 162 mm deep, 48 mm tall at the white keys.
  - Slightly weighted 61TP/8O: 200 mm deep.
  - Graded hammer 88TP/40GH: 231 mm deep, 84 mm tall.
- **TP/9, my reading of Fatar's 1:1 drawing** (scale checked against its 13.90 mm dimension) [MINE]:
  - white pitch about 23.6 mm;
  - black keys start about 48 mm behind the front and are about 88 mm long;
  - key top about 140 mm;
  - pivot (U-shaped hooks) about 156 mm behind the front;
  - coil-spring return at the rear.
- **TP/40GH drawing:** zones graded "weight" 95, 90, 85, 80 g; the meaning is not stated.
- **Kawai:** plastic-key actions pivot at the back of the key; long wooden keys pivot mid-key.
- **Arturia PolyBrute 12 review:** longer keys let the pivot sit further back, so keys stay flatter.
- **Not found:** Yamaha GHS/GHC, Korg, Roland and mini-keybed pivot distances, hammer masses and lever ratios.

Claims:
- Keybed sizes — https://doepfer.de/zubeh_e.htm — "~ 850 length x 162 depth x 48 height"; "~ 850 length x 200 depth x 60 height"; "~ 1226 length x 231 depth x 84 height"
- TP/9 drawing labels — https://doepfer.de/service/61TP9_drawing.pdf — "INSIEME TASTIERA 61 TP/9 C +"; "SCALA 1:1"; "DIMENSIONI mm"
- TP/40GH zones — https://doepfer.de/service/88TP40GH.pdf — "Zone 1=22note, weight=95g. (GH version)" … "Zone 4=22note, weight=80g. (GH version)"
- Kawai pivots — https://kawaius.com/technology/wooden-key-actions — "the pivot point is placed at the back of the key"; "The extended length of the wooden key allows for a pivot point in the middle of the key"
- Longer keys sit flatter — https://www.soundonsound.com/reviews/arturia-polybrute-12 — "which means the pivot point can be further back, which in turn means that the keys stay flatter as they move up and down"

## B2 — Short pivoting keys

**Answer.** The lever law is set out in the bottom-line table (US7186907). No measured front-versus-back force data exists for mini keys. The qualitative evidence:
- one user found microKEY 61 black keys too short to play;
- a forum post says long keys matter as much as width [WF];
- reviewers find level-moving (Xkey) keys forgiving, but 3 mm of travel limits nuance.

Claims:
- Weight vs distance — https://patents.google.com/patent/US7186907 — "the placement of 40 grams a distance of D from the pivot point 1 is equal to 20 grams at a distance of 2D or 10 grams at 4D"
- Travel vs distance — same — "This distance of keystick travel is directly proportional to the distance along the keystick from the pivot point."
- Balance weight placement — same — "The dynamic performance is therefore improved by moving the balance weight toward the pivot point"
- Key length [WF] — https://www.kvraudio.com/forum/viewtopic.php?p=8546587 — "nice, long keys is as imporant for playabiltiy as the width"; "bendy plastic tabs from the LPK/MPK Mini mk2 and earlier"
- Limit of short travel — https://www.soundonsound.com/reviews/cme-xkey — "there is a limit to the amount of worthwhile sonic nuance you can control in 3mm of pressure variation"

## B3 — Static weights and effective mass

**Answer.**
- **Piano static weights.** Downweight about 50 g; upweight 24–28 g; balance weight about 37 g is often called optimal (35–40 g range). Action ratio 5.5–6:1. Key dip 10 mm.
- **Effective mass.** Each lever's inertia is reflected to the key by the square of its speed ratio (US8865989). A 9.8 g hammer at 5.6:1 gives about 307 g [MINE]. The patent's model hammer works out to about 388 g [MINE]. Its whole-action example is 615 g.
- **Static and inertia from one part.** One gram added at 5.6:1 adds 5.6 gf of balance weight. A 10 g hammer at 5:1 gives a 50 g balance weight.
- **Why static numbers aren't enough.** Down and up weight say nothing about inertia.

Claims:
- Reflected inertia — https://patents.google.com/patent/US8865989 — "each rotating lever has its own “local inertia”, which is reflected back to the “key”, based on the square of its own “gear ratio”. Whatever is accelerating the key “feels” the sum of all the reflected inertias"
- Action ratio — same — "moves 5.6 times faster (vertically) than the “application point”"; "This is a fairly typical value for a grand piano key action."
- Static effect of added mass — same — "if a 1-gram mass were added to the 9.8-gram mass, the Balance Weight (or Balance Force) would increase by 5.6 grams-force"
- Whole-action effective mass — same — "is found by dividing the average IK by the square of 211 mm"; "This results in an EM for configuration G2 of 615 grams."
- Downweight and upweight — https://patents.google.com/patent/US5585582 — "usually being set at approximately 50 grams"; "Downweight is the minimum amount of weight that, when placed on the measuring point of the key, causes the key to go down slowly."; "Upweight is the amount of weight that, when placed on the measuring point of the depressed key, allows the key to slowly lift."
- Strike weight × ratio — same — "a note with a 10 gram strike weight and a 5 strike ratio will have a 50 gram strike balance weight"; "approximately 13 mm from the front end"
- Piano technician's guide — https://cdn.shopify.com/s/files/1/0113/8170/2756/files/ErwinActionRatioGauge.pdf — "6:1 action ratios are quite common in many old Steinways, Baldwins and Mason & Hamlins."; "A balance weight close to 37g is what many pianists find optimal."; "Concert grands can often handle up to a 40g balance weight."; "The down weight is 58g. The up weight is 28g."; "The existing hammer weight is 9.0g at note C0."; "Down and up weight measurements are important, but they do not tell us anything about inertia"
- Piano action distances — https://www.speech.kth.se/music/5_lectures/askenflt/timing.html — "typical value 45 - 47 mm" (hammer distance); "The let-off distance is typically set between 1 and 3 mm"

## B4 — Scissor switches and linear guides

**Answer.**
- **Scissor switches.** Travel is usually 1.0–2.5 mm (3.2 mm is the longest cited), with a rubber dome underneath. One maker rates up to 20 million presses. Long keys need link bars or wire stabilisers, because plastic scissors can break in torsion.
- **Fit to the spec.** The spec's 4 mm travel exceeds what off-the-shelf scissors give. On a 50 × 21 mm key, the spec's parallelogram is effectively a long-travel stabiliser. [MINE]
- **Feel research.** In a small EMG study (6 typists), longer travel (3.5 vs 2.5 mm) cut muscle activity by up to 40.4%. Higher activation force raised one muscle's activity by 25.9%.
- **Not found:** Xkey's internal mechanism type and per-key scissor cost.

Claims:
- Scissor build — https://www.cherry.de/en-gb/company/cherry-technologies/scissor-technology — "Each key is equipped with a scissor module placed over the rubber domes."
- Scissor durability — same — "up to 20 million key presses"
- Scissor travel — https://deskthority.net/wiki/Scissor_switch — "Key travel is usually in the 1.0-2.5 mm range."; "the original Logitech PerfectStroke had 3.2 mm key travel"
- Stabilisers — https://deskthority.net/wiki/Stabilizer — "The most common design is the wire stabiliser."; "Larger scissor switches can still be given extra stabilisation."
- Link bars for long keys [WF] — https://patents.google.com/patent/US8957337 — "may require metal linking bars for long keys, such as the spacebar or enter key."; "the plastic material may break or deform due to torsion."
- EMG study — https://stacks.cdc.gov/view/cdc/187670 — "activation force (0.31 N vs. 0.59 N; 0.55 N vs. 0.93 N), (2) key travel (2.5mm vs. 3.5mm)"; "The amplitude of muscle activity for the first dorsal interossei increased 25.9% with larger activation forces"; "decreased up to 40.4% with longer key travel"

## B5 — Costs and durability

**Answer.**
- **Doepfer retail, incl. 19% VAT, valid from November 2026:**

| Keybed | Price | Per key [MINE] | Per key ex VAT [MINE] |
|---|---|---|---|
| 61TP/9 unweighted | €180 | €2.95 | €2.48 |
| 61TP/8O weighted | €200 | €3.28 | — |
| TP/9 3-octave weighted with aftertouch | €120 | — | — |
| 88TP/40GH hammer action | €750 (€820 with aftertouch) | €8.52 | €7.16 |

- **Mould tooling:** 3D-printed moulds from about $100; aluminium $2–5k (a few thousand shots); simple moulds $3–6k; $5k–100k typical; multi-cavity steel $100k+. A Nektar-affiliated forum poster says their keyboard moulds cost over $100k [WF]. Parts cost $0.20–10 each depending on quantity.
- **Durability.**
  - Polypropylene homopolymer living hinges have never worn out in tests, which were stopped at about a million flexes; fillers and sunlight hurt hinge life.
  - Not found: acetal (POM) hinge data, spring-steel flexure fatigue data, any rated keystroke life for a music keybed.

Claims:
- Price list validity — https://doepfer.de/preise.htm — "valid from November 2026"; "including 19% German tax (VAT)"
- Price lines — same — "keyboard 61TP/9 5 octaves, unweighted, with dynamic bubble contacts, without after touch (without electronics, case and cables) 180,00"; "graded hammer action keybed 88TP/40GH, 88 keys, with dynamic bubble contacts, without after touch … 750,00"; with after touch "820,00"
- Tooling — https://formlabs.com/blog/injection-molding-cost/ — "$100,000+ for a complex multi-cavity steel mold"; aluminium "$2,000 to $5,000"
- Tooling and part cost — https://hlhrapid.com/blog/injection-molding-cost/ — "Simple molds are typically in the $3,000 to $6,000 range"; "$0.20 to $10.00 per piece"
- Nektar moulds [WF] — https://www.kvraudio.com/forum/viewtopic.php?p=7485152 — "The molds we use for Nektar keyboards cost >$100k to tool."
- Hinge life — https://stuff.mit.edu/afs/athena/course/2/2.75/resources/random/Living%20Hinge%20Design.pdf — "No test has ever worn out a properly designed and molded hinge of homo-polymer polypropylene."; "the testing was simply terminated after approximately a million flexes"; "can yield very poor hinge life" (fillers); "Severe oxidizing environments"
- Hinge material — https://machinedesign.com/fastening-joining/article/21832469/care-and-feeding-of-living-hinges — "flex more than a million cycles without failure"; "Living hinges can be molded from any PP resin"

## C — Orchid chord buttons and minor 11

**Answer.**
- **Buttons.** The top row sets chord type: Dim, Min, Maj, Sus. The bottom row adds extensions: 6, m7, M7, 9. You hold any number of extensions plus one type.
- **Secret chords.** Pressing chord-type buttons together reveals hidden chords. Play styles Simple, Advanced and Free widen what combinations may produce [WF].
- **No 11 or 13 button.** No reviewed source confirms 11th or 13th chords, or a minor 11 (1 b3 5 b7 9 11). Derived routes [MINE]:
  - Min + m7 + 9 = m9 (1 b3 5 b7 9), with no 11.
  - Sus + m7 + 9 = 9sus4 (1 4 5 b7 9), if Sus means sus4. That is m11 without the b3.
  - A third-party clone's manual says Min + Sus gives m(add4) on Orchid. If extensions stack on that, adding m7 + 9 would give m11's pitch classes. Unconfirmed.
- **Display.** The OLED shows the chord name. The "Geek Out" view shows the name, all the notes, and a one-octave keyboard diagram. No source mentions a staff.
- **Key Mode.** Major and minor keys only [WF]. Diatonic chords, and you can still press the type and extension buttons.

Claims:
- Basic play — https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid — "The basic method of play is to press one of the top row of chord buttons with your left hand and press a key with your right."
- Extensions — same — "The lower row of chord buttons are for various extensions: 6, m7, M7 and 9."
- Stacking — same — "You can hold as many of these as you like at the same time as well as one from the top row and make all kinds of combined chords."
- Geek Out view — same — "you can see everything about the chord, the name, all the notes and even a diagram of an octave of a keyboard showing which keys are pressed."
- Key Mode — same — "the Orchid will select chords that work in that key"; "In this mode you can still press the chord modifying keys, or even the chord keys themselves"
- Maker, button rows — https://telepathicinstruments.com/products/orchid-orc-1 — "The upper row of Chord Type buttons determine the type of chord"; "the lower Chord Modifier buttons add colour and complexity to your chord"; "just be careful of too much jazz"
- Maker, secret chords — same — "We augmented the options with new chords."; "Combine chord type buttons to discover them all."
- Maker, Key Mode — same — "With Key Mode activated, any note you play on the keyboard will automatically generate a chord that fits within that key."; "Long press Key dial and then press a keyboard key for quick Key selection."
- Maker how-to — https://telepathicinstruments.com/pages/how-to-orchid — "8 chord modifiers (4 Chord Types and 4 Extensions)"; "Harmonic Quantisation Engine ensures every chord is in key"
- Review, buttons — https://www.musicradar.com/music-tech/digital-synths/telepathic-instruments-orchid-orc-1-review — "8 dedicated buttons for chord types (Maj, Min, Sus, Dim) and extensions (7th, 9th, etc.)"
- Review [WF], rows — https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/ — "The top row sets chord quality across diminished, minor, major, and suspended."; "The bottom row layers extensions, offering sixth, minor seventh, major seventh, and ninth."
- Review [WF], play styles — same — "Three complexity tiers named Simple, Advanced, and Free progressively widen what those combinations are allowed to produce."
- Review [WF], limits — same — "major and minor only"; "longer chord names get squeezed and stretched"; "cannot enter or record a user-played chord voicing"
- Display — https://www.attackmagazine.com/reviews/gear-software/orchid-who-knew-chords-could-be-this-much-fun/ — "admittedly gorgeous OLED display"; "More scales would be appreciated"
- Third-party, unconfirmed for Orchid — https://seajaysec.github.io/crocus/manual.html — "held two-pad combinations that yield aug, half-dim"; "Min+Sus = Cm-add4"; "natural 11"

## Could not find, or blocked

- **Anthropometry.**
  - NASA-STD-3000: msis.jsc.nasa.gov does not resolve from this session and would need to be allowed in the session's network settings.
  - The 1991 US Army hand report on DTIC: "The request is blocked." The mirror copy returned 404.
  - MIL-STD-1472H on everyspec: 403.
  - ISO 7250-1 text: paywalled, not attempted.
  - Fingertip-pad breadth or contact width during a press: no dataset found.
  - J Phys Ther Sci 2017 DIP widths: PMC shows a verification wall; snippet only.
- **Small-hand research.**
  - The 2003 small-handed pianists article: not found. A 2017 book exists; not read.
  - 2009 MTNA e-Journal results: listing only.
  - Quantitative accuracy or speed numbers for smaller keyboards: none published.
- **Mini-key data.** Key and black-key widths for most minis and Orchid. Gearspace measurements (403) exist only as search snippets.
- **Slipping.** No evidence of fingertips slipping off narrow black keys.
- **Keybed geometry.** Pivot distances, hammer masses and lever ratios for Yamaha GHS/GHC, Korg, Roland, Kawai plastic actions and any mini keybed. Fatar's own datasheets. The meaning of the TP/40GH "weight".
- **Short-key force.** Measured front-versus-back force on short pivoted keys.
- **Scissors.** Per-key scissor cost. Xkey's mechanism type.
- **Durability and cost.** POM hinge cycles from a resin maker (only forum anecdotes in a search summary). Spring-steel flexure fatigue. Rated keystroke life of any music keybed. OEM keybed cost.
- **Orchid.**
  - Manual: Scribd didn't load; the maker's help pages at support.telepathicinstruments.com gave 403, and two manual URLs gave 404; a retailer-hosted manual PDF gave 403.
  - Not confirmed: 11/13/m11, extensions stacking on secret chords, the secret-chord list, key dimensions.
- **Other refused hosts:** gearspace, forums.musicplayer.com, norduserforum, sweetwater.com/insync, news.stanford.edu (all 403); Arturia KeyStep page (404); Google Patents returned a bot page for US7633002, so I stopped using it. futuremusic (406) and the kvraudio forum (403) now refuse direct fetches; their quotes above are [WF].

## Notes for you

- **Files.** All claims with quotes: [2026-12-18-key-widths-and-mechanisms-notes.md](2026-12-18-key-widths-and-mechanisms-notes.md). Saved sources (untrusted): (a file in the research session, not kept). Quote checker: (a file in the research session, not kept).
- **Process.** One verification pass sent a generic browser user-agent string, and some sites refused it. I removed it and re-checked those pages once with curl's default user agent: the CDC, Stanford and DS Standard pages then loaded. kvraudio still refused and I left it. No refusal was worked around.
- **From memory.** Only the location of the canonical spec (also in the task) and the process rules. No findings came from memory.
- **Worth saving to memory (learned this session):**
  - AIST hand dataset (sex-specific finger breadths and depths): https://www.airc.aist.go.jp/dhrt/hand/data/all.pdf
  - Doepfer price list and Fatar 1:1 keybed drawings: doepfer.de/preise.htm, /service/61TP9_drawing.pdf
  - HFES 100 draft and NIOSH key-spacing studies (stacks.cdc.gov 194970, 216432, 187670)
  - US8865989 for the effective-mass rule
  - The blocked hosts listed above