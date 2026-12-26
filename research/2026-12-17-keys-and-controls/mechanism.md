# Straight-down key mechanisms and height

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of six run together. Read pages, manuals, datasheets and patents. Kept as the report was handed back, less local file paths, with its punctuation and a few words tidied on 2026-12-26. Check a figure at its source before relying on it.*

---

## Strand report: straight-down key mechanisms and height

Tags: [page] means I read it on the fetched page. [search] means I saw it only in a search summary. [mine] is my own arithmetic or inference. [memory] is my unverified recall. This report does not repeat what file D already establishes: the Xkey figures, the TI scissor patent's travel preference, the magnetic-keyswitch patent titles, and the OP/EP-133 findings.

### 1. Ways to make a 21 × 52–72 mm cap travel level

| Mechanism | How it works and how far it travels | Weaknesses | Products and sources |
|---|---|---|---|
| Scissor / pantograph | Two crossed arms under the cap. Travel is small in laptop use. | The plastic clips are fragile. One teardown says the assembly "can fall apart" [search, Pinebook Pro docs]. Arm length limits travel, so 5 mm needs long arms [mine]. | Laptops. Cherry SX (scissor over a rubber dome) [search, cherry.de] |
| Cherry MX ULP's own guide | "two arms pivot from a frame and are pulled together using a coil spring". A transparent centre plunger carries the cap. Travel 1.8 mm. | Short travel only. | https://telcontar.net/KBK/Cherry/MX_Ultra_Low_Profile [page] |
| Butterfly | About 0.5 mm travel. Apple ran a repair programme for debris failures [memory]. | Cannot reach 3–6 mm [mine]. | Apple 2015–19 laptops [memory] |
| Wire stabiliser beside a switch | A torsion wire ties the two ends of a long cap together. | Rattle and wobble are reported and need lube and tuning to remove [search, stabiliser reviews]. A wire levels only one axis. The switch stem does the rest [mine]. | Low-profile stabilisers exist for Choc V2 and KS-33 only, not Choc V1. They mount on the plate and need a PCB cutout [search, keeb.io]. Gateron sells low-profile plate-mounted stabilisers [page, gateron.com listing]. A 72 mm cap is about 3.8u long [mine]. |
| Twin plungers / guide posts | Two sliding pins or two switches under one cap. | A sliding fit binds when pressed off-centre unless the guide's engaged length is large compared with its width. It has clearance, so it rattles [memory, general engineering rule]. | - |
| Miniature linear rail | A ball-carriage guide. | Cost, mass and height [memory]. | No key product found. |
| Parallel leaf springs (flexure) | Two horizontal leaves. The cap translates perpendicular to them. | See Q3. | **Hammond, US 2,253,782 (filed 1940):** "Each of the keys is supported by a pair of leaf springs". Leaves are "spaced from one another and extending in a generally horizontal direction". The key gets "substantially rectilinear translatory movement", "Excessive tilting or excessive lateral swinging movement of the keys is prevented". Travel is limited by a down-stop and an up-stop. "the force required to depress the keys is very small, and the key stroke is short." No velocity sensing (organ). https://patents.google.com/patent/US2253782 [page]. Also US 4,002,879 "Double column leaf spring push-button switch", with mirror-image leaves guiding a keytop plunger [search]. |
| Magnetic return / Hall sensing | Hall sensing under a spring-return stem (Gateron magnetic switches). Lumatone: "torsion springs", "counterbalanced keycaps", "Non-Contact Hall-Effect Sensor" [search, lumatone.io specs]. | Counterweights and torsion springs suggest Lumatone keys pivot. Not verified [mine]. | - |

### 2. Low-profile switches

