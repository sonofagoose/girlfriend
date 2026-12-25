# Keybed and making: what the keys cost, and what it costs to make, test, certify, pack and ship

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-19. Read suppliers', distributors', test houses' and makers' pages through a summarising page reader; check a figure at its source before relying on it. Marks: [page] fetched page, with URL; [search] seen only in a search result; [mine] my own arithmetic or reading; [memory] my own unverified recall. "(estimate)" marks a price no page gave me, with what it rests on. Quantities: 1,000 instruments means 32,000 of each per-key part; 10,000 instruments means 320,000. All prices US dollars. Date read for every page: 2026-12-19.*

**Most important finding.** Per piece, the proposed keybed is cheap: about $0.92 a key at 1,000 instruments and $0.41 at 10,000, so about $30 and $13 a keybed before sensing electronics and before D-044 and D-045 [mine, from the estimates below]. What is dear is the tooling: about $90,000 to $175,000 of moulds, dies and fixtures for the base keybed (estimate), which is $90 to $175 an instrument at 1,000 and $9 to $18 at 10,000. At 1,000 units tooling, not parts, sets the keybed's cost. D-045's latch is the dearest single item: latching solenoids would cost more than the rest of the keybed together.

## 1. The keybed as proposed

**Verdict.** About $30 a keybed in parts and hand assembly at 1,000, $13 at 10,000 (estimate), plus about $9 to $4 for D-044's discs and $11 to $38 for D-045's latches. The real cost is roughly $100,000 to $240,000 of one-time tooling, and the coil sensing chips, which may cost as much as all the mechanical parts.

Almost nothing here has a published price at these quantities. Each figure rests on the pages in the working notes at the end and on ordinary rules of thumb for moulding and stamping; treat every line as an estimate to be replaced by quotes.

### Parts per key

