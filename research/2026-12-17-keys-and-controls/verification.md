# Verification of the six reports

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Verifying agent, 2026-12-17. Re-checked the six reports' claims against their sources. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---

CHECKER REPORT. I made about 27 tool calls. I did not read the earlier research file, because my task named no line ranges for it.

## A. 15 claims checked

| # | Claim (report) | Verdict | Source |
|---|---|---|---|
| 1 | Hammond leaf-spring keys: "supported by a pair of leaf springs", "substantially rectilinear translatory movement", up-stop and down-stop, "key stroke is short" (R1) | CONFIRMED [page]. The text is OCR, so the wording is approximate. | patents.google.com/patent/US2253782 |
| 2 | DRV5055: ICC 2 mA typ / 4 mA max at 3.3 V; 0.2 mT p-p noise; quiescent drift ±1%×VCC (R3) | CONFIRMED [page, datasheet SBAS640C]. The drift is specified over −40 to 125 °C against 25 °C. R3 treats it as working drift, which **overstates** the ±4 mT figure. At 5 V the ICC is 3 mA typ / 5 mA max. | ti.com/lit/ds/symlink/drv5055.pdf |
| 3 | TMAG5253: power-on <25 µs (bipolar), about 2 mA, 15 kHz, 1.4×1.1 mm (R3) | CONFIRMED [page]. The 2 mA figure is at 1.8 V. Unipolar power-on is <80 µs. | ti.com/product/TMAG5253 |
| 4 | SK6812MINI-E: R 1–2 / G 3–4 / B 0.5–1 lm at 12 mA; PWM 1.2 kHz; 1 mA static (R4) | CONFIRMED [page, pdftotext] | akizukidenshi.com/goodsaffix/sk6812mini-e.pdf |
| 5 | MDPI haptic key: 9.5 mm dip, 1.7°, 0.6 m/s, 25 N at ff, 65 g coil, 35.7 N/A, 0.99 W, inertia +3% (R2) | CONFIRMED [page] | mdpi.com/2075-1702/8/4/76 |
| 6 | Same source: let-off "about 3 mm vs 4 mm" (R2) | NOT FOUND on the page. The page gives no mm figure for let-off; it only says the Phase B force difference lies at **4–7 mm**. | same |
| 7 | Goebl 2005: struck "almost 8 m/s", pressed "hardly exceeded 5 m/s"; pressed more effective, "may also hold for… tone control"; travel times 20 to about 200 ms (R2) | CONFIRMED [page]. The same paper also gives staccato ff "peaks up to 50 N" and pp "hardly exceeds 0.5 N". | iwk.mdw.ac.at/goebl/papers/Goebl-Bresin-Galembo_JASA2005_PianoAction.pdf |
| 8 | Chen eddy-current damper: 4.3 N·s/m, 0.25 mm gap, 1.21 T; another prototype 53 N·s/m (R2) | CONFIRMED [page] | homes.m-tech.aau.dk/shb/papers/JPAP13-eddycurrentdamper.pdf |
| 9 | Cherry MX LP Red: 3.2 / 1.2 mm travel, 30/45/100 cN (R1) | COULD NOT CHECK on page (cherry.de returned 404). The figures match at [search] level, and the height is still unsourced. | cherry.de/en-gb/product/mx-low-profile-2-0-red |
| 10 | Azoteq IQS9342: 42 channels, 16 kHz (R3) | [search] only. The datasheet is still preliminary (v1.0-rc2, June 2026). Search summaries tie 16 kHz to the 42 processed channels; it is unclear whether that is per channel. | azoteq.com/wp-content/uploads/2026/06/IQS9342_datasheet_v1.0-rc2_prelim.pdf |
| 11 | Push 3 colours: root = track colour, in-scale = white, played = green, out-of-scale hidden (In Key) or unlit (Chromatic) (R4) | CONFIRMED [page] | ableton.com/en/push/manual |
| 12 | MC-707 STEP LEN 1–128, SCALE 1/8–1/32 plus triplets, so 16 bars needs 1/8 (R5) | CONFIRMED [page, Reference Manual] | static.roland.com/assets/media/pdf/MC-707_Reference_eng02_W.pdf |
| 13 | Move: "9 high-resolution, touch-sensitive encoders", 1.3" 128×64 OLED, maximum clip 16 bars (R5) | CONFIRMED [page] | ableton.com/en/move/manual |
| 14 | arc: 64-segment ring, 16 brightness steps, 1024 ticks per revolution (R6) | CONFIRMED [page] | monome.org/docs/arc |
| 15 | MIL-STD-1472F knob separation of 25 mm edge-to-edge minimum and 50 mm optimum, with a "secondary movement / press to engage" remedy (R6) | Partly CONTRADICTED. Exhibit 6.1.5.4.1 is an image, so the figures could not be read. The "optimum" spacing and "secondary knob control movement" rules are in **§6.1.5.5, Ganged (concentric) knobs**, not single knobs [page]. The newer FAA guidance table 6.4.1.1 (cites MIL-STD-1472G) gives **25 mm centre-to-centre minimum, 51 mm preferred** and a 13 mm minimum height [page]. | hf.tc.faa.gov/hfds/…/Ch6_Controls_and_visual_indicators.pdf; hfcc.dot.gov/…/Chapter_06_Section_04.html |
| + | Aeros mute can be immediate, end of measure or end of loop (R6) | CONFIRMED at [search]: the default is **End of Measure**. It applies to double-tap mute; mixer-screen mute is always immediate. | singularsound.com Aeros manual 3.4.2; forum.singularsound.com/t/39159 |

