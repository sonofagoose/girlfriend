# Key widths and mechanisms: working notes

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-18. Every claim the report above rests on, with its URL and exact quote. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---

# Research notes (keys) — claims with URL + exact quote

## A1 finger anthropometry
- FAA HFDS App B (Tech Ops survey, n=1,244, clothed): Index finger width at PIP joint. Men cm 1st 1.8, 5th 1.9, 50th 2.1, 95th 2.3, 99th 2.4; Women 1.5,1.6,1.8,2.1,2.2.
  URL https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/App_B_Tech_Ops_Anthropometrics.pdf
  Quote: "Index Finger Width (Breadth). The breadth of the index finger, measured at the proximal interphalangeal joint."
  Also hand breadth men 8.0/8.8/9.6 cm, women 7.1/7.7/8.4 (5/50/95).
- Rogers et al 2008 Ergonomics 51:4 511-526 (NIOSH-hosted copy) n=100 mixed sex SF Bay: DIP width (index) mean 17.0 (1.9) mm; 10% 15.0, 25% 16.0, 50% 17.0, 75% 18.0, 90% 19.0. PIP width 19.4 (2.0); 10% 17.0, 90% 22.0.
  Ratios from US Army database (Greiner 1992): DIP breadth digit3/digit2 1.00, digit4/2 0.93, digit5/2 0.85; PIP 1.01, 0.94, 0.82.
  URL https://stacks.cdc.gov/view/cdc/188402/cdc_188402_DS1.pdf
  Quotes: "Distal interphalangeal width     17.0 ( 1.9)     15.0      16.0     17.0      18.0      19.0"
          "DIP breadth                        1.00                            0.93                            0.85"
          "Table 1. The ratio of joint depth and breadth of the Nth digit in relation to that of the second digit from the US Army database (Greiner 1992)."
- DTIC (Greiner report ADA244533) blocked: "The request is blocked." UVic copy 404. everyspec 403 (MIL-STD-1472H). msis.jsc.nasa.gov does not resolve. PubMed/PMC: browser verification page.
- NASA RP-1024 vol 2 has no digit breadths (only finger diameter at metacarpale III, forefinger length, hand breadth).

## C Orchid
- Scribd manual: page won't load ("A required part of this site couldn't load"). support.telepathicinstruments.com: 403 on /hc/ articles, 404 on help redirect. -> manual not read.
- SOS review https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid :
  "The basic method of play is to press one of the top row of chord buttons with your left hand and press a key with your right."
  "The lower row of chord buttons are for various extensions: 6, m7, M7 and 9."
  "You can hold as many of these as you like at the same time"
  Geek Out view: "you can see everything about the chord, the name, all the notes"; "a diagram of an octave of a keyboard showing which keys are pressed."
  Key mode: "An even easier mode is found by pressing in the Key knob, and rotating it to select a key." "the Orchid will select chords that work in that key." "you can still press the chord modifying keys, or even the chord keys themselves"
  "All keys are velocity sensitive"
- Maker product page https://telepathicinstruments.com/products/orchid-orc-1 :
  "The upper row of Chord Type buttons determine the type of chord" ... "the lower Chord Modifier buttons add colour and complexity to your chord." "Multiple modifiers can be used in combination... just be careful of too much jazz."
  Secret chords: "We augmented the options with new chords." "Combine chord type buttons to discover them all."
  "A single-octave, velocity-sensitive keyboard, used to determine the root note of chords." 305 x 190 x 50 mm, 1.8kg
  Key Mode: "With Key Mode activated, any note you play on the keyboard will automatically generate a chord that fits within that key."