| Item | Per key at 32,000 (1k instruments) | Per key at 320,000 (10k) | Number per instrument | One-time tooling | Source |
|---|---|---|---|---|---|
| Cap, smoked polycarbonate, about 3 to 5 g, one family mould for 8 shapes | $0.12 | $0.05 | 32 | $25k to $40k single-shot steel family mould | (estimate): mould range from the 2026-12-18 report (simple moulds $3k to $6k, multi-cavity steel $100k+, [page] https://formlabs.com/blog/injection-molding-cost/ and https://hlhrapid.com/blog/injection-molding-cost/ as cited there); part price from resin ~ $3 to $4/kg and a 20 to 30 s cycle [mine] |
| Light line: paint and laser-etch (as backlit laptop and gaming keycaps) | $0.10 | $0.06 | 32 | fixtures about $2k to $5k | (estimate): no tooling, two process steps |
| Light line: two-shot moulding instead (clear PC under smoked PC) | +$0.05 over single shot | +$0.03 | 32 | mould about $60k to $100k in place of the $25k to $40k | (estimate): two-shot is the high-volume route; overmoulding for a few thousand [page] https://rilong-mold.com/?p=7703 (no figures given there) |
| Light line: clear insert pressed into a slot | $0.04 (part and press-in) | $0.02 | 32 | insert mould $8k to $15k | (estimate) |
| Light guide under the cap (clear PC or PMMA, could be one strip per row) | $0.05 | $0.02 | 32 (or 4 strips) | $10k to $15k | (estimate) |
| RGB LED, addressable, 2020 size | $0.05 | $0.03 | 32 | none | (estimate) [memory]: LCSC prices for small addressable LEDs in reels |
| Carrier, stamped mild steel, 10 g, zinc-plated | $0.15 | $0.06 | 32 | progressive die $25k to $60k (medium: forming, 8 to 14 stations) | die range [page] https://www.abismould.com/info/how-much-does-a-progressive-stamping-die-cost-103374224.html ; steel about 1 c per part [mine]; part price (estimate) |
| Arms, stamped spring steel with flexure hinges, heat-treated | $0.12 each | $0.04 each | 64 | $20k to $40k | die range [page] same; part price (estimate). Fatigue-rated spring steel and heat treatment cost more than mild steel |
| Preload spring (coiled music wire, or a leaf on the arm) | $0.05 | $0.02 | 32 | none (CNC coiler) | (estimate); keyboard-switch springs are a commodity |
| Magnets, N52 disc 3 x 1 mm, Ni-Cu-Ni | $0.025 each (retail, 60,000 bought as 100 packs of 600) | $0.015 each (estimate, factory direct) | 64 | none | [page] https://totalelement.com/products/3mm-x-1mm-neodymium-rare-earth-small-craft-magnets-n52-600-pack : $23.49 per 600 for one pack, $15.27 per 600 at 100 packs |
| Pads: top stop, bottom stop, soft floor (Poron or silicone, kiss-cut) | $0.013 each | $0.007 each | 96 | steel-rule dies $300 to $1,000 | (estimate) |
| Hand assembly on a fixture, 11 parts a key at about 4 s each | $0.07 | $0.04 | 32 | fixtures $10k to $20k | [mine]: 44 s a key, 23 min a keybed, at $6 an hour loaded in China (estimate); halved at 10k with presses for magnets and arms supplied in strips |
| **Base keybed (D-004, D-010, D-011)** | **$0.92 a key** | **$0.41 a key** | | **about $90k to $175k** | [mine] |
| **Per keybed** | **$29.50** | **$13.00** | | | [mine] |

### Sensing (D-011): the item the mechanical count leaves out

The coils are free copper in the board, but each needs a reader. A dedicated inductance-to-digital chip (for example TI's LDC1614, four channels) costs a few dollars [memory], so eight of them would be about $25 to $40 a keybed, more than all the mechanical parts. Whether one of them can read four coils at 8,000 times a second each is doubtful [memory: the part's per-channel rate is lower]. The cheap route is to ring each coil as an LC tank from the processor's own timers through analogue switches, about $2 to $5 a keybed (estimate), but that is custom engineering. This belongs with the electronics report; it is flagged here because it decides whether D-011 is cheaper or dearer than Hall sensors.

### D-044, the spinning disc under each key

| Item | Per key at 32,000 | Per key at 320,000 | Number | One-time tooling | Source |
|---|---|---|---|---|---|
| Steel disc 18 x 3 mm, 6 g (fine-blanked, or sliced from bar) | $0.12 | $0.05 | 32 | $10k to $25k | (estimate) |
| Moulded hub | $0.03 | $0.01 | 32 | $8k to $15k | (estimate) |
| Moulded helical cam (needs an unscrewing or split-core mould) | $0.05 | $0.02 | 32 | $15k to $30k | (estimate) |
| Felt end stops for the half turn | $0.01 each | $0.005 each | 64 | small | (estimate) |
| Pivot pin | $0.02 | $0.01 | 32 | none | (estimate) |
| Extra assembly, about 5 parts at 4 s | $0.03 | $0.015 | 32 | jig | [mine] |
| **Total** | **$0.27 a key, $8.60 a keybed** | **$0.12 a key, $3.70 a keybed** | | **about $35k to $70k** | [mine] |

### D-045, the latch that frees the disc

| Route | Per key at 32,000 | Per key at 320,000 | Per keybed (1k / 10k) | Source |
|---|---|---|---|---|
| Latching solenoid (single coil, bistable, 3 to 5 mm stroke, 500 gf hold) plus an H-bridge channel to reverse it | $1.00 + $0.20 | $0.60 + $0.15 | $38 / $24 | Weilong WL0837: bistable, 3 to 5 mm stroke, 500 gf hold, 300 gf push, MOQ 1,000, no price shown [page] https://www.directindustry.com/prod/weilong-intelligent-technology-dongguan-co-ltd/product-4620622-2851587.html ; price (estimate) from small DC solenoids in that market. Size also unknown: it may not fit 14 mm |
| Shape-memory wire flipping a moulded toggle: two short wires (set, clear), crimps, a toggle, two small transistors | $0.35 | $0.20 | $11 / $6.40 | Flexinol 0.008 in. HT: $19.81 per 5 m on sale, about $4 a metre retail, rated for "tens of millions of cycles" within its guidelines [page] https://www.robotshop.com/products/dynalloy-flexinol-008-ht-actuator-wire ; 25 mm a wire [mine]; bulk price (estimate). Toggle mould $8k to $15k (estimate) |
| One switch for the whole keybed (if Q-17 says a beat always has the keys to itself): one motor or solenoid moving a slider under all 32 discs | — | — | $2 to $4 | (estimate) |

### Assembly count

Base key: cap, light guide, carrier, two arms, spring, two magnets, three pads: 11 hand-placed parts (the LED is placed by machine). With D-044: 16. With D-045 by shape-memory wire: about 20. At 4 s a part that is 23, 34 and 43 minutes a keybed by hand [mine]. A fixture that loads a whole row at a time, and arms supplied on a carrier strip, could halve it (estimate).

### Totals

| Keybed build | Per keybed, 1k | Per keybed, 10k | Tooling |
|---|---|---|---|
| Base (D-004, D-010, D-011), mechanics only | $29.50 | $13.00 | $90k to $175k |
| + LC sensing on the processor (estimate) | +$2 to $5 | +$2 to $4 | engineering |
| + D-044 discs | +$8.60 | +$3.70 | +$35k to $70k |
| + D-045 by shape-memory wire | +$11.20 | +$6.40 | +$10k to $20k |
| + D-045 by latching solenoids instead | +$38 | +$24 | small |
| **Everything proposed, wire latch** | **about $52 to $55** | **about $25 to $28** | **about $135k to $265k** |
| Tooling per instrument | $135 to $265 | $14 to $27 | [mine] |

## 2. The same job from gaming-keyboard parts

**Verdict.** About $26 a keybed at 1,000 and $15 at 10,000 (estimate): the same money per piece as section 1, but with perhaps a quarter of the tooling (only the caps and a plate), proven 8,000-a-second sensing and a 100-million-press rating. It gives up D-004's "nothing slides": a switch is a sliding stem, and a 50 mm cap on one stem needs a wire stabiliser, which is where gaming keyboards rattle.

### What is on sale

| Part | Travel | Force | Life | Height | Price read | Source |
|---|---|---|---|---|---|---|
| Gateron Magnetic Jade HE low-profile (Hall) | 3.5 mm | 30 gf initial; actuation 0.1 to 3.3 mm; rapid trigger 0.01 mm | 100 million | not given | $8.00 a pack (pack size unclear, a "10" option shown), so about $0.80 a switch retail | [page] https://www.thockking.com/products/gateron-magnetic-jade-he-low-profile-lp-switches |
| Wooting Lekker L60 V2 (Hall, full height) | 4 mm | 40 gf start, 60 gf end | not given | not given | price not shown; packs of 20, 70, 90 | [page] https://wooting.io/product/lekker-switch-l60-v2 |
| Kailh Choc V2 (ordinary low-profile) | 2.8 mm | 35 to 45 gf; pre-travel 1.3 to 1.6 mm | not given | not given | — | [page] https://blog.keeb.io/kailh-choc-v2-switch-comparison/ |
| Kailh Choc V1 red, CPG135001D01 | 1.5 mm to contact | 50 gf ± 10 | 70 million | not given | $0.6488 single-piece at LCSC (no ladder readable) | [page] https://lcsc.com/product-detail/Tactile-Switches_Kailh-CPG135001D01_C400229.html |
| Kailh Choc magnetic, Gateron KS-20/KS-27/KS-33, TTC, Outemu, Wuque | — | — | — | — | not read (budget) | — |
| Linear Hall sensor, Honeywell SS49E, TO-92S | — | — | — | — | from $0.2548 at LCSC (no ladder readable) | [page] https://www.lcsc.com/product-detail/C85697.html |
| Chinese SOT-23 Hall parts | — | — | — | — | from $0.0468 at LCSC, but the part read (Hallwee HAL204SO) is a Hall switch, not a linear sensor | [page] https://lcsc.com/product-detail/Linear-Hall-Sensors_Hallwee-HAL204SO_C7420959.html |

**Thinnest complete keyboard read.** NuPhy Air75 HE: 12.8 mm at the front, 18.4 mm at the back, 702 g, Gateron low-profile Magnetic Jade switches, 8,000 Hz polling and 8,000 Hz board scan, plate-mounted stabilisers, $129.95 retail [page] https://nuphy.com/collections/vendors/products/nuphy-air75-he-magnetic-switch-gaming-keyboard . So a whole Hall keyboard, case and caps included, is thinner at the front than the instrument's 14 mm. Keychron and Wooting thicknesses not read.

**Stabilised long keys.** Rattle comes from loose or unlubricated plate-mounted housings; tick from the wire striking the housing. The cures are handwork: lubricating housing, stem and wire ends, bending the wire till the tick stops, and padding under the stem feet [page] https://keebsforall.com/de-de/blog/stabilizer-mods-guide . In a factory that means lubricated stabilisers as bought plus a listening check (estimate). Here 19 white caps, each 21 mm wide and 50 mm long and L- or T-shaped, would each need one; the 13 black caps would not [mine].

### Per key and per keybed

| Item | Per key at 32,000 | Per key at 320,000 | Number per instrument | Tooling | Source |
|---|---|---|---|---|---|
| Low-profile Hall switch, OEM | $0.35 | $0.22 | 32 | none | (estimate): retail about $0.80 [page above]; OEM taken as a third to a half of retail |
| Linear Hall sensor, SMD | $0.10 | $0.06 | 32 | none | (estimate) below the SS49E's $0.25 [page above] |
| Stabiliser, plate-mount, lubricated (19 of 32 keys) | $0.04 averaged | $0.025 averaged | 19 | none | (estimate) |
| Cap with light line (as section 1) | $0.22 | $0.11 | 32 | $25k to $40k | (estimate) |
| LED, shining through the switch's clear housing | $0.05 | $0.03 | 32 | none | (estimate) |
| Steel plate share | $0.03 | $0.015 | 1 plate | $3k to $8k die, or laser-cut | (estimate) |
| Assembly (switches and stabilisers into the plate) | $0.03 | $0.015 | 32 | jig | [mine] |
| **Total** | **$0.82 a key, $26 a keybed** | **$0.48 a key, $15 a keybed** | | **about $30k to $50k** | [mine] |

**Against section 1** [mine]: per piece, a tie ($26 against $30 at 1,000; $15 against $13 at 10,000). In tooling, the gaming route needs perhaps $30k to $50k against $90k to $175k, which at 1,000 instruments is about $100 an instrument saved. What it loses: level travel by a flexure (a switch guides by a sliding stem, and stabilisers can rattle), the magnetic click two thirds down (a custom tactile spring or magnet would need a switch maker's custom run), the 50 g preload (Gateron's is 30 gf; switch makers sell custom springs), 4 mm travel (3.5 mm), and D-011's immunity to stray magnetic fields. D-044's disc and D-045's latch would not fit under a switch without a custom switch. A middle route worth a proposal: keep D-004's flexure and the custom caps, and read each carrier with the gaming world's cheap Hall sensor and a small magnet, accepting stray-field risk; or ask a switch maker (Gateron and Kailh both build custom switches for keyboard brands [memory]) for a 4 mm, 50 g, magnetically clicked Hall switch.

## 3. The ordinary route: a synth-action keybed

**Verdict.** Moulded pivoting keys on rubber contact strips are the cheapest keybed that exists, but no maker publishes OEM prices, and the instrument's 21 mm pitch, 50 mm keys and raised second row are a custom size, so it would need its own key moulds anyway. And a pivoted 50 mm key is uneven (D-044's own finding).