## B. Contradictions between reports
1. **Quantised mute.** R5 says mutes are "described as immediate" and next-bar mute "is not standard". R6 shows the Aeros mutes at the end of the measure by default (#15+).
2. **Knob pitch.** R6 reads 25 mm as edge-to-edge, which needs about 42 mm pitch, so 8 knobs would not fit. On the 1472G centre-to-centre reading, a 31 mm pitch meets the minimum but not the 51 mm preferred figure (#15).
3. **Moving mass.** R1's 41 Hz resonance assumes a 3 g cap. R2 and the design use 8–12 g. At 10 g on 0.2 N/mm it is about 22 Hz [mine].
4. **Finger force.** R2 cites 25 N at ff (MDPI). Goebl gives 50 N for staccato ff (#7).
5. **Let-off depth.** R2 gives "about 3–4 mm" [page]. The page says Phase B lies at 4–7 mm (#6).
6. **Hall drift.** R3's ±4 mT treats a full −40 to 125 °C spec as drift in use (#2). Its conclusion (track the rest position continuously) still holds, on weaker evidence.

## C. Five strongest failure modes
1. **Velocity resolution.** Over 5 mm the top millimetre gives about 9 mT of field change against 130 mT at the bottom [R3, mine; formula rechecked]. Fast strikes last about 1.5–4 ms, so a 1–2 kHz scan gets 1–4 samples. *Least damaging change:* scan each key at ≥8 kHz and interpolate the threshold-crossing times. Either a parallel ADC or the inductive chip (#10, if 16 kHz proves to be per channel) could supply this.
2. **Flexure tilt and ringing.** R1's arithmetic checks out [mine]: tilt stiffness falls 12–44× near the bottom of travel, which is where aftertouch is read. Bare steel leaves barely damp themselves, and Hammond needed both an up-stop and a down-stop (#1). *Least damaging change:* elastomer-damped stops at both ends plus pre-bent leaves, keeping the current module.
3. **Top breakaway magnet.** It sets a force threshold before the key moves, which loses soft hits on drums [R2]. It also puts a fixed field next to the Hall sensor [R3]. The tactile event in a grand action comes mid-stroke (#6). *Least damaging change:* remove the magnet, or move the detent to mid-travel.
4. **Tap-to-mute on the level knob at about 31 mm pitch.** Every product read puts mute on a separate control [R5]. FAA guidance calls knobs "especially susceptible to inadvertent activation" [page, #15]. Separately, a 1.43" round module is 43.2 mm across, wider than the 36 mm hood [R6, search]. *Least damaging change:* ignore rotation while the knob is pressed and act on release only (firmware), and fit a smaller round display.
5. **Milky caps with one hue per pitch class.** In sun a white cap reflects about 25,000 cd/m² against roughly 1,000 cd/m² of LED light [R4, mine]. Twelve hues are more than the 8 that stay distinguishable under colour-vision deficiency. No product read uses hue per pitch by default (#11). *Least damaging change:* code by role (root / in-scale / out-of-scale / played), keep pitch hues as an option, and use darker cap stock.

## D. Not researched by anyone
1. **Mechanical noise of the action.** Leaf ping and stop clack, and how much leaks into the two live audio inputs or a built-in microphone while looping.
2. **Total power and heat budget.** It was never summed: 160–200 LEDs at 1 mA each when dark and up to 7.4 A at full white (#4), 32 Hall sensors at 2–3 mA, plus the DSP. Whether the unit runs on battery is also unknown.
3. **Drum use of a flexure key.** Repetition rate and settling time for rolls and flams at 22–41 Hz resonance, and leaf fatigue around 10⁷ cycles at the clamps. No test data exists in any report.

Also thin: the clear pressure wheel and the voicing strip in the front-right area, which no report addressed beyond general notes on accidental touches.

Memory: no memory facts were used.