- how-to page https://telepathicinstruments.com/pages/how-to-orchid : "8 chord modifiers (4 Chord Types and 4 Extensions)"; "proprietary Harmonic Quantisation Engine ensures every chord is in key"
- MusicRadar review https://www.musicradar.com/music-tech/digital-synths/telepathic-instruments-orchid-orc-1-review : "8 dedicated buttons for chord types (Maj, Min, Sus, Dim) and extensions (7th, 9th, etc.)" ; "12 velocity-sensitive keys used for playing/root note selection." ; keyboard "cheap and lightweight" (check exact)
- Attack Magazine https://www.attackmagazine.com/reviews/gear-software/orchid-who-knew-chords-could-be-this-much-fun/ : "does helpfully display the chord name on its (admittedly gorgeous OLED display)"; "a single octave of (stylishly all black) keys on the right"; "More scales would be appreciated."
- crocus (third-party norns clone) manual https://seajaysec.github.io/crocus/manual.html : says Orchid secret chords are "held two-pad combinations that yield aug, half-dim, ♭6, etc."; "Maj+Dim+6 = C♭6 and Min+Sus = Cm-add4" ; claims Orchid spicy bank "includes natural 11" (UNCONFIRMED; third party)
- search snippet (help site, not fetched): firmware v3.32 "improved note selection and chord naming when adding m7 and M7 extensions while in Key Mode" (unverified, page not readable)

## B1 Fatar via Doepfer
- https://doepfer.de/zubeh_e.htm : "hammer action keyboard 88TP/40GH, 88 keys, graded hammer action (GH), with monophonic after touch sensor measures in mm:  ~ 1226 length  x 231 depth x 84 height"
  "organ keyboard 61TP/8O, 61keys / 5 octaves, without after touch, sligthly weighted keys measures in mm:   ~ 850 length  x 200 depth x 60 height (measure white keys) / 70 height (measure black keys) weight: ~  3,5 kg"
  "synthesizer keyboard 61TP/9S, 61 keys / 5 octaves, without after touch, unweighted keys measures in mm: ~ 850 length  x 162 depth x 48 height (measure white keys) / 58 height (measure black keys) weight: ~  2 kg"
  "The valid price can be found in the price list in the keybeds section ."
- Drawing https://doepfer.de/service/61TP9_drawing.pdf (Fatar, "INSIEME TASTIERA 61 TP/9 C + AFTER TOUCH", "SCALA 1:1", "DIMENSIONI mm"). My measurement at 1:1 (verified by 13.90 mm connector dimension = 81 px @150dpi): white pitch ~23.6 mm (139.3 px); white front ahead of black keys ~48 mm; black key visible ~88 mm; white key front to rear edge of cap line ~140 mm; U-shaped hinge hooks at rear ~156 mm behind front edge. MY MEASUREMENT, not stated.
- Drawing https://doepfer.de/service/88TP40GH.pdf : "Zone 1=22note, weight=95g. (GH version)" "Zone 2=22note, weight=90g." "Zone 3=22note, weight=85g." "Zone 4=22note, weight=80g." (meaning of weight not stated)

## B3 weights / effective mass
- Erwin Action Ratio Gauge guide (piano supply PDF) https://cdn.shopify.com/s/files/1/0113/8170/2756/files/ErwinActionRatioGauge.pdf
  "6:1 action ratios are quite common in many old Steinways, Baldwins and Mason & Hamlins." "each additional gram of hammer weight would equal six more grams of down weight."
  "For example, if the down weight is 50 and up weight is 24, the two added together =74, which divided in half is 37g. A balance weight close to 37g is what many pianists find optimal. Concert grands can often handle up to a 40g balance weight. Balance weights over 40 (too heavy), or under 35 (too light) will typically need correction."
  "set an accurate key dip of 10 mm at the key pin. Set a hammer blow distance of 45 mm (1.75"). Set a 1.5mm let off and 1mm drop."
  "Down and up weight measurements are important, but they do not tell us anything about inertia"
  example: "The action ratio measures at 5.7 to 1." "The down weight is 58g. The up weight is 28g." "The existing hammer weight is 9.0g at note C0."