| Item | Price read | Per key | Per keybed of 32 | Source |
|---|---|---|---|---|
| Fatar 61TP/9, unweighted synth action, with velocity contacts, through Doepfer | €180 incl. 19% VAT | €2.48 ex VAT, about $2.70 at $1.09 to the euro (rate assumed, [memory]) | about $86 at a reseller's single-unit price | 2026-12-18 report, [page] https://doepfer.de/preise.htm as cited there |
| Fatar 88TP/40GH hammer action | €750 incl. VAT | €7.16 ex VAT | — | same |
| M-Audio Keystation Mini 32 MK3, a whole 32-key velocity controller | $59.00 retail | — | the keybed inside is a part of that; perhaps $5 to $10 to its maker (estimate) | [page] https://www.perfectcircuit.com/m-audio-keystation-mini-32-mk3.html |
| Chinese mini or slim keybed with rubber contacts, at volume | not found | about $0.15 to $0.30 (estimate) | $5 to $10 (estimate) | Alibaba's comparison page answered 404; no supplier price read |
| Tooling for a custom key size | — | — | key moulds about $50k to $100k+ | a Nektar-affiliated forum poster: "The molds we use for Nektar keyboards cost >$100k to tool" (2026-12-18 report, [search] there) |

No published keybed cost for the MPK mini, MiniLab, KeyStep, microKEY or Reface was found. **Xkey**: one search found no teardown or account of its mechanism; it remains unread.

