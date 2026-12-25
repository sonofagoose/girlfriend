# Sensing velocity, pressure and position

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of six run together. Read pages, manuals, datasheets and patents. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---

REPORT: Sensing velocity, pressure and position (strand report; background file lines 3961-4024 read; not repeated here)

## 1. Per-key sensing options (3–6 mm straight-down key, ~10.5 mm between neighbouring centres)

| Option | Evidence | Pros / cons for this key |
|---|---|---|
| Linear Hall + magnet | DRV5055 [page, ti.com/product/DRV5055 + datasheet SBAS640C]: 20 kHz BW; SOT-23 2.92×2.37 mm; ICC 2 mA typ / 4 mA max at 3.3 V; noise 0.2 mT p-p (full BW, 3.3 V); quiescent drift "±1% × VCC" over temperature; sensitivity 12.5–100 mV/mT at 5 V, ranges ±169 to ±21 mT; A versions STC 0.12 %/°C (to offset magnet). TMAG5253 [page, ti.com/product/TMAG5253]: 1.4×1.1 mm X2SON, ~2 mA active, <20 nA shutdown, power-on <25 µs (bipolar), 15 kHz BW, sensitivity error 15%. SS49E [search]: 1.4–2.5 mV/G by datasheet revision, 4.2–6 mA typ. A1324 [search]: 5 mV/G, 6.9 mA typ, 4.5–5.5 V supply. | Cheap, proven in gaming boards. Field is strongly non-linear (see arithmetic below). Picks up stray fields. Several mA per sensor. A Hall IC needs ~1 mm height under the magnet path. An LED can sit beside it on the PCB. |
| Inductive (PCB coil + metal target) | Azoteq IQS9342 [page, datasheet v0.2.1 read via pdftotext]: "up to 42 channels", "up to 16 kHz sampling rate", "16-bit raw data per channel", "Environmental tracking", QFN64 8×8×0.75 mm, applications include "Musical equipments". IQS9320 [search]: 20 ch, ">1 kHz" in the datasheet vs "4 kHz" in marketing. Azoteq key module [page, overview PDF Rev 1.0]: "single inductive sensor" gives velocity, full-stroke position and "Poly aftertouch available from the same sensor, no added cost"; "based on a mature sensing platform developed for the gaming keyboard market"; "minimally affected by dust, light, fluids, or the environment". TI LDC3114 [search]: 4 ch, 0.625–160 SPS, built for micro-deflection buttons, so too slow for velocity. LDC1614 [page]: 4 ch, 28-bit, 4×4 mm; rate not stated on the page (4.08 kSPS [memory]). | One chip covers ~40 keys. The coil is a flat PCB trace and the target is metal on the key underside, so height is minimal. Not affected by static magnet fields [mine: the principle is eddy-current, not magnetic flux]. A coil occupies PCB area, so an LED must fit beside or inside it [mine]. Push 3 pads use inductive sensing (background file). |
| Optical reflective | McPherson: QRE1113, 1 kHz, 12-bit (background file); 600 Hz, "12 bits (8-10 bits in practice)" [page, CHI 2011]. PHOTON (NIME 2026) [page, pure.uva.nl …nime2026_85.pdf]: Vishay VCNT2025X01, 2.5 mm SMD; "approximately 100 reliably distinguishable position levels" over ~1 cm; response "not intrinsically linear"; sensors power-gated one at a time through a TLA2518 ADC; ">250 Hz" in subset mode; board height kept "below 5.0 mm". | Cheap and immune to magnets. Non-linear, so two-point calibration is needed. An LED lighting the same key, and ambient light through a translucent key, are interference risks [mine]. |
| Capacitive (Topre) | Realforce GX1 [search]: actuation settable in 4 levels (0.8/1.5/2.2/3.0 mm). RTINGS measured min step 0.06 mm, "Detection Ratio of 69%", bottom deadzone 0.65 mm [search]. Wooting: dome makes "a half-way signal nearly impossible to achieve consistently" (background file). | Weaker measured linearity than Hall or optical in RTINGS's tests [search]. |
| FSR / pressure film | Only responds after contact (background file). | Gives pressure but no travel or velocity before bottom-out. |
| Dual-contact rubber dome | Roland US7151212 [page, Google Patents]: compact desk keyboard with "stroke … shorter than … ordinary"; velocity from the time difference between two contacts. Transit times [search, USPTO patents]: 1.6–50 ms through a zone; 4–100 ms on piano-style switches; scanning every 400 µs gives "120 velocity increments" over 48 ms. | Gives no position and no pressure. |
| Piezo | No source read. | Not covered: see Not found. |