- US5585582 (inertial balancing) https://patents.google.com/patent/US5585582 : downweight "usually being set at approximately 50 grams"; "Downweight is the minimum amount of weight that, when placed on the measuring point of the key, causes the key to go down slowly." ; "Upweight is the amount of weight that, when placed on the measuring point of the depressed key, allows the key to slowly lift."; "a note with a 10 gram strike weight and a 5 strike ratio will have a 50 gram strike balance weight."; measuring point "usually approximately 13 mm from the front end"; "Specified inertial weight ranges from 180 grams to 95 grams" (FIG 12 example)
- US8865989B1 https://patents.google.com/patent/US8865989 :
  "each rotating lever has its own “local inertia”, which is reflected back to the “key”, based on the square of its own “gear ratio”. Whatever is accelerating the key “feels” the sum of all the reflected inertias as one cumulative “effective” inertia at the key."
  "the point mass (representing the hammer head) moves 5.6 times faster (vertically) than the “application point” (AP), which is 10 mm from the front edge of the key. This is the Action Ratio, as it is generally defined. This is a fairly typical value for a grand piano key action."
  "if a 1-gram mass were added to the 9.8-gram mass, the Balance Weight (or Balance Force) would increase by 5.6 grams-force."
  "the shank rotates 9.4 times as fast as the keystick."
  EM = IK / R_AP^2 ("EM = IK R AP 2"); "the Effective Mass (EM) is found by dividing the average IK by the square of 211 mm. This results in an EM for configuration G2 of 615 grams."
  model: hammer equiv inertia "I hmr,equiv 1.68 ⁇ 10 7 g mm 2"; AP "208 mm in front of the pivot"; model balance weight 40 gf. -> my calc hammer EM = 1.68e7/208^2 = 388 g; point-mass 9.8 g x 5.6^2 = 307 g.

## B4 scissor / linear
- SOS Xkey https://www.soundonsound.com/reviews/cme-xkey : "the entire key moves down regardless of where it is pressed along its length." "This significantly changes the feel from a normal pivoted key." "The entire travel length of the low-profile keys, however, is only 3mm or so." "offer 25 near full-sized keys (the black keys are narrow)." Cons: "Short travel of keys and controllers limits performance expressiveness." "the keyboard is physically incredibly easy to play on, especially for beginners." "it is not easy to be expressively precise in exploiting it."
- Cherry scissor https://www.cherry.de/en-gb/company/cherry-technologies/scissor-technology : "Each key is equipped with a scissor module placed over the rubber domes." "up to 20 million key presses" (STREAM line) ; domes smaller "also results in a shorter key travel." ; scissor keyboards "come at a slightly higher price point."
- deskthority scissor https://deskthority.net/wiki/Scissor_switch : "The scissor mechanism functions like a pair of opposed stabilisers joined by a hinge." "Key travel is usually in the 1.0-2.5 mm range." "the original Logitech PerfectStroke had 3.2 mm key travel." "A typical scissor switch uses a small rubber dome over membranes"
- deskthority stabilizer https://deskthority.net/wiki/Stabilizer : "is a device intended to stabilize a large keyboard key." "The most common design is the wire stabiliser." "Larger scissor switches can still be given extra stabilisation."
- US8957337 https://patents.google.com/patent/US8957337 : "in some large keycaps, such as a spacebar, a plastic scissor mechanism may require a link bar to assist in transferring a force from the edge of a key" ; "may require metal linking bars for long keys, such as the spacebar or enter key." ; "the plastic material may break or deform due to torsion."

## B2
- SOS PolyBrute 12 https://www.soundonsound.com/reviews/arturia-polybrute-12 : "the keys on the newly designed keybed can be longer than those on a shallower instrument" "which means the pivot point can be further back, which in turn means that the keys stay flatter as they move up and down." "it will feel much nicer to anyone brought up on an acoustic piano."
- SOS Microstation https://www.soundonsound.com/reviews/korg-microstation : "I couldn't reliably sense the position of notes I was aiming for," ; "I won't deny the keyboard action is fast and pleasantly springy." ; "If you're prepared to put in the effort, I'm sure average‑sized fingers can adapt to it."
- KVR MPK mini thread https://www.kvraudio.com/forum/viewtopic.php?p=8546587 : "Did they go back to bendy plastic tabs from the LPK/MPK Mini mk2 and earlier" ; "the KayStep is about 1.5 keys wider than the MPK but a lot shallower." "nice, long keys is as imporant for playabiltiy as the width"