## 4. Boards and assembly

**Verdict.** Three boards bare and assembled come to roughly $13 to $20 an instrument at 1,000 and $10 to $14 at 10,000 (estimate on board price, page on assembly price). Final assembly and test of about an hour costs about $6 to $8 in China, $15 to $22 in Eastern Europe and $35 to $55 in the United States (estimate).

### Bare boards

No volume price for 4- or 6-layer boards could be read: the calculators are scripts, and AllPCB's page gives only "$10 to $20 per unit for small quantities" with "20 to 50%" off in bulk, no board size [page] https://www.allpcb.com/blog/pcb-ordering/pcb-cost-per-unit.html .

| Board | Area | Layers | Per board, 1k | Per board, 10k | Source |
|---|---|---|---|---|---|
| Keys (coils need at least 4 layers) | 266 cm² | 4 | $5 to $8 | $3.50 to $5 | (estimate): about 1.5 to 3 c per cm² for 4-layer in volume China |
| Hood (knobs, lights) | 120 cm² | 2 to 4 | $1.50 to $3 | $1 to $2 | (estimate) |
| Main (processor module, audio) | 60 cm² | 6 | $2.50 to $4 | $1.80 to $3 | (estimate): about 4 to 6 c per cm² for 6-layer |
| **Bare boards** | | | **$9 to $15** | **$6 to $10** | [mine] |