**Arithmetic [mine]** (N42 3×2 mm magnet, exact on-axis cylinder formula; neighbour field by dipole approximation):
- Own field vs gap: 5 mm → 13 mT, 4 mm → 22, 3 mm → 42, 2 mm → 90, 1 mm → 224 mT. The first 1 mm of travel gives only ~9 mT of change; the last 1 mm gives ~130 mT.
- A sensor that covers the full stroke needs about ±169 mT range (DRV5055A4, 12.5 mV/mT at 5 V, ~8 mV/mT at 3.3 V). At that sensitivity the top millimetre is ~70 mV.
- Neighbour magnet at 10.5 mm: −0.2 to −1.1 mT across its stroke, a swing of ~0.9 mT, which is ~10% of the top-millimetre signal. At 21 mm it is ~0.15 mT.
- Quiescent drift (±1% of 3.3 V = ±33 mV) equals about ±4 mT, comparable to half the top-millimetre signal.
- A 12×4 mm N42 loudspeaker magnet gives ~3.5 mT on axis at 30 mm and ~0.8 mT at 50 mm.

## 2. How velocity is computed from continuous position
- **Two thresholds, timed:** Plink and the Arduino Hall board (background file). PHOTON derives note-on and note-off velocity "from measured event timing" through a configurable curve [page]. Azoteq makes the thresholds programmable, with velocity "at multiple places in the keystroke"; "low-placed trigger points … synthesizer", "high-placed … organ" [page].
- **First difference of position:** McPherson computes "Continuous key velocity … from the first difference of position". At 600 Hz this gives "10 to over 100 samples" per keystroke on a piano key. Velocity is taken at escapement, "approximately key position 0.65" [page, CHI 2011].
- **Average speed from rest to threshold:** wooting-analog-midi source code (lib.rs) [page]: host refresh `REFRESH_RATE: f32 = 100.0`; velocity = (depth − start depth)/elapsed time until depth > threshold 0.5; "aftertouch" = key depth after note-on, i.e. position, not force.
- **Instantaneous velocity and acceleration from filters:** Azoteq [page].
- **Timing resolution [mine]:** fast strikes span ~1.5–4 ms (Melodicade 1.5 ms in the background file; patents above). At 1 kHz that is only 1–4 samples, so the top of the velocity range collapses to a few steps unless crossing times are interpolated between samples or the scan rate is ~10 kHz per key (40 keys × 10 kHz = 400 kS/s).
- **Gaming rates:** libhmk supports "8kHz polling rate on some microcontrollers" [page, GitHub]. Rapid-trigger resolution "as sensitive as 0.1mm" [search, wooting.io]; Wooting's guides say lower values add "jitter" [search].
- **MIDI 2.0 velocity:** 16-bit [memory].

## 3. Hall parts, multiplexing, calibration
- Parts: see table. Wooting's own sensor part is unidentified; a forum post reads its marking as "LQ403s", which a distributor could not match [search].
- **Multiplexing:** TI SLYA093 [page] shares one output among sensors through the TMAG5253 enable pin: "capable of supporting a capacitive load of 1nF"; at 20 pF per sensor, "up to 50 sensors" per line. Plink feeds 16 SS49E through a CD74HC4067 into one ADC pin (background file).
- **Power-gating cost [mine]:** with a <25 µs power-on, gating 40 sensors one after another takes ≥1 ms, which caps each key near 1 kHz. Leaving them all powered costs ~80 mA typ (DRV5055 at 3.3 V) or ~240–280 mA (SS49E/A1324).
- **Calibration:** Wooting records "the resting analog value for each switch" at power-up, and outside fields "are recorded into the calibration itself" [page, wooting.io/post/when-magnets-mess-with-your-wooting]. Symptoms of interference include "Keys trigger when you don't press them". libhmk calibrates "without requiring user intervention" (method not stated) [page]. Rule of thumb from an enthusiast blog: 20→30 °C costs ~1.2% flux; recalibrate after 5 °C changes [search]. NdFeB coefficient about −0.12 %/°C [memory].
- **Crosstalk between neighbouring keys:** no measured source found. Estimate in §1 [mine].