## A2 reduced-size
- DS Standard https://dsstandardfoundation.org/the-standards/ : DS6.5 6.500" (16.51 cm) 48.25"; DS6.0 6.000" (15.24 cm) 44.53"; DS5.5 "7/8th Keyboard" 5.538" (14.06 cm) 41.10"; DS5.1 5.112" (12.98); DS4.7 4.719" (11.98) ; octave = "the distance from the center of one C key to the center of the next C key"; sharps kept "close to the natural/sharp ratio found on conventional keyboards."
- PASK comparative https://paskpiano.org/comparative-studies-using-different-keyboards/ : 2006 pilot "All pianists preferred the DS5.5® keyboard based on their overall feeling of comfort." ; 2009 "The results also indicated a significant reduction in pain when using the DS6.0® compared with the DS6.5 keyboard." ; 2021 "Results based on EMG data confirmed that piano key size does affect muscular activity of selected muscles." "all participants except one in the Sydney study expressed a preference for playing on one of the two smaller sizes."
- PASK summary https://paskpiano.org/summary-of-feedback/ : "Almost without exception, they adapt very quickly to the stretto keyboard – generally within a few hours." ; "the pianist is able to swap back and forth between different sized keyboards as needed." ; 2012 survey "conducted a survey of 22 pianists who play, or have played, stretto keyboards" ; accuracy among skills where >50% rated improvement.
- PASK real world https://paskpiano.org/real-world-practicalities/ : "people almost always adapt to the smaller size remarkably quickly" "They can also switch back and forth between sizes with little or no practice."
- Stanford HPL https://humanperformance.stanford.edu/news/are-your-hands-too-small-or-is-the-piano-too-big/ : "A 2015 survey of 473 adult pianists found that only about 13 percent of women have a hand span large enough to play repeated, fast octaves comfortably on the standard keyboard, whereas 76% of men do." ; 6.0 vs 6.5 study "The researchers measured speed, accuracy, and MIDI key velocity, a proxy for force and volume." "The biggest gains in force and volume appeared in pianists whose comfortable reach tops out at an octave" "with progressively smaller gains for ninth-span and tenth-span players."
- IU dissertation 2021 https://scholarworks.iu.edu/iuswrrest/api/core/bitstreams/c9fd7db5-55e0-40e2-91b1-e04cef3b98bb/content : "The 7/8 size corresponds with the anthropometry figures, as it is 15% smaller than the standard keyboard." "In 2021, the cost of such a keyboard is $14,800, or $9800 with the original action stack" ; "the immediacy or near-immediacy of adapting to its size."
- CA2921912A1 https://patents.google.com/patent/CA2921912A1/en : prior-art table black key top width (A) 9.48–10.11 mm, at white-key plane (B) 11.20–12.10 mm (Steinway B 1984 9.70 / 11.65 ...). "fugue" ~1.10 mm. Average white key section between blacks 13.10 (C,D,E), 12.40 (F,G,A,B). Proposed: C#/D# 11.10 base 9.90 top; F#,G#,A# 10.40 base 9.90 top.
- Wikipedia musical keyboard https://en.wikipedia.org/wiki/Musical_keyboard : "Modern piano keyboards ordinarily have an octave span of 164–165 mm (6.46–6.50 in)" ; "the width of black keys averaging 13.7 mm (0.54 in)" ; "white keys about 23.5 mm (0.93 in) at the base, disregarding space between keys." ; "A 7/8 size (140 mm (5.5 in) octave span)"

## B5 costs
- Doepfer price list https://doepfer.de/preise.htm ("gültig ab November 2026, valid from November 2026"; "including 19% German tax (VAT), without shipment charges"):
  "keyboard 61TP/9 5 octaves, unweighted, with dynamic bubble contacts, without after touch   (without electronics, case and cables) 180,00"
  "organ keyboard ("waterfall") 61TP/8O 5 octaves, weighted, with dynamic bubble contacts, without after touch ... 200,00"
  "keyboard TP/9 3 octaves, weighted, with after touch, with dynamic bubble contacts (without electronics, case and cables), used in A-100PBK 120,00"
  "graded hammer action keybed 88TP/40GH, 88 keys, with dynamic bubble contacts, without after touch (without Midi electronics, case and cables) 750,00" ; with after touch 820,00
  -> per key retail: 61TP/9 2.95 EUR; 88TP/40GH 8.52 EUR (my arithmetic)