### Assembly of the boards (JLCPCB's published list, standard PCBA)

Setup $25.56 a side ($51.12 both sides) per design per order; stencil $8.21 / $16.42; SMT $0.0016 a joint up to 50,000 joints, $0.0013 to 100,000, $0.0012 to 1,000,000; extended-part feeder $1.53 each; a minimum of $0.48 SMT per board; manual soldering $0.012 to $0.0164 a joint; SMT fixtures $164.18 for 500 to 100,000 boards [page] https://jlcpcb.com/help/article/pcb-assembly-price .

Joints per instrument [mine]: 250 LEDs at 4 pads = 1,000; 40 sensors at 3 to 4 = 150; about 300 passives at 2 = 600; about 30 chips = 600; module and connectors about 150. About 2,500 SMT joints, plus about 40 hand-soldered (jacks, pots).

| Item | Per instrument, 1k | Per instrument, 10k | Source |
|---|---|---|---|
| SMT joints, 2,500 | $3.00 (at $0.0012) | $3.00 at the list price; perhaps $1.50 to $2 negotiated (estimate) | [page] above, [mine] |
| Hand soldering, 40 joints | $0.50 to $0.65 | $0.48 | [page] above |
| Setup, stencils, feeders (one-time per order, 3 designs, about 60 extended parts) | about $0.25 | under $0.05 | [page] above, [mine] |
| **Board assembly** | **about $4** | **about $2 to $3.50** | |
| **Boards bare and assembled (parts on them not included)** | **$13 to $19** | **$8 to $14** | [mine] |

### Final assembly, test and fixtures

About 60 moving parts beyond the keybed (knobs, wheel, latches, screen, battery, cases): about 25 to 35 minutes, plus the keybed's 23 to 43 minutes (section 1), plus about 5 minutes of functional test: about 55 to 85 minutes in all at 1,000; perhaps 35 to 50 at 10,000 with fixtures (estimate).

| Where | Loaded labour rate (estimate) | 1 hour of work | Basis |
|---|---|---|---|
| China (Shenzhen, Dongguan) | $5 to $7 an hour | $5 to $7 | [memory]: factory wages about CNY 6,000 to 8,000 a month plus overheads |
| Eastern Europe (Poland, Czechia) | $12 to $18 | $12 to $18 | [memory] |
| United States | $30 to $45 | $30 to $45 | [memory] |

Test fixtures (estimate): a bed-of-nails tester per board $3k to $8k each, so $10k to $25k for three; an end-of-line rig that presses every key with a calibrated actuator and checks velocity and pressure $10k to $30k; JLCPCB's own SMT fixtures $164 per design [page].

## 5. Everything after the parts

**Verdict.** At 1,000 units these one-time and per-shipment costs add about $25 to $55 an instrument; at 10,000 about $8 to $15, plus duty, which into the United States from China is now about 25% of the factory price. Certification is cheap if the battery pack comes already certified; a custom pack adds $11k to $17k.

### Packaging (estimate throughout; no box maker's page read)

| Item | Per unit, 1k | Per unit, 10k | Tooling |
|---|---|---|---|
| Printed rigid box with lid (a "classy" two-piece or magnetic box) | $3 to $6 | $1.50 to $3 | print plates, cutting die $300 to $800 |
| Moulded pulp insert | $0.40 to $0.80 | $0.25 to $0.50 | pulp mould $2k to $5k |
| Or EVA/foam insert | $0.60 to $1.20 | $0.40 to $0.70 | cutting die |
| USB-C cable, 1 m, braided | $0.60 to $1.20 | $0.40 to $0.80 | none |
| Printed card | $0.05 to $0.15 | $0.03 to $0.08 | none |
| Shipping carton share | $0.30 | $0.20 | none |
| **Pack** | **$4.50 to $8.50** | **$2.50 to $4.50** | |

### Compliance (one-time)

| Test | Price | Source |
|---|---|---|
| FCC Part 15B, verification or SDoC (no transmitter) | $1,900 to $5,000 | [page] https://compliancetesting.com/fcc-certification-faqs/fcc-certification-cost/ |
| Whole product with no custom radio and a pre-certified module and battery pack | about $3,000 to $8,000 | [page] https://predictabledesigns.com/certification-costs-what-it-really-takes/ |
| CE: EMC (EN 55032/55035) and safety (EN 62368-1) | $3,000 to $8,000 (estimate); cheaper booked with the FCC session (same page as FCC) | (estimate) |
| UKCA (mostly the same reports) | $500 to $1,500 (estimate) | (estimate) |
| RoHS (supplier declarations, some XRF) | $500 to $2,000 (estimate) | (estimate) |
| UN/DOT 38.3, custom pack | $5,000 to $7,000, 16 packs, 4 to 6 weeks | [page] https://www.epectec.com/batteries/battery-pack-certifications.html |
| IEC 62133 with CB certificate, custom pack | $6,000 to $10,000 | same |
| UL 2054 (only if a US retailer demands it) | $15,000 to $20,000 | same |
| **Total, bought-in certified pack** | **about $8k to $15k** (estimate) | |
| **Total, custom pack** | **about $19k to $32k** (estimate) | |