| Switch | Travel (total / pre) | Force | Height | Life | Light | Source |
|---|---|---|---|---|---|---|
| Kailh Choc V1 PG1350 | 3.0±0.5 / 1.5±0.5 mm | 20–70 gf actuation depending on variant (Red 45±10) | Not on the page. About 8 mm overall [memory] | 50 M | Not stated | deskthority.net/wiki/Kailh_Choc [page] |
| Kailh Choc V2 PG1353 | 3.2±0.25 mm (silent 2.8) / 1.3±0.3 mm | Red 50±10 gf | Not given. "slightly increased" over V1 | 50 M | Not stated | deskthority.net/wiki/Kailh_PG1353_series [page] |
| Gateron KS-27 | 2.5 +0.5/−0 / 1.5±0.5 mm | Variant-dependent (Blue 65 g actuation, 75 g bottom-out) | 11.75 mm | 50 M | - | Gateron blog [search] |
| Gateron KS-33 (LP 2.0) | 3.0 mm (retailers say 3.0–3.2) / 1.7 mm | 55±15 or 65±15 gf | 12.2 mm | 60 M | - | Gateron blog and Keychron [search] |
| Gateron LP Magnetic Jade (Hall) | 3.5±0.2 mm. Actuation adjustable 0.1–3.3 mm | 30±10 gf initial. 18 mm spring | Not found | Not found | - | Retailers [search]. NuPhy price "$55.95" per set [search] |
| Cherry MX LP Red MX2B-L2NA | 3.2 / 1.2 mm | 30 cN initial, 45 cN actuation, 100 cN final | 11.9 mm per HEXUS [search]. Cherry says only "35 percent lower height" | ">100 million" | Built for SMD RGB LEDs | cherry.de product page [page] |
| Cherry MX ULP | 1.8 / 0.8 mm | 52 cN actuation, 65 cN tactile | 3.5 mm without pins. SMD | 15 M [page, telcontar]. Cherry pages say >50 M [search] | SMD LED through a clear plunger | telcontar [page] |
| Wooting Lekker | 4.0 mm, analogue Hall, full height [memory] | - | Not low profile | - | - | Not read |

Height comparison [mine]: Cherry LP at 11.9 mm plus a 3–4 mm cap gives about 15–16 mm for 3.2 mm of travel. The Xkey (file D) is 16 mm overall for about 3 mm of travel. No product found has 5 mm of travel within 15 mm of height.

### 3. Flexure detail

Formulas for two parallel leaves, each of length L, thickness t and width w (JPE Precision Point [page], ingeniqs.be [page]):
- Stress: σ = 3EtΔx/L². Equivalently, stroke u_x = L²σ/(3Et). Use σ below the fatigue limit for repeated motion and below the yield limit (σ0.2) for static load.
- Drive stiffness: c_x = 2Ewt³/L³. It is linear, so the force rises from zero unless the leaves are pre-bent.
- Parasitic shortening: u_z = (3/5)·u_x²/L. JPE: a double parallel arrangement cancels it, but halves the drive stiffness.
- Axial (support) stiffness: c = 2Ewt/L when undeflected, but 350Ewt³/((175t² + 3u_x²)L) when deflected by u_x. Tilt stiffness is this times r², where r is the distance from the leaves to the rotation axis (about half the leaf spacing).
- Clamp geometry guidance: L₀ = L/6, reinforced ends. Buckling is not covered [page, JPE].

Worked example [mine]. Inputs: stainless spring steel, E ≈ 193 GPa and allowable fatigue stress ≈ 400 MPa [memory]. Δx = 5 mm.

| Leaf | Leaf length L needed | Force at 5 mm (w = 10 mm) | Fore–aft shift (5 mm from flat) | Shift if pre-bent ±2.5 mm |
|---|---|---|---|---|
| t = 0.05 mm | 19 mm | about 0.8 N | 0.8 mm | 0.2 mm |
| t = 0.1 mm | 27 mm | about 1.0 N (≈100 gf) | 0.56 mm | 0.14 mm |
| t = 0.2 mm | 38 mm | about 2.8 N (≈290 gf) | 0.4 mm | 0.1 mm |

Notes on the example [mine]:
- L is a horizontal length along the key, so the leaves do not add to stack height. Stack height is the leaf spacing, plus travel, plus cap, plus base and sensor.
- Axial stiffness when deflected, for t = 0.1 mm, relative to undeflected: about ×0.085 at 2.5 mm and about ×0.023 at 5 mm. Tilt resistance against a press at the cap's end therefore falls by 12–44 times near the bottom of travel.
- Example: 6 mm leaf spacing, 1 N pressed 36 mm off-centre, at full deflection. The cap tilts about 0.012 rad, so its end drops about 0.4 mm more than its centre. On a 52 mm cap (26 mm arm) the tilt is smaller.
- With a cap of about 3 g on 0.2 N/mm, the natural frequency is about 41 Hz. A bare steel leaf has little damping, so it may ring or ping at the stops.

