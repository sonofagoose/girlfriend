# Weighted feel and velocity control in short travel

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of six run together. Read pages, manuals, datasheets and patents. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---

REPORT: Weighted feel and velocity control in short travel (research only; no design advice)

Note on coverage: I made about 36 tool calls and fetched 6 primary pages. Several questions are covered only at [search] level, and the gaps are listed under "Not found".

## 1. What makes a key feel "weighted"

| Quantity | Figure | Tag / source |
|---|---|---|
| Acoustic grand, static down-weight | about 45–55 g (one forum says 50–55 g is typical, and under 50 g is light) | [search] PTG/technician pages, e.g. https://my.ptg.org/discussion/minimum-data-for-touchweight-analysis |
| Acoustic grand, up-weight | about 19–29 g (another guide gives about 20–25 g) | [search] same |
| Balance weight and friction | balance = (down + up)/2; friction = (down − up)/2. With the figures above, friction is about 12–15 g | [search]; [mine] arithmetic |
| Synth action / semi-weighted / graded hammer | about 30–40 g / 40–50 g / 60–70 g bass and 45–50 g treble (all from one non-expert guide) | [search] https://pianoranked.com/weighted-vs-semi-weighted-keys/ (not fetched) |
| Hammer digitals, "grams to sound and sustain middle C" | 72 g (Yamaha DGX‑660) to 78 g (Roland FP‑60). This method is different from static down-weight. | [search] Sweetwater experiment (page refused 403) |
| Grand key travel; key speed | 9.5 mm (max key rotation 1.7°); key speed up to 0.6 m/s | [page] https://www.mdpi.com/2075-1702/8/4/76 |
| Finger force while playing | "High peaks, up to 25 (N), at fortissimo"; reaction force "vary from 0.5 (N) up to 38 (N) in a few milliseconds" | [page] same (quoting literature) |
| Inertia, Steinway D C4 (moment of inertia about the key pivot) | hammer as felt at the key 202,577 g·cm² (ratio θH/θK = 10.5); wippen 4,332; key stick 50,463; **whole action 257,311 g·cm²** | [page] Nakamura, "Practical application of Moment of Inertia (1)", squarespace PDF |
| Key stick alone, C4 | Steinway D 50,400; Yamaha C3 31,000; Kawai K3 6,000 g·cm². "huge differences between manufacturers" | [page] same |
| Effective mass at the key front | whole action about **380–490 g**; key stick alone about 75–95 g; Kawai K3 stick about 9–11 g | [mine] MoI ÷ r², assuming 23–26 cm from balance point to key front [memory] |
| Let-off (escapement) | appears as "a harsh point" with increased force on the force/travel curve; position about 3 mm (prototype) versus 4 mm (demonstrator); size not quantified | [page] MDPI |
| Waterfall organ, mini keys, bottoming out | not found | — |

**Inertia scale [mine].** Askenfelt and Jansson, as cited by Goebl, give 25 ms to key bottom at forte and 160 ms at piano. Over about 10 mm with constant acceleration, that is roughly 32 m/s² and 0.8 m/s².
- At 400 g effective mass, inertia adds about 1,300 gf at forte and about 32 gf at piano.
- At 10 g, it adds about 33 gf at forte and under 1 gf at piano.

So on a grand, inertia makes up most of what the finger meets in loud playing. On a 10 g key it is negligible in soft playing.

## 2. Ways to add weighted feel in little height

| Method | Evidence and size | Drawbacks / notes |
|---|---|---|
| Added mass | The inertia arithmetic above [mine]. The Kawai K3 key stick has only about 9–11 g effective, and its action gets weight from the hammer coupled through the lever ratio [page + mine]. | A straight-down key has no lever ratio, so the mass felt is the real mass. Reaching hundreds of grams effective is impractical; tens of grams is plausible [mine]. |
| Magnet attraction (breakaway) | Void switch (open source, 3D printed, no spring): a slider magnet and a housing magnet attract, and pressing pulls them apart. "Tactility" comes from the plastic spacer between them, ranging "from an unimaginably tactile 0.0 mm ... to not quite 2 mm". A third, keycap magnet levitates the key back up. | [page] https://hackaday.com/2021/08/02/mag-lev-switches-are-the-future-of-clacking. No force figures are published. |
| Magnets flattening a spring | Gateron Jade Attraction HE switch: "three small permanent magnets" in the base oppose the spring's rise, giving a claimed 30 gf "±2gf" through the whole stroke. Hall-effect sensed. | [page] https://gateron.com/blog/detail/jade-attraction-he-switch-set. This is maker marketing with no curve published. It shows magnets can shape a force curve inside a switch footprint. |
| Darfon Maglev | No data found | — |
| Eddy-current damping | Chen et al. (J. Phys. D 46 075001): eight NdFeB rings in a Halbach array (OD 13 mm, ID 6.5 mm, 3 mm thick, Bres 1.21 T) around a 6 mm copper rod with a 0.25 mm gap. Measured **4.3 N·s/m**, which is about 130 gf at 0.3 m/s [mine]. The model is F = −σ·τm·v·(field integral), so force rises in proportion to σ, conductor thickness and B². Other reported scales: 53 N·s/m (vehicle prototype), 215 N·s/m, 82.8 N·s/m. | [page] https://homes.m-tech.aau.dk/shb/papers/JPAP13-eddycurrentdamper.pdf; [search] others. Estimate for a single 5 mm magnet over 1 mm copper (c ≈ σ·t·B²·A·k with B ≈ 0.3 T, k ≈ 0.3): about 0.03 N·s/m, or about 1 gf at 0.3 m/s [mine, rough]. The force scales with speed, so it is largest on fast strikes. I found no use in an instrument. |
| Viscous / grease, elastomer domes | Not researched (budget) | — |
| Active haptics (voice coil per key) | UCLouvain haptic grand key. The coil fits within one key's width at 14 mm key thickness on a 10 cm key. Coil 65 g, 218 turns, 12.6 Ω, 35.7 N/A measured, about 0.75 T gap field, 12 mm iron walls. Claims peaks "up to 50 (N) in less than 20 (ms)". Mean Joule loss 0.99 W during the test. It follows a real-time multibody model of a grand action, and the authors say it reproduces the touch "quite faithfully". | [page] MDPI. Drawbacks: a 65 g moving coil per key, about 1 W per key while active, iron structure, and real-time control. Inertia only "increased by 3%" against a grand key. |