### Freight (Freightos, week of 2026-12-16)

Asia to US West Coast $2,145 per 40 ft container; US East Coast $3,364; Asia to Europe $2,742. Air: China to US about $6.25 a kg; China to Europe $3.52 [page] https://container-news.com/freightos-weekly-update-ocean-rates-tick-up-to-close-the-year-as-air-peak-fades .

Assumed packed unit: 320 x 220 x 80 mm, 1.4 kg (estimate: the spec gives no weight). About 9,000 boxed units fill a 40 ft container [mine].

| Route | Per unit, 1k | Per unit, 10k | Basis |
|---|---|---|---|
| Sea to US West Coast | $2.50 to $3.50 (part-container plus fixed port, broker and drayage fees about $1,500 to $2,500, estimate) | $0.40 to $0.60 | [page] rate, [mine] |
| Sea to Europe | $2.50 to $3.50 | $0.40 to $0.60 | same |
| Air to US | about $9 to $10 (1.4 kg x $6.25 plus fees) | same | [mine] |
| Air to Europe | about $5 to $6 | same | [mine] |

### Duty

- **United States, from China.** A Korg microKEY Air 25 (HTS 9207.10.00.60) from China carries 25.4% in all: 12.5% under 9903.05.31, 7.5% under 9903.88.15, and an unitemised 5.4%, probably the ordinary rate (CBP data of 2026-11-09) [page] https://tariffs.wove.com/us/tariff/9207.10.00.60/korg-microkey-air-25-bluetooth-keyboard/from/CN .
- **Background.** NAMM (2026-07-24): the Supreme Court struck down the IEEPA tariffs in February 2026; a 10% Section 122 stopgap followed; from 2026-07-24 a Section 301 tariff applies of 12.5% for China and Vietnam, 10% for Mexico and 10% net of the ordinary rate for the EU, with China's older Section 301 duties of 7.5 to 25% on chapter 92 on top [page] https://www.namm.org/sites/default/files/2026-07/July%2024%20Tariff%20Webinar.pdf .
- **So** [mine]: China about 25%; Vietnam about 18% (12.5% plus the 5.4% ordinary rate, if they stack); Mexico about 10% to 15%; EU about 10%. Duty is charged on the factory value, so on a $120 factory price China costs about $30 a unit against $12 from the EU. Ask a customs broker before relying on this; NAMM had asked for musical instruments to be exempted, outcome not reported.
- **Into Europe** from China: a small ordinary duty, about 3% for 9207 [memory], plus VAT that the buyer pays.

### Fees and allowances

- Crowdfunding: Kickstarter takes 5% plus payment processing of about 3% plus 20 c a pledge [memory]. A web shop pays about 2.9% plus 30 c a card payment [memory].
- Scrap in the build: allow 3 to 5% at 1,000, 2 to 3% at 10,000 (estimate).
- Returns and warranty: allow 3 to 5% of units or about 3% of revenue (estimate).

## 6. From parts cost to price

**Verdict.** Small makers end up at about 2.5 times landed cost when they sell direct and about 4 times when a dealer stands between: a $150 parts list lands near $200 and sells near $500 direct or $800 through dealers. At 1,000 units, tooling and certification add about $170 an instrument on top, which no reasonable price recovers; at 10,000 they add about $17.

### Ratios found

No maker on the list (Teenage Engineering, Critter and Guitari, Bastl, Dirtywave, Synthstrom, Polyend, Electrosmith) publishes one that I could read. Hackaday's "Your BOM is not your COGS" gives no ratio itself; its readers suggest 2 times cost for a hobby business, COGS times 3, "BOM x 10", and doubling at each step ($10 landed, $20 to the retailer, $40 to the customer) [page] https://hackaday.com/2018/12/06/your-bom-is-not-your-cogs . Anecdotal.

### Rivals' prices