## 4. Musical uses beyond velocity
- **More touch dimensions:** McPherson and Kim sense "velocity, percussiveness, rigidity, weight, and depth". Percussive presses show "a large initial velocity spike". Using all features gave "a 25% relative improvement in accuracy versus velocity alone" [page, CHI 2011].
- **Release velocity:** McPherson (background file); PHOTON [page].
- **Multiple simultaneous trigger depths:** "all three trigger ranges may be combined and used simultaneously" [page, Azoteq].
- **Poly aftertouch from bottom travel with no extra sensor:** Azoteq [page]. Wooting's MIDI tool maps depth to aftertouch [page]. Lumatone, PolyBrute FullTouch and Osmose are in the background file. No Osmose sensor type or rate found [search].
- **Rapid trigger and continuous rapid trigger** [page, libhmk].
- **Where along the key it is pressed:** needs an added surface sensor (TouchKeys, background file).
- **One key as note and as drum pad with different thresholds:** no documented example found.

## 5. Latency
NIME 2016 (McPherson, Jack, Moro) [page, nime2016_paper0005.pdf]:
- Wessel and Wright: aim for "latency less than 10ms", with jitter under 1 ms.
- Tapping a steady beat varies "around 4ms"; "An asynchrony of 6ms … is detectable".
- Theremin players: "20-30ms".
- Musicians can stay in sync "up to 55ms" by playing ahead.
- "almost none of the tested configurations" met the guidelines; Bela reaches "submillisecond latencies and jitter under 50µs".

Jack et al. 2018 [search]: no rating difference between 0 and 10 ms; 20 ms and 10 ± 3 ms jitter lowered ratings without hurting timing.

## Not found
- core.ac.uk returned 403, so that copy of the NIME 2016 paper was not read (the nime.org copy was).
- The Jack 2018 PDF came back empty.
- The RTINGS research page did not render.
- wooting.io/post/what-is-rapid-trigger returned 404.
- Sensor parts in Gateron and Keychron boards.
- Measured key-to-key magnetic crosstalk.
- Piezo key sensing data.
- Osmose sensor type and rate.
- LDC1614 sample rate on TI's page.
- Prices per part.
- Any design that uses the sensing magnet as a breakaway detent.
- A documented note/drum dual-threshold key.

## Strongest evidence against the working assumption
1. **1–2 kHz is too coarse for velocity on short travel.** Fast strikes take ~1.5–4 ms, so only 1–4 samples land in the window. Gaming parts already run 8–16 kHz (IQS9342 16 kHz; libhmk 8 kHz polling) [page].
2. **Power-up calibration alone is insufficient.** Quiescent drift (±1% VCC ≈ ±4 mT [mine]) and fields captured during calibration [page, Wooting] call for continuous rest tracking. The device's own loudspeaker magnets are a stray-field source (~0.8–3.5 mT at 30–50 mm [mine]).
3. **The magnet field is very non-linear.** The 1/z³ fall-off gives about 15× less signal in the top millimetre than in the bottom millimetre, and the top millimetre is where triggering and velocity happen. The neighbour at 10.5 mm adds ~10% of that signal [mine].
4. **"Pressure" from Hall is position, not force.** Hall gives over-travel depth (as in the Wooting MIDI tool); real force needs a compliant end stop [page].
5. **The breakaway magnet is unproven.** No source shows a breakaway magnet sharing a Hall sensor. A detent's steel or second magnet near the sensor would add a large fixed field and may push a sensitive part out of range [mine].
6. **Inductive sensing undercuts the Hall approach.** It is magnet-immune, ~42 keys per chip, built for gaming and music keys, with poly aftertouch from the same sensor (Azoteq) [page].

Memory note: none used.