## 3. Travel, force curve and loudness control

- **Goebl, Bresin and Galembo (JASA 2005)** [page] https://iwk.mdw.ac.at/goebl/papers/Goebl-Bresin-Galembo_JASA2005_PianoAction.pdf
  - Two kinds of touch: "pressed" (finger starts on the key) and "struck" (finger arrives moving).
  - Struck touch reached hammer velocities of "almost 8 m/s"; pressed "hardly exceeded 5 m/s".
  - "pressed touch is a more effective way of transforming finger force into hammer velocity", and the paper suggests this "may also hold for a measure of tone control".
  - Finger-to-string travel time ranges from 20 ms to about 200 ms.
- **Keystroke variability (14 pianists)** [search] academia.edu: variability in key speed was highest at the softest level.
- **Reading [mine]:** soft, controlled playing on a grand uses slow, pressed travel over about 10 mm. Halving the travel halves the time over which loudness is set. No study was found that measures dynamic accuracy against key depth directly.
- **Xkey (3 mm), LUMI, QuNexus:** already covered in the earlier file; nothing new found. The EP‑133 maker guide only has section titles ("12.1 enable velocity sensitivity") and the warranty line "Tactile feedback may vary between keys" [page]. A Thomann user says velocity must be switched on in settings [search].
- **Finger-drum pads** [search, forum opinion]
  - MPC Live: one owner reports a gap between the pad bottom and the sensor, so "a minimum amount of pressure required".
  - Sensitivity and threshold are each set 1–16; the maximum setting caused ghost notes.
  - A quick double hit can be "choke[d]" by bounce.
  - Maschine Mk3: minimum trigger force is not adjustable.
  - No gram or travel figures for MPC-style pads were found.

## 4. Keyboard switch force curves and fatigue

- **Typical switches** [memory, unverified]: Cherry MX Red linear, about 45 cN at 2 mm actuation and 4 mm total travel; MX Black linear, about 60 cN; MX Brown tactile, about 55 cN peak. Progressive and long springs raise the force toward the bottom.
- **Fatigue** [search] PubMed 10635542, Gerard et al. 1999, 24 transcriptionists: the 0.83 N (about 85 gf) keyboard gave the highest typing force, finger EMG and discomfort. The lowest EMG came with the 0.28 N and the 0.72 N audible-click keyboards.
- No user reports on "heft" were captured.

## 5. Making keys of different lengths feel identical

- **Lever keys** [search]: Roland, digitalpiano.com and Yamaha (CLP‑800, "longest-ever pivot length") all say a longer hidden length moves the pivot back, so the back of the key feels less heavy. Yamaha's "Linear Graded Hammers" claim per-key matched weight (marketing).
- **Straight-down keys:** nothing published was found.
- **Reading [mine]:** a level-travel key has no pivot gradient, but a press away from centre creates a twisting load on the guides, adding friction. Gateron markets its Dual‑Drive stem against off-centre "wobble" [page]. With the same material, a 72 mm and a 52 mm key differ in moving mass roughly in proportion to length unless ballasted.

## Not found
- Refused (no workaround tried): musicplayer static touchweights thread (403); pianoworld (redirected to the tollbit paywall host); Sweetwater key-weight experiment (403).
- Tom's Hardware maglev article: content truncated, nothing usable.
- No data: Darfon Maglev specs; a Void switch force curve; waterfall organ and mini-key weights; measured let-off size; elastomer dome curves; viscous dampers; eddy damping in any musical or haptic product; MPC pad force and travel.
- No study of velocity accuracy against key travel or weight.
- Nothing published on matching the feel of keys of different lengths.

## Strongest evidence against the working assumption
1. **Mass is about 40 times too small to read as "weighted".** A grand's effective mass at the key front is about 380–490 g [mine from page]. 8–12 g adds about 1 gf at piano speeds and about 33 gf at forte [mine]. What remains is a spring-type static force, which is what synth actions are.
2. **A spring or magnet key pushes back as hard as it resists.** On a grand, up-weight (about 20–25 g) is well below down-weight (about 50 g) because of about 12–15 g of friction [search]. A low-friction 55–65 gf key would push back with nearly 55–65 gf, against the grand's 20–25 g. Separately, the closest switch data (0.83 N, about 85 gf) gave the most finger EMG and discomfort [search].
3. **A magnetic breakaway at the top is a force threshold before motion.** The earlier file found that finger drummers and pad players reject exactly that (dropped light hits). The grand's tactile event is the let-off partway down the stroke ("harsh point", about 3–4 mm per MDPI), not at the start.
4. **"Light" eddy damping is either negligible or large.** A single small magnet gives about 1 gf [mine]. Useful damping (4.3 N·s/m) took a 13 mm Halbach stack with a 0.25 mm gap [page]. Damping is also proportional to speed, so it resists loud strikes and fast repeats the most, which is the opposite of a hammer action's let-off.
5. **5 mm is about half a grand's 9.5 mm.** Pressed-touch control over a long stroke is linked to tone control [page], and soft notes are already the least consistent [search]. Against this, drummers prefer short travel (earlier file).

Memory: nothing used or new.