| Instrument | Price | Source |
|---|---|---|
| Telepathic Instruments Orchid | $649 | [page] https://www.gearnews.com/rise-of-the-chord-synths/ |
| Pocket Audio HiChord | $320 | same |
| AlphaTheta Chordcat | $279 | same |
| Minichord | $169 | same |
| Suzuki Omnichord OM-108 | $729 to $789 | same |
| Ableton Move | $449 at launch [memory]; Ableton's shop page shows no price (out of stock) | [page] https://ableton.com/shop/move/ |
| Teenage Engineering EP-133 K.O. II | $299 [memory] | not read |
| Teenage Engineering OP-1 field | $1,999 [memory] | not read |
| Polyend Synth | about $799 [memory, least sure] | not read |
| M-Audio Keystation Mini 32 MK3 | $59 | [page] above |

### Retail implied [mine]

Assumptions: factory price = parts + labour and test ($15 at 1k, $8 at 10k) + pack ($5, $2.50); landed = factory price + sea freight ($3, $0.50) + US duty from China at 25.4% of factory price. One-time costs per unit: tooling about $150k plus certification $15k plus fixtures about $25k, about $170 at 1k and $17 at 10k (estimate).

| Parts cost | Quantity | Landed per unit | Retail direct (x2.5 landed) | Retail through dealers (x4 landed) | One-time costs per unit |
|---|---|---|---|---|---|
| $100 | 1,000 | $153 | $384 | $614 | +$170 |
| $150 | 1,000 | $216 | $540 | $865 | +$170 |
| $200 | 1,000 | $279 | $697 | $1,116 | +$170 |
| $100 | 10,000 | $139 | $348 | $556 | +$17 |
| $150 | 10,000 | $202 | $504 | $807 | +$17 |
| $200 | 10,000 | $264 | $661 | $1,058 | +$17 |

Reading [mine]: the Orchid's $649 sits where a $150 to $200 parts list sold direct, or a $100 parts list through dealers, would put it. At 1,000 units the one-time $170 has to come out of the margin; selling direct at 2.5 times leaves about $320 gross on $540 at $150 parts, so tooling eats about half of it. Assembled outside China, duty drops by about $10 to $20 a unit, but labour rises by $10 to $45.

## What I could not read or find, and what I am least sure of

- **Not found or not read:** any OEM price for moulded caps, stampings, springs, pads, discs, latching solenoids or keybeds at these quantities (every such line is an estimate); price ladders at LCSC (the page reader showed only starting prices); Gateron KS-20/KS-27/KS-33, Kailh magnetic Choc, TTC, Outemu and Wuque switches; Keychron and Wooting keyboard thicknesses; stabiliser OEM prices; any teardown of CME's Xkey; any published keybed cost inside the MPK mini, MiniLab, KeyStep, microKEY or Reface; Chinese keybed makers' prices (Alibaba answered 404); bare-board volume prices (calculators are scripts); box makers' prices; CE, UKCA and RoHS test-house prices; makers' own retail-to-cost ratios.
- **Least sure of:** the tooling totals (they swing the 1,000-unit answer most, and are built from ranges, not quotes); whether a latching solenoid of the right force fits under a 14 mm-tall key at all; the inductive-sensing reader's cost and rate; the US duty stack (whether the older 7.5% Section 301 line and the new 12.5% stack for this product's HTS line, and whether NAMM's exemption request succeeded); the loaded labour rates; Polyend Synth's and OP-1 field's current prices; the packed weight (assumed 1.4 kg).
- **Arithmetic** marked [mine] is mine and unchecked by anyone else.

---
## Working notes (raw findings, kept as read)