- Formlabs https://formlabs.com/blog/injection-molding-cost/ : "Simple low-volume 3D printed molds can be produced on an (SLA) resin 3D printer for as little as $100." ; aluminium "falls within the range of $2,000 to $5,000" ; "$100,000+ for a complex multi-cavity steel mold for high-volume production" ; "the cost of mold can range from $5,000 to $100,000" ; aluminium "durable enough to last a few thousand shots, depending on factors like the material and the design"
- HLH https://hlhrapid.com/blog/injection-molding-cost/ : "Simple molds are typically in the $3,000 to $6,000 range" ; "larger, more complex, higher-production / steel moulds, or multi-cavity moulds can cost from $7,000 and up." ; "Typically, you can expect the cost per part to range from $0.20 to $10.00 per piece or higher, depending on the quantity."
- KVR forum (poster's signature lists Nektar Technology) https://www.kvraudio.com/forum/viewtopic.php?p=7485152 : "The molds we use for Nektar keyboards cost >$100k to tool."
- Living hinge, MIT course doc https://stuff.mit.edu/afs/athena/course/2/2.75/resources/random/Living%20Hinge%20Design.pdf : "No test has ever worn out a properly designed and molded hinge of homo-polymer polypropylene. In most cases, the testing was simply terminated after approximately a million flexes." ; "flexed at 75°F (23°C) over a 180° angle 300,000 times, then at -20°F (-28°C) for another 300,000 cycles, and finally at 75°F for 300,000 cycles, all without failure." ; "high aspect ratio fillers and reinforcements including talc, mica, glass fibers can yield very poor hinge life." ; "Severe oxidizing environments (including direct sunlight exposure) will degrade the service life" ; thin hinge "(0.008 to 0.010 in." ; "Hinge sections below 0.008 in. (0.20mm) will cause excessive pressure drop"
- Machine Design https://machinedesign.com/fastening-joining/article/21832469/care-and-feeding-of-living-hinges : "flex more than a million cycles without failure." (other processes) ; "Living hinges can be molded from any PP resin" ; molded hinges ~0.015 in thick

## A4 / analogues
- HFES 100 draft (S-25 URL) https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf :
  3.3.7 "The centerline-to-centerline horizontal and vertical spacing between adjacent keys within the alphanumeric and numeric zones shall be within a range of 17 mm to 20 mm (0.67 in. to 0.79 in.)"
  3.3.8 "the horizontal strike surface should be at least 12 mm (0.47 in.) wide and the contact surface should be concave to match the geometry of the tip of the finger and enhance coupling during the strike"
  3.3.10 "Tactile feedback for the key activation (snap point) can be implemented by increasing key force throughout the initial 40 percent of key displacement, then reducing key force over the next 20 percent of total displacement where the switch closure occurs, and again increasing key force over the remaining key displacement range."
  "Elimination of the breakaway force or the subsequent cushioning force can result in slower keying activity, higher error rates, and increased operator fatigue"
  3.2.8 buttons force "be between 0.25 N and 1.5 N" ; displacement "between 1.0 mm and 6.0 mm"
- NIOSH key spacing Part 1 https://stacks.cdc.gov/view/cdc/194970 : "Experienced male typists (N = 37) with large fingers" "(middle finger length > or = 8.7 cm or finger breadth of > or = 2.3 cm)." "(19 x 19 mm, 18 x 19 mm, 17 x 19 mm, 16 x 19 mm, and 17 x 17 mm)." "Productivity and usability ratings were significantly worse for the keyboard with spacing of 16 x 19 mm" "Differences on these measures between the other keyboards were not significant." "The study findings support key spacing on a computer keyboard between 17 and 19 mm"
- Part 3 https://stacks.cdc.gov/view/cdc/216432 : "Participants (N = 25) typed on six keyboards, which differed in gap between keys (1, 3, or 5 mm)" "and pitch (16 or 17 mm; distance between centers of keys)" "Accuracy was better for keyboards with a gap of 5 mm compared to a 1-mm gap (p = .04)." "Net typing speed (p = .02), accuracy (p = .002), and most usability measures were better" "for keyboards with a pitch of 17 mm compared to a 16-mm pitch."
- MusicRadar nanoKEY https://musicradar.com/reviews/tech/korg-nanokey-186822 : "the black keys are the same width as the white and sit at the same height" ; "The nanoKey's 'flat' design makes it difficult to play."
- Thomann microKEY 61 MKII user review https://thomannmusic.com/korg_microkey_61_mkii_reviews.htm?rating=3 : "Narrow keys provide confort in terms of width" "the key length makes it quite difficult to play when it comes to the black keys" "the fingers come too close to the key end" "some chords become very akward to do"

## A3 products
- SOS Nektar Impact LX Mini https://www.soundonsound.com/reviews/nektar-impact-lx-mini : "The mini‑keys, with a 136mm octave span" ; "a chunky (relatively speaking) 7mm white key dip"; "if you look for slight unevenness in spacing and height you’ll most probably find it."
- SOS Nektar GX Mini https://www.soundonsound.com/reviews/nektar-impact-gxp-gx-mini : "The 25 keys, with a mere 136mm octave span, are velocity sensitive only" ; "with enough key dip — 7mm — for things to feel positive."
- SOS Yamaha CK61 https://www.soundonsound.com/reviews/yamaha-ck61-ck88 : "It has a slightly narrow 160mm octave span (as does the YC61)" ; "compact 14cm‑deep key tops." ; FSB action ; "strong springy resistance in the first few millimetres of travel, before the key really falls."
- SOS reface https://www.soundonsound.com/reviews/yamaha-reface-series : "Yamaha describe them as HQ (High Quality) with a comparable action and velocity-responsiveness to their flagship Motif XF." "The keyboard is actually bit shorter than that of, for example, the Korg Microsampler." "After an hour or so of hand-ache and bum notes" "Mini keys won’t suit everyone."
- MusicRadar Xkey https://www.musicradar.com/reviews/tech/cme-xkey-587392 : "The keys themselves are standard size and you get two octaves of them." "all of them trigger consistently along their entire length." "(a mere 16mm deep)" "The black keys are very slightly raised above the white ones."
- Korg microKEY2 spec https://www.korg.com/se/products/computergear/microkey2/page_1.php : "Natural Touch mini-keyboard"
- futuremusic Orchid review https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/ : "The harmonic intelligence sits to the left, in two rows of four buttons." "The top row sets chord quality across diminished, minor, major, and suspended." "The bottom row layers extensions, offering sixth, minor seventh, major seventh, and ninth." specs: "Combinable for extended and jazz voicings." "Three complexity tiers named Simple, Advanced, and Free progressively widen what those combinations are allowed to produce." keys "twelve small keys"; "Twelve velocity-sensitive keys give you one chromatic octave" ; "spongy touch" ; "a light, inexpensive-feeling keybed" ; Key Mode "major and minor only"; "longer chord names get squeezed and stretched" ; "cannot enter or record a user-played chord voicing" ; "additional chord combinations reachable through button presses"
- MusicRadar Orchid: "The keyboard feels cheap and lightweight, and the encoders feel a little flimsy."

## B2/B3 leverage
- US7186907B2 piano key assembly https://patents.google.com/patent/US7186907 : "the placement of 40 grams a distance of D from the pivot point 1 is equal to 20 grams at a distance of 2D or 10 grams at 4D." ; "This distance of keystick travel is directly proportional to the distance along the keystick from the pivot point." ; "the relationship between the distance from the pivot point and final velocity is linear, while the work is proportional to the square of the velocity." ; "The dynamic performance is therefore improved by moving the balance weight toward the pivot point"
- Kawai https://kawaius.com/technology/wooden-key-actions : "The extended length of the wooden key allows for a pivot point in the middle of the key," ; plastic-key actions: "the pivot point is placed at the back of the key." ; "These actions feature extra-long wooden keys for greater control,"
- (Google Patents returned a 'Sorry' bot page for US7633002 — stop hitting Google Patents)

## A1 AIST Japanese hand data (primary dataset, 2012 PDF, N = 327 M, 203 F; digital calipers)
URL https://www.airc.aist.go.jp/dhrt/hand/data/all.pdf (list: https://www.airc.aist.go.jp/dhrt/hand/data/list.html)
List page: "本データは、91項目の手の寸法の統計量です。すべて伝統的な方法により計測しました。" (91 hand dimensions, traditional methods; digital calipers with jaw tips modified for anthropometry)
5th / 50th / 95th (mm)            Men              Women
B05 Thumb joint (IP) breadth      18.4 20.1 22.0   16.2 17.5 19.1
B06 Index breadth, proximal       16.4 18.0 19.4   14.5 16.0 17.2
B07 Index breadth, distal (DIP)   14.1 15.5 17.1   12.7 13.8 14.9
B08 Middle breadth, proximal      16.7 18.1 19.7   14.9 16.0 17.1
B09 Middle breadth, distal        14.4 15.8 17.2   13.1 14.0 15.2
B10 Ring breadth, proximal        15.5 17.0 18.6   13.8 15.0 16.1
B11 Ring breadth, distal          13.6 14.8 16.3   12.2 13.1 14.1
B12 Little breadth, proximal      13.6 14.9 16.4   12.0 13.2 14.3
B13 Little breadth, distal        12.1 13.4 14.9   10.8 11.7 12.7
quotes: "B07．第２指遠位関節幅／Index finger breadth, distal (4.3.6. Of ISO 7250-1)"; row "5    14.1        12.7      13.0" ; "95    17.1        14.9      16.9" ; "被験者数              N      327         203       530"

## (post-summary additions)
- A2 Wristen et al 2006 MPPA 21(1):3-9 pilot, UNL https://digitalcommons.unl.edu/musicfacpub/7 (curl-verified meta description):
  "each of the two participants was connected to an 8-channel electromyography system"
  "a hand span of 8 inches or less was used to define a "small-handed" pianist"
  "We found that small-handed pianists preferred the smaller keyboard and were able to transition between it and the conventional keyboard."
  "The maximal angle of hand span while playing a difficult piece was about 5° smaller radially and 10° smaller ulnarly for the 7/8 keyboard"
- A3 SOS MicroLab mk3 https://www.soundonsound.com/reviews/arturia-microlab-mk3?amp : "mini piano‑style keys"; "It has a decent feel and resistance to it, it's relatively quiet and it plays much nicer than the Launchkey Mini" (no dims)
- A3 SOS Launchkey Mini MkIII https://www.soundonsound.com/reviews/novation-launchkey-mini-mkiii?amp : "there's plenty of spring and resistance in a small amount of travel." (no dims)
- A1 AIST joint DEPTHS (all.pdf, same source https://www.airc.aist.go.jp/dhrt/hand/data/all.pdf), 5/50/95 mm, M | F:
  D03 Index finger depth, distal: 11.7/13.0/14.4 | 10.6/11.5/12.5  (quote rows "5     11.7      10.6      10.8", "95      14.4      12.5      14.2")
  D05 Middle finger depth, distal: 12.2/13.6/15.4 | 10.9/11.9/13.0 ("95     15.4      13.0      14.9")
  D09 Little finger depth, distal: 10.2/11.5/13.1 | 9.1/10.1/11.4 ("95     13.1       11.4      12.8")
  definition D03: "示指を伸ばした状態での、示指の遠位指節間関節の厚み。"
- A3/B2 SOS Xkey37 https://www.soundonsound.com/reviews/cme-xkey37 (curl-verified):
  "find the absence of anything like a pivot action, never mind a weighted action, a little disconcerting, I actually found it liberating and very forgiving of my somewhat limited technique."
  "The short, less than 3mm key travel, and an action that results in the keys depressing in exactly the same way no matter where you press along their length, means you can get around the keys very quickly."
  "The fact that the keys are normal width, however, means you don’t frequently end up with a fistful of wrong notes, as is often the case with compact keyboards featuring miniature keys."
  "they transmit polyphonic aftertouch (poly pressure) MIDI messages."
- B (feel) NIOSH keyswitch EMG https://stacks.cdc.gov/view/cdc/187670 (abstract, NIOSH description):
  "six participants tapped with their index fingers on five isolated keyswitch designs"
  "activation force (0.31 N vs. 0.59 N; 0.55 N vs. 0.93 N), (2) key travel (2.5mm vs. 3.5mm)"
  "The amplitude of muscle activity for the first dorsal interossei increased 25.9% with larger activation forces"
  "decreased up to 40.4% with longer key travel"
  "the duration of muscle activity for all muscles, except flexor digitorum profundus, decreased up to 49.1% with the buckling-spring design relative to the rubber-dome design."
- NIOSH https://stacks.cdc.gov/view/cdc/214522 : "Greater keyswitch make forces were associated with increased forces, joint torques and joint stiffnesses, however this relationship was not monotonic."