No source read gives fatigue tests on thin key leaves. File D's lead on the Haken Continuum's mechanism was not researched in this run.

### 4. Musical keys that travel straight down

- CME Xkey: no teardown found. The search returned only generic scissor and laptop pages.
- C-Thru AXiS-49 (SOS [page]): "you depress the buttons a few millimetres". Action "basic and quite noisy", "there's no weighting of the buttons", "The velocity sensitivity is really well judged and easy to get the feel of." Hackaday says the AXiS-49 times the interval between two contacts to get velocity [search]. Players describe AXiS-64 keys as "very click-on/click-off" [search].
- Lumatone: Hall sensing. Velocity curves are editable. The only travel description is "long key travel", with no millimetres [search, manual and specs snippets]. Its spec page returned 404.
- Hammond 1940 leaf-spring keys: translatory, short stroke, light force, no velocity [page].
- Patents: no Yamaha, Casio, Roland or Kawai patent for a non-pivoting velocity-sensing key was found in one extended search.

### 5. Travel and height preferences

- Keyboards with 0.5–2.0 mm travel showed small differences in exposures, but the shortest-travel ones "tended to be the least preferred" [search, CDC/NIOSH studies].
- A 0.55 mm dome keyboard increased force and discomfort. Authors: "key travel alone does not predict typing force" [search].
- Radwin & Jeng (1997): switches with "adequate over travel might enable operators to exert less force" [search]. The PDF returned 404.
- Piano 12.5 mm black-key height and 10 mm dip: **not verified**. No reliable source was found.
- Rule [mine]: clearance left when a neighbouring key is fully down = height difference − travel. For the back row raised 8–10 mm: 5 mm travel leaves 3–5 mm. 6 mm travel leaves 2–4 mm.
- No data found for the shallower keyboards in question 5 (Xkey, mini keys, melodicas, accordions).

### Not found
- Official Kailh, Gateron or Cherry datasheet PDFs. The Cherry PDFs returned 404, so heights for Choc V1/V2, KS-33 and LP Magnetic Jade come from secondary sources or are missing.
- Low-profile Hall or optical switches from Kailh, TTC, Outemu or Raesha.
- Not researched in this run: OP-1 field, OP-XY and EP-133 mechanisms (file D covers them), Roland V-Accordion, Striso (search returned nothing on it), Dualo, HexBoard.
- Not found:
  - an Xkey teardown.
  - Lumatone's guide geometry.
  - the Haken mechanism.
  - modern products with flexure-suspended keys.
  - piano key-height standards.
  - the full Radwin & Jeng paper.
  - the EPFL and MIT flexure pages (404).
- Nothing was refused by a site's fetch policy.

### Strongest evidence against the working assumption
1. "No rattle": true in principle, since there are no sliding joints. But a steel leaf barely damps itself, so ringing and click at the stops are likely. At about 41 Hz in the example [mine]. Hammond needed both up- and down-stops and limits on tilt "which will not damage the leaf springs" [page].
2. "Level": the cap moves along an arc. Over 5 mm it shifts 0.4–0.8 mm fore and aft [mine, using u_z = 0.6u²/L]. The leaves' resistance to tilt collapses 12–44 times as they deflect, so end presses tilt the cap most at the bottom of travel, where velocity and aftertouch are sensed.
3. **"Identical feel whatever the cap length":**
   - Spring rate does not depend on cap length, but cap mass, resonance and the off-centre moment arm (26 mm vs 36 mm) do.
   - The two rows differ in tilt and ring unless they are compensated.
   - The force is linear from zero with no preload. It is a spring, not a "weighted" feel.
4. **"5 mm in 15 mm":**
   - The leaf length needed (about 19–38 mm) fits under a 52–72 mm cap.
   - Height is set by leaf spacing, which tilt stiffness wants large (it grows with spacing squared), plus 5 mm travel, cap, sensor and base. My estimate is about 16–17 mm with 6 mm spacing [mine].
   - No product found reaches 5 mm of travel within 15 mm of height. The nearest are Cherry LP, about 15–16 mm with cap for 3.2 mm of travel, and the Xkey, 16 mm overall for about 3 mm.
5. Fatigue: stress concentrates at the clamps, and the ideal-clamp formula understates it (JPE gives special clamp geometry). Drumming use could pass 10⁷ cycles per key [mine]. No fatigue data was found for thin leaves under keys.