- Gateron Magnetic Jade HE low-profile: $8.00 for a pack (pack size unclear, "10" option shown); 3.5 mm travel; 30 gf initial; actuation 0.1 to 3.3 mm; rapid trigger 0.01 mm; 100 million presses rated. [page] https://www.thockking.com/products/gateron-magnetic-jade-he-low-profile-lp-switches (read 2026-12-19)
- NuPhy Air75 HE: 12.8 mm front, 18.4 mm back; 702 g; Gateron low-profile Magnetic Jade; 8,000 Hz polling and scan; plate-mounted stabilisers; $129.95 retail. [page] https://nuphy.com/collections/vendors/products/nuphy-air75-he-magnetic-switch-gaming-keyboard (read 2026-12-19)
- Kailh Choc V2 family: 2.8 mm total travel, 35 to 45 gf actuation, pre-travel 1.3 to 1.6 mm. [page] https://blog.keeb.io/kailh-choc-v2-switch-comparison/
- Kailh CPG135001D01 (Choc V1, red): LCSC from $0.6488 (one-piece price, no ladder shown), 50 gf, 70 million cycles. [page] https://lcsc.com/product-detail/Tactile-Switches_Kailh-CPG135001D01_C400229.html
- Wooting Lekker L60 V2: 4 mm travel, 40 gf start, 60 gf end; packs of 20/70/90; price not shown on page. [page] https://wooting.io/product/lekker-switch-l60-v2
- Hall sensors at LCSC: Honeywell SS49E linear, TO-92S, from $0.2548 [page] https://www.lcsc.com/product-detail/C85697.html ; Hallwee HAL204SO SOT-23, from $0.0468 (but it is a Hall SWITCH, not linear) [page] https://lcsc.com/product-detail/Linear-Hall-Sensors_Hallwee-HAL204SO_C7420959.html . Ladders not readable through the page reader.
- Stabiliser rattle: from loose/unlubricated housings and the wire striking the housing; cured by lube (Krytox 205g0 or dielectric grease), bending the wire till the tick stops, padding under the stem feet. [page] https://keebsforall.com/de-de/blog/stabilizer-mods-guide
- Magnets 3 x 1 mm N52 Ni-Cu-Ni: $23.49 per 600 (3.9 c each) retail; $15.27 per 600 at 100 packs (2.5 c each) [page] https://totalelement.com/products/3mm-x-1mm-neodymium-rare-earth-small-craft-magnets-n52-600-pack
- Flexinol 0.008" HT: $19.81 (sale) per 5 m, i.e. about $4 per metre retail [page] https://www.robotshop.com/products/dynalloy-flexinol-008-ht-actuator-wire
- Weilong WL0837 bistable latching solenoid: 3 to 5 mm stroke, 500 gf hold, 300 gf push, 3.6 to 24 V; MOQ 1,000; no price shown. [page] https://www.directindustry.com/prod/weilong-intelligent-technology-dongguan-co-ltd/product-4620622-2851587.html
- Progressive dies: simple (4 to 6 stations, mild steel) $10k to $25k; medium (8 to 14 stations, forming) $25k to $60k; complex over $60k; typical for six-figure annual volumes $15k to $50k. A bracket about $0.50 stamped vs $5 laser-cut; "sub-penny" above 500,000 a year. [page] https://www.abismould.com/info/how-much-does-a-progressive-stamping-die-cost-103374224.html
- Two-shot vs overmould: no figures on page; two-shot for high volume, overmould for a few thousand. [page] https://rilong-mold.com/?p=7703
- Xkey teardown: none found in one search. [search]
- M-Audio Keystation Mini 32 MK3: $59.00 retail, 32 velocity-sensitive mini keys. [page] https://www.perfectcircuit.com/m-audio-keystation-mini-32-mk3.html
- JLCPCB assembly price list (read 2026-12-19, stored copy 2026-12-18): standard PCBA setup $25.56 single side / $51.12 double; stencil $8.21 / $16.42; SMT $0.0016 per joint to 50k, $0.0013 to 100k, $0.0012 to 1M; extended part feeder $1.53; per-board minimum $0.48 SMT (single-board surcharge); manual $0.012 to $0.0164 per joint; fixtures $164.18 for 500 to 100,000 boards. [page] https://jlcpcb.com/help/article/pcb-assembly-price
- Bare 4-layer board: $10 to $20 a unit for small quantities, bulk 20 to 50% less; no volume figure. [page] https://www.allpcb.com/blog/pcb-ordering/pcb-cost-per-unit.html
- Certification, no custom radio, pre-certified battery: about $3,000 to $8,000 total. [page] https://predictabledesigns.com/certification-costs-what-it-really-takes/
- FCC verification/SDoC (no transmitter): $1,900 to $5,000. [page] https://compliancetesting.com/fcc-certification-faqs/fcc-certification-cost/
- Battery pack: UN/DOT 38.3 $5,000 to $7,000 (16 packs, 4 to 6 weeks); IEC with CB $6,000 to $10,000; UL incl. UL 2054 $15,000 to $20,000. [page] https://www.epectec.com/batteries/battery-pack-certifications.html
- US duty, Korg microKEY Air 25 (HTS 9207.10.00.60) from China: total 25.4% = 9903.05.31 12.5% + 9903.88.15 7.5% + an unitemised 5.4% (probably the MFN base) (data CBP 2026-11-09). [page] https://tariffs.wove.com/us/tariff/9207.10.00.60/korg-microkey-air-25-bluetooth-keyboard/from/CN
- NAMM, 2026-07-24: IEEPA tariffs struck down Feb 2026; Section 122 10% stopgap replaced 2026-07-24 by a Section 301 "forced-labor" tariff: China 12.5%, Vietnam 12.5%, Mexico 10%, EU 10% net of MFN; older China 301 duties on chapter 92 7.5 to 25%. [page] https://www.namm.org/sites/default/files/2026-07/July%2024%20Tariff%20Webinar.pdf
