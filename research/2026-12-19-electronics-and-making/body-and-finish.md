# Body and finish: building it cheaply so it still looks classy

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

Research worker report, 2026-12-19. Prices in US dollars; GBP converted at 1 GBP = 1.27 USD [mine, a rate assumed for this report, not read].

Marks: [page] read on a fetched page (URL given, read 2026-12-19); [search] seen only in a search result; [mine] my own sums or reading; [memory] my own unverified recall. "(estimate)" means no published price; I say what it rests on.

The body, from the spec: 266 x 154 mm; a 14 mm slab under two rows of keys (back row 8 mm higher), rising to a hood 44 mm tall and 48 mm deep whose face slopes toward the player; 7 mm side walls; the same cross-section all the way across. On it: 32 keys, 8 knobs, a 2.4-inch screen, 64 bar lights on the hood crest, a 105 x 50 mm deck with a 44 mm clear wheel.

A caution on all prices below. The public quoting guides give wide ranges for small, unnamed parts. None quotes a part this size. Most per-unit figures in the tables are therefore my estimates, scaled from those guides, and are marked so. A real quote from two or three suppliers, with a STEP file, would replace them.

---

## 1. Constructions

**Verdict.** At 1,000 units the cheapest body that still reads as quality is an aluminium extrusion (the constant section is a gift) closed by two end cheeks, with the face made of the circuit board under cast acrylic: under $25 a body and under $10,000 of tooling. At 10,000 the same build stays close to injection moulding, so there is no forced switch; moulding only wins clearly if the face must be curved.

### Why the section matters

The body's cross-section is the same from end to end. That is exactly what extrusion is for: one die makes the floor, the front lip, the step under the back row and the hood's back wall and sloped face in one piece, cut to 266 mm. Nothing else on the list gets the whole wedge from a tool that costs a few thousand dollars.

### Weights of the candidate bodies [mine]

- Extruded aluminium tray (floor 2.5 mm, hood back wall 3 mm, sloped hood face 2.5 mm, steps and lips, about 750 mm² of section) x 266 mm = about 200 cm³ = **about 540 g**.
- Moulded ABS shell, top and bottom, 2.5 mm walls, about 0.107 m² of wall = about 270 cm³ = **about 280 g** in ABS, **about 320 g** in PC.
- Bent sheet aluminium tray, 1.5 mm, about 0.09 m² = **about 360 g**.
- Milled from a 270 x 160 x 50 mm billet (about 5.8 kg of metal) down to **about 600 g**.
- Cast acrylic face plate 4 mm, 266 x 154 mm, before holes = about 164 cm³ = **about 195 g**; after key and knob openings perhaps 120 g.

### Cost table, body shell only (no keys, no boards)

| Construction | Unit cost at 1,000 | Unit cost at 10,000 | One-time tooling | Source |
|---|---|---|---|---|
| (a) Injection-moulded ABS or PC top and bottom, textured, unpainted | $5 to 7 a set, plus tooling spread = **$20 to 32** | $4 to 5 a set, plus tooling spread = **$7 to 10** | Aluminium or soft-steel tools $12,000 to 25,000 for two halves (for 1,000); hardened steel $30,000 to 50,000 (for 10,000) | (estimate) scaled from TEAM Rapid Tooling [page] https://www.teamrapidtooling.com/injection-molding-cost-1000-10000-parts-a-680.html : small part, 1,000 off: aluminium tool $2,500 + $2.20 a part, steel $8,000 + $2.00; 10,000 off: steel $12,000 + $1.20, soft steel $5,500 + $1.30; case study of 2,500 ABS electronics housings, tool cut from $7,000 to $3,200. Our halves are about four to eight times larger, hence the scaling [mine]. |
| (a) the same, painted or soft-touch | add $1.50 to 3 a part | add $1 to 2 | paint masks $500 to 2,000 | (estimate), [memory] of typical spray-paint add-ons; not read |
| (a) clear or tinted PC top, polished tool | parts as above + 20 to 30 per cent | as above | polished tool + 20 to 40 per cent | (estimate); clear parts need polished steel and show every flow line and sink mark [memory] |
| (b) **Aluminium extrusion**, cut, machined for openings, anodised, two end cheeks | metal $1.90 + anodise $0.70 + cut and drill $0.15 + CNC openings $5 to 10 + cheeks $2 to 5 = **$10 to 18** | **$8 to 13** (CNC is most of it) | Die $2,000 to 6,000 for a profile about 160 mm wide; CNC fixtures $500 to 1,500; cheeks nil if laser-cut | Gabrian [page] https://www.gabrian.com/cost-of-custom-aluminum-extrusions/ : die $400 to 1,000, up to $2,000 on large presses; metal $1,500 to 3,500 a tonne; anodise or powder $1,200 to 1,400 a tonne; simple drilling $200 to 300 a tonne. A 160 mm-wide profile needs a large press, so I put the die at the top of that range or above it (estimate). CNC time 5 to 10 minutes a part at $40 to 60 an hour (estimate). |
| (c) Bent and laser-cut aluminium sheet, powder-coated or anodised | **$12 to 20** | **$6 to 9** with stamping tools | Nil at 1,000 (laser and press brake); $5,000 to 15,000 stamping dies at 10,000 | (estimate). JLCCNC [page] https://jlccnc.com/blog/true-cost-of-custom-sheet-metal-parts : no prices; powder coat adds 10 to 20 per cent. Fabcon [page] https://blog.fabcon.com/?p=334 : US job-shop powder coating $1.50 to 5 a sq ft, $50 to 800 a batch; discounts of 30 to 40 per cent above 500 units. Our tray is about 1 sq ft: $1.50 to 5 a part in the US, less offshore [mine]. |
| (d) Milled aluminium body | **$70 to 150** | **$45 to 80** | fixtures $1,000 to 3,000 | (estimate): 60 to 120 minutes of 3-axis time a part; billet about $20. TEAM Rapid Tooling [page] https://www.teamrapidtooling.com/how-much-does-die-casting-cost-a-561.html says CNC can beat die casting under about 1,000 units, for simple parts. |
| (e) **Board under glass**: the circuit board as the visible face, under laser-cut cast acrylic, on a metal base | acrylic plate $2 to 5 + base $3 to 18 (flat sheet plate up to extrusion) + extra for black mask and more gold $1 to 4 = **$6 to 27** | **$4 to 18** | Nil for the acrylic and board; base as above | See section 2. |
| (f) Die-cast zinc or aluminium wedge | parts $15 to 30 + tool spread $30 to 60 = **$45 to 90** | parts $10 to 20 + tool spread $3 to 6 = **$13 to 26** | $30,000 to 60,000 for a part this size, plus trimming die | (estimate), [memory] of die-casting quotes; the TEAM Rapid page gives no prices. Zinc at about 6.6 g/cm³ makes a 200 cm³ shell weigh about 1.3 kg [mine]. Draft angles and wall rules fight the crisp step. |
| (g) Thermoformed ABS or PETG shells | **$8 to 15** | $6 to 10 | Aluminium forming tool $2,000 to 6,000 a half | (estimate). Fine edges and 7 mm walls are hard to hold; it reads as a vacuum-formed lid. Not recommended for the face. |
| (g) 3D-printed nylon (MJF), dyed black | **$40 to 80** | not sensible | Nil | (estimate), [memory] of MJF at about $1 to 2 per cm³ plus finishing. Good for the first 50, not for 1,000. |
| (g) Stock enclosure (an extruded box) | $20 to 40 | $15 to 30 | Nil | (estimate). No stock profile has a sloped hood and a stepped key bed; it would change the look. Not recommended. |

### What each does to the look and the feel [mine unless marked]

- **(a) Moulded plastic** is cheapest at 10,000 only once the tooling is spread over many units. It is also what one reviewer calls "plasticky" in the Orchid (section 5). Texture on the tool (about $1,000 to 3,000 extra, estimate) hides scratches and fingerprints; the Orchid's gloss face "picks up dust and grease easily" (Sound On Sound, section 5).
- **(b) Extrusion** gives cold, hard, anodised metal under the palms and a sharp, even edge along the whole front: the strongest signal of quality for the money. Its weak points: the open ends must be closed (but the end cheeks are where the character can go, so that is a strength); tolerances on a wide, thin-walled profile are loose, perhaps ±0.3 to 0.5 mm [memory], so the key bed needs datum features machined or its own steel frame; anodise colour varies from batch to batch.
- **(c) Sheet metal** looks like a rack box or a 1960s amp chassis. Bend radii (at least the sheet thickness) round every edge, which softens the crisp Orchid line. Cheap and honest at 1,000.
- **(d) Milling** is the OP-1 field route. Beautiful and far too expensive here.
- **(e) Board under glass** is the Rotation Station's look and costs almost nothing extra, because the instrument already needs a big board under the keys for the coils (D-011). See section 2.
- **(f) Die casting** only pays at tens of thousands and makes it heavy.

---

## 2. The circuit board as the face

**Verdict.** The board is already in the bill of materials, so making it the face costs only the black or white mask and a bit more gold: about $1 to 4 a unit. A 3 to 4 mm cast acrylic cover at $2 to 5 a unit then replaces a moulded top that would cost $5 to 25.

### What the boards cost

Boards: main board about 266 x 100 mm (41.2 sq in) and hood board about 266 x 50 mm (20.6 sq in) [mine]. The coil sensing (D-011) probably wants four layers; I price both.

| Item | Unit cost at 1,000 | Unit cost at 10,000 | Tooling | Source |
|---|---|---|---|---|
| 266 x 100 mm, 2-layer FR4, HASL, green | $3 to 6 | $2 to 4 | setup $50 to 500 once | (estimate) inside PCBCart [page] https://www.pcbcart.com/article/content/how-much-does-a-pcb-cost.html ranges: 500 to 1,000 pcs $0.50 to 3.00 a sq in (all types); 5,000+ $0.20 to 1.50; double-sided $0.20 to 1.00 a sq in; bulk standard boards "average $0.02 to 0.05" a sq in. Chinese volume prices sit at the low end [memory]. |
| the same, 4-layer | $6 to 12 | $4 to 8 | as above | (estimate), same source (4-layer $0.50 to 2.50 a sq in, 20 to 50 per cent lower in bulk) |
| Add black or white mask | + 10 to 20 per cent | same | none | PCBCart [page] (same URL). JLCPCB lists no colour surcharge [page] https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra |
| Change HASL to ENIG (gold) | x 1.8 to 2.5 of the bare board | same | none | PCBCart [page]. JLCPCB [page] (URL above): ENIG area over 30 per cent of the board costs $0.90 a m² for each 1 per cent over (1U" gold). |
| Extra gold artwork, 30 to 60 per cent of a 266 x 100 mm board | 30 x $0.90 x 0.0266 m² = **$0.72** a board [mine] | same | none | JLCPCB rule above |
| 266 x 50 mm hood board, 2-layer, black, ENIG | $2 to 4 | $1.50 to 3 | as above | (estimate), same sources |
| Aluminium-core board | 2 to 4 x FR4 | same | none | PCBCart [page]. Aluminium-core boards are single-layer in practice [memory], so they cannot carry the key coils. Use one only for a lit, decorative hood board. |
| Length surcharge | none: under 600 mm | none | | JLCPCB [page]: boards 600 mm or longer cost $31.43 a m² extra. |

### Artwork the board makes for nothing [mine, from how boards are made; no single page read states all of it]

- **Gold on black.** Bare copper left out of the mask and ENIG-plated reads gold. Patterns cost nothing but design time: sunbursts, op-art rings round the wheel, a fine paisley or moiré hatch in the ground pour, the wheel of fifths in gold round the screen.
- **Copper under mask.** Copper under black mask shows as a raised, slightly glossier black, a ghost pattern seen only at an angle. Under white mask it shows as a darker tone. Free.
- **Bare FR4.** Removing copper and mask lets the pale glass-fibre show: a third tone. Free, but it reads cheap if large.
- **Silkscreen.** One colour a side is standard. Colour silkscreen and full-colour print on boards exist at some makers at extra cost [memory].
- **Light through the board.** FR4 with no copper and white mask glows when lit from behind. Edge plating along the hood crest is a special process at extra cost [memory].
- Synth DIY wiki [page] https://sdiy.info/wiki/Panel_(outsourcing) : FR4 panels are "far cheaper than aluminium", lighter and stiffer; BugBrand used them.
- Teenage Engineering Pocket Operators are "a bare skeleton circuit board", "rough and ready", $59 each; the reviewer came to see the optional case as "not as an option but as a necessity" [page] https://www.soundonsound.com/reviews/teenage-engineering-pocket-operators . So a bare board alone reads as a toy. Under thick acrylic it reads as a jewel (the Rotation Station, as the brief describes it). The cover is what makes the difference [mine].

I did not read Make Noise, Folktek, Bastl, Meng Qi or Landscape pages in this pass (budget). From memory only: Make Noise and Bastl use FR4 or aluminium panels with printed art; Folktek uses etched-metal circuit art; Landscape uses wood and bare boards [memory, unverified].

### The acrylic cover

| Item | Unit cost at 1,000 | Unit cost at 10,000 | Tooling | Source |
|---|---|---|---|---|
| 4 mm cast acrylic, clear, 266 x 154 mm, laser-cut with key, knob, screen and wheel openings; laser-cut edges come out polished | **$2 to 5** offshore; $15 to 30 from a US online cutter | **$1.50 to 3** | none | (estimate): about 195 g of sheet at $3 to 5 a kg plus 2 to 4 minutes of laser time. SendCutSend [page] https://sendcutsend.com/materials/acrylic : cast only; clear 1.6 to 12.7 mm; colours only in 3 mm; no smoked or fluorescent; no prices published. |
| Smoked (grey or bronze tint) cast acrylic | about the same as clear | same | none | (estimate). Tinted cast sheet is a stock item [search] https://www.simplyplastics.com/catalog/sheet/cast-acrylic-sheet/coloured-tinted-cast-acrylic-sheet/c-24/c-83/p-235 |
| Fluorescent "edge-glow" cast acrylic (Perspex fluorescent: green, yellow, orange, red, blue) | + $0.50 to 1 over clear | same | none | Simply Plastics [page] https://www.simplyplastics.com/catalog/sheet/cast-acrylic-sheet/fluorescent-cast-acrylic-sheet/c-24/c-83/p-239 : 3, 5 and 10 mm, five colours; the price did not render. The premium is (estimate). |
| Iridescent ("rainbow") film on clear cast acrylic, 3 mm | £6.19 (about $7.90) inc. VAT, retail, a small sheet | $1 to 2 a cover (estimate) | none | Rothko and Frost [page] https://www.rothkoandfrost.com/products/clear-rainbow-cast-acrylic-sheet-3mm-thick : "iridescent colour changing semi-mirrored film on both sides". A film, so it scratches; use it under a clear cover, never on top. |
| Second-surface print (legends printed on the back of the acrylic) | screen print $0.10 to 0.30 a colour; UV print $1 to 3 a plate | $0.05 to 0.20 a colour; UV $0.70 to 2 | screens $30 to 80 a colour | (estimate). Comparable: Tayda UV-prints a pedal enclosure face for $4.00 one-off, $2.00 at 50+ [page] https://www.taydaelectronics.com/hardware/enclosures/enclosure-uv-printing-service.html ; our plate is about six times that area [mine]. Precedent: Matthews Effects use "a perspex face-plate with screen-printed graphics on the reverse side" [page] https://www.guitarpedalx.com/news/gpx-blog/9-of-the-most-distinctive-pedal-range-enclosure-designs |

Risks of board under glass [mine]: acrylic scratches (a hard-coated grade costs more, not priced; or accept the patina); it cracks at screw holes if overtightened (use shoulder screws or bonded standoffs); fingerprints show on gloss (a matt or lightly frosted top face helps); dust gets between board and cover (seal the edge); nothing conductive in the cover may sit over the key coils (acrylic is fine; metal foil art is not).

---

## 3. Heft

**Verdict.** Weight is the cheapest quality signal there is: a steel plate adds about 640 g for about $1 to 4. Reviewers reward weight (Orchid "reassuring 1.8kg", Move "weight-y enough that it feels solid"); one pedal maker calls added dead weight a "psychological trick". For a hammock instrument I would not add any.

| Option | Grams added | Unit cost at 1,000 | at 10,000 | Tooling | Source |
|---|---|---|---|---|---|
| Steel base plate 266 x 154 x 2 mm, laser-cut, zinc-plated or powder-coated | 82 cm³ x 7.85 = **about 640 g** [mine] | $2 to 4 | $1 to 2 | none (laser) | (estimate): steel about $1 a kg plus laser and plating |
| Aluminium base plate, 3 mm, anodised | 123 cm³ x 2.7 = **about 330 g** [mine] | $3 to 6 | $2 to 3.50 | none | (estimate) |
| Extruded body (b), its own weight | about 540 g | in (b) | in (b) | | [mine] |

Reviewers and makers on weight:

- Orchid: "weighs a reassuring 1.8kg"; "The build quality is better than you expect it to be"; it "feels much more dense and solid than that" (Sound On Sound) [page] https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid . But MusicRadar: "the physical chassis feels surprisingly lightweight and plastic" [page] https://www.musicradar.com/music-tech/digital-synths/telepathic-instruments-orchid-orc-1-review . So at 1.8 kg one reviewer still called it light: the surface, and how it sounds when tapped, matter as much as mass [mine].
- Ableton Move, 0.97 kg: "weight-y enough that it feels solid and it's ultra-stable on a surface"; it feels "way more premium than, say, a Novation Circuit" [page] https://cdm.link/ableton-move-hands-on/
- Quilter Labs: "Many people confuse weight with quality"; some makers "dead weight" the enclosure, a "psychological trick"; others use die-cast zinc (about twice aluminium's weight) or "a thick steel plate inside" [page] https://support.quilterlabs.com/support/solutions/articles/60000600242-why-are-your-pedals-so-light-weight-compared-to-some-others-

Trade-off for this instrument [mine]: it is meant for a hammock and for a lap under a guitar. The extruded body plus an acrylic face already gives about 750 g of shell; with keys, boards and a battery the whole is likely 1.3 to 1.6 kg (estimate), near the Orchid. A steel plate would push it toward 2 kg. Put the mass where it sounds instead: a stiff, damped floor that does not drum when tapped.

---

## 4. Finishes that carry character

**Verdict.** The cheapest character comes from materials bought by the metre or the sheet and cut flat: tinted and fluorescent acrylic, tolex, pickguard laminate, gold on the board. Each costs cents to a dollar or two a unit. The expensive ones are anything sprayed by hand or wrapped by hand round tight corners.

| Finish | Unit cost at 1,000 | at 10,000 | Tooling | Example | Source |
|---|---|---|---|---|---|
| Anodising in colour (black, orange, red, blue, gold) on the extrusion | $0.70 a body (540 g at $1.20 to 1.40 a kg) [mine] | about the same | none | Many boutique pedals [memory] | Gabrian [page] (URL in section 1). Colour premium (estimate) nil to small. Red and orange dyes fade in sunlight and vary by batch [memory]. |
| Powder coat, smooth | $1.50 to 5 a body in the US; $0.50 to 2 offshore (estimate) | 30 to 40 per cent lower | racking $50 to 800 a batch | Amp chassis, many pedals [memory] | Fabcon [page] https://blog.fabcon.com/?p=334 |
| Powder coat, wrinkle or hammertone | smooth + 10 to 30 per cent (estimate) | same | none | 1960s test gear, many amp chassis and fuzz boxes [memory] | No premium found on a page |
| Tolex (vinyl amp covering) | Material: a yard 54 in wide is about 1.25 m² for $14.50, so a 0.05 m² strip is about $0.60 [mine]; labour to wrap $1 to 3 (estimate) | $0.40 + $0.80 to 2 | glue jig $200 to 500 (estimate) | Fender, Vox, Orange | Tubes and More [page] https://www.tubesandmore.com/products/black : Light Weight Black Bronco $14.50 a yard; Black Panama (Vox/Hiwatt style) $14.85 |
| Grille cloth | $24.95 to 34.95 a yard retail; a 266 x 40 mm strip is under $0.50 [mine] | less | | Vox diamond, basket weave | Same page: Black Jute Weave $24.95, Black British Diamond $34.95 a yard |
| Pearloid or tortoiseshell pickguard laminate (2.7 mm) | Retail $47.69 a 285 x 485 mm sheet, so a deck surround about 130 x 70 mm is about $3 retail [mine]; at volume $0.70 to 1.50 (estimate) | $0.50 to 1 (estimate) | none (laser or CNC cut) | Guitars since the 1950s | StewMac [page] https://www.stewmac.com/luthier-tools-and-supplies/materials/pearloidwbm-laminated-pickguard-materials |
| Metal-flake or sparkle paint or resin | $3 to 8 a part (estimate) | $2 to 5 | masks | Custom guitars, drum shells [memory] | Hand-sprayed clear coats are slow and variable. Not recommended. |
| Hot-foil stamping (gold or silver legends on plastic, wood or tolex) | $0.10 to 0.40 a hit (estimate) | $0.05 to 0.20 | die $100 to 300 | Vintage amp logos, packaging [memory] | (estimate) |
| Screen or pad printing, per colour | $0.10 to 0.30 (estimate) | $0.05 to 0.20 | screen or plate $30 to 150 | Almost every instrument | (estimate) |
| Direct UV print, full colour, on aluminium or acrylic | $1 to 3 a face this size | $0.70 to 2 | none | DIY and boutique pedals | Tayda [page] https://www.taydaelectronics.com/hardware/enclosures/enclosure-uv-printing-service.html : $4.00 one-off, $2.00 at 50+, for a pedal face about one sixth of ours; white and gloss layers extra |
| Dye-sublimation on coated aluminium | $1 to 3 a panel (estimate) | | none | Signs, some pedal faces [memory] | Needs a polyester-coated sheet, so not on anodised extrusion [memory] |
| Dichroic or iridescent film on acrylic | about $7.90 retail a small sheet | $1 to 2 a cover (estimate) | none | Lighting, jewellery | Rothko and Frost [page] (URL in section 2) |
| Fluorescent ("blacklight") cast acrylic | + $0.50 to 1 over clear (estimate) | same | none | Stage props | Simply Plastics [page] (URL in section 2) |
| Jewel pilot-lamp lens | $0.50 to 2 each (estimate) | $0.30 to 1 | none | Fender amps' red jewel [memory]; Origin Effects' "large multi-faceted amp-style LED lens" [page] https://www.guitarpedalx.com/news/gpx-blog/9-of-the-most-distinctive-pedal-range-enclosure-designs | (estimate) |
| Chicken-head knob | $0.49 each retail | $0.20 to 0.30 (estimate) | none | Fender, Marshall, Ampeg [memory] | Tayda [page] https://www.taydaelectronics.com/chicken-head-black-knob-23x14mm.html |
| Knurled aluminium knob 20 x 17 mm | $1.15 each retail | $0.50 to 0.80 (estimate) | none | Boutique pedals | Tayda [page] https://www.taydaelectronics.com/knurled-aluminum-black-knob-20-x-17mm.html . The spec's knobs are 16 mm, endless and magnetic (D-015): stock knobs need a custom shaft or insert. |
| Nickel or chrome trim (a polished strip, a wheel rim) | $1 to 3 a part (estimate) | $0.50 to 1.50 | a die if stamped | Vox Continental's chrome stand; amp corners | (estimate) |
| Wooden end cheeks, walnut or oak, 7 to 12 mm, CNC-cut, oiled | $3 to 6 a pair (estimate) | $2 to 4 | fixtures $300 to 1,000 | Dato DUO ("Wood and Electronics", $495) [page] https://artofplay.com/products/dato-duo ; Anasounds' wooden face plates (fragile, mark easily) [page] guitarpedalx (URL above) | (estimate): walnut about $10 to 20 a board foot [memory]; a cheek pair is under 0.1 board foot |

---

## 5. Precedents

**Verdict.** Well-loved small instruments earn their class from one hard, honest material (aluminium, wood, thick acrylic) plus one bold colour, not from many effects. The 1960s cues that read as rock-n-roll are cheap to borrow (reversed keys, one loud colour, tolex, chrome, a jewel); the costly ones are hand-built wood, lacquer and chrome castings.

| Instrument | What it is made of | Retail | What reviewers say | Source |
|---|---|---|---|---|
| Telepathic Instruments Orchid | Plastic body, glossy face; 305 x 190 x 50 mm; 1.8 kg | £549 / $649 | SOS: "The build quality is better than you expect it to be"; "weighs a reassuring 1.8kg"; the gloss face "picks up dust and grease easily". MusicRadar: "The build quality feels somewhat cheap and plasticky, given the price tag"; "The keyboard feels cheap and lightweight, and the encoders feel a little flimsy"; "to some, it looks like a toy". | [page] https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid ; [page] https://www.musicradar.com/music-tech/digital-synths/telepathic-instruments-orchid-orc-1-review |
| Orchid clear edition | Not found in this pass | | | |
| Negative, Rotation Station | Not found: two searches returned nothing relevant. The look (thick clear acrylic over a bare white board, a clear wheel, hidden lights) is from the brief, not from a page I read. | | | |
| Teenage Engineering EP-133 K.O. II | Plastic [memory] | $299 | Keys "satisfying to click"; early units had faulty faders | [page] https://www.engadget.com/teenage-engineerings-ko-ii-sampler-review-150038528.html |
| Teenage Engineering Pocket Operators | Bare circuit board, no case | $59 | "a bare skeleton circuit board"; "rough and ready"; "toy-like construction" | [page] https://www.soundonsound.com/reviews/teenage-engineering-pocket-operators |
| Teenage Engineering OP-1 field | Milled aluminium [memory] | about $1,999 [memory] | Not read | |
| Ableton Move | Plastic body [memory]; silicone pads; 0.97 kg | 449 EUR / USD | "weight-y enough that it feels solid"; "way more premium than, say, a Novation Circuit" | [page] https://cdm.link/ableton-move-hands-on/ |
| Dato DUO | "Wood and Electronics"; 9 x 7.5 x 3.5 in | $495 | Not read | [page] https://artofplay.com/products/dato-duo |
| Critter and Guitari, Chase Bliss, Vongon, Make Noise 0-Coast and Strega | Not read in this pass. From memory: Critter and Guitari use wooden or aluminium cases; Chase Bliss use aluminium pedal boxes with full art prints; 0-Coast is a folded metal box [memory, unverified]. | | | Searches returned no maker page on materials. |
| Vox Continental (1960s) | "orange wood lid"; body "upholstered in bold orange and charcoal waterproof Rexine"; "chrome Z–legs"; reversed keys ("the white keys turned black and vice versa"); UK and US models had "superior wood keys covered in plastic", Italian ones all plastic; it "looked like a Mod work of art" | vintage | | [page] https://reverb.com/news/a-history-of-the-vox-continental-combo-organ |
| Boutique pedals | Vemuram: solid brass. ThorpyFX: laser-etched polished steel plate. Anasounds: thin wooden face plate with burned art. Matthews: perspex face with art screen-printed on the back. Origin Effects: amp-style jewel lens, milled aluminium knobs. | | | [page] https://www.guitarpedalx.com/news/gpx-blog/9-of-the-most-distinctive-pedal-range-enclosure-designs |
| Farfisa Compact, Fender and Orange amps, classic fuzz and wah | Not read. From memory: Farfisa used coloured vinyl covering and chrome legs; Fender tolex, a jewel lamp and a chrome panel; Orange its orange covering and picture symbols; early fuzz boxes cast cases with hammertone paint [memory, unverified]. | | | |

### Cheap cues versus costly cues [mine]

Cheap to borrow (cents to a dollar or two):
- **One loud colour on one part** (the Vox's orange lid, Orange amps' orange): an anodised extrusion or a tinted acrylic cheek in a single colour.
- **Reversed keys**: the spec already has black smoked key caps; pale sharps would complete the Vox cue at no cost. That is a design change, so a proposal for the owner, not part of this audit's remit.
- **Tolex or grille cloth** on one flat panel (the back of the hood): under $1 of material.
- **A jewel lens** for the power or record light.
- **Gold on black** circuit art under glass.
- **1960s typography** in the silkscreen.

Costly:
- Hand-wrapped tolex round tight corners, lacquered wood, chrome-plated castings, sparkle paint, a real chrome stand.

---

## 6. Recommendation

**Verdict.** At both 1,000 and 10,000: an anodised aluminium extrusion tray, the main and hood boards as the visible face under laser-cut smoked cast acrylic, and two end cheeks of fluorescent cast acrylic (or walnut). About $16 to 30 a body at 1,000 and $12 to 21 at 10,000, with about $2,600 to 8,800 of tooling, and about 0.8 kg of shell.

### The build

| Part | At 1,000 | At 10,000 | Tooling | Grams |
|---|---|---|---|---|
| Extrusion tray: floor, front lip, key-bed step, hood back wall and sloped hood face; cut, CNC'd for screen, knobs and bar lights; anodised black or one deep colour | $10 to 15 | $8 to 11 | die $2,000 to 6,000; fixtures $500 to 1,500 | about 540 |
| Smoked cast acrylic face plate, 3 to 4 mm, laser-cut, legends printed on its back | $3 to 7 | $2 to 4 | screens $100 to 300 | about 120 to 200 |
| Two end cheeks, 7 mm, fluorescent orange cast acrylic (or walnut) | $1 to 2 (acrylic) or $3 to 6 (walnut) | $0.70 to 1.50, or $2 to 4 | none, or $300 to 1,000 | about 75 (acrylic) or 60 (walnut) |
| Extra for black mask and gold artwork on the two boards | $1 to 4 | $1 to 3 | none | 0 |
| Fixings, edge seal, rubber feet | $1 to 2 | $0.70 to 1.50 | none | about 30 |
| **Body total** | **$16 to 30** | **$12 to 21** | **$2,600 to 8,800** | **about 760 to 840** |

All lines (estimate), resting on the sources in sections 1, 2 and 4. Compare moulded plastic at about $20 to 32 a body at 1,000 with $12,000 to 25,000 of tooling (section 1). So the metal-and-glass body is cheaper at 1,000 and close at 10,000, and it reads as better [mine].

Why it fits the owner's wish, the best of the Orchid and the Rotation Station "made into a new thing" [mine]: the extrusion keeps the Orchid's long, low slab and crisp front edge; the acrylic over a lit board is the Rotation Station; the colour in the cheeks is the new thing.

### Four cheap touches: a little groovy, a little rock-n-roll, a little psychedelic

1. **Fluorescent edge-glow end cheeks.** Two 7 mm cheeks of fluorescent orange (or acid green) cast acrylic. The cut edges glow with no light of their own, and blaze under stage ultraviolet. Cost: + $0.50 to 1 over clear (estimate). What could go wrong: too loud reads as a toy. Keep it to the two cheeks and one colour, and let the rest be black and gold. The dye may fade after years of sun [memory].
2. **Gold op-art under smoked glass.** Concentric gold rings round the morph wheel and a fine sunburst or moiré hatch in the hood board, ENIG on black mask, seen through smoked acrylic. Cost: about $0.72 a board in extra gold area (JLCPCB's rule, [mine]). What could go wrong: smoked acrylic dims gold toward brown, so test two tints. Copper art under the keys would upset the coil sensing (D-011), so keep it on the hood and the deck, never over the coils.
3. **One strip of tolex on the hood's back**, black Panama (the Vox and Hiwatt weave) or a basket weave, with the name hot-foil stamped in gold. Cost: about $0.60 of material plus $1 to 3 of labour (estimate). What could go wrong: it peels at corners and gathers dust; keep it to one flat rectangle set 0.5 mm into a pocket in the extrusion so no edge is exposed.
4. **A jewel lens for the record or power light**, red and faceted like a Fender amp's pilot lamp. Cost: $0.30 to 2 (estimate). What could go wrong: it can look stuck on. Seat it flush in the hood crest at one end of the 64 bar lights, as their full stop.

A fifth, free, but a change to the design and so a proposal for the owner rather than a cost cut: **pale sharps** on the existing black key caps, the Vox Continental's reversal [mine].

### What could go wrong overall [mine]

- Anodise colour drifts between batches: buy all the extrusion for one run from one bath, or stay with black.
- Acrylic scratches and shows fingerprints on a face that hands cross all evening: consider a hard-coated cast sheet (not priced) or a fine frost on the top face.
- Extrusion tolerance on a wide, thin profile: the key mechanism needs its own steel datum frame (likely needed anyway for D-004's hinges).
- A metal body blocks radio: a Bluetooth or Wi-Fi antenna needs a window (the acrylic face or a cheek can be that window).
- Weight: about 0.8 kg of shell. Do not add a steel plate; it would hurt the hammock case.

---

## What I could not read or find

- **Negative's Rotation Station**: no maker or review page found in two searches. Its materials here come from the brief's description, not from a source.
- **Orchid clear edition**: not found.
- **Critter and Guitari, Chase Bliss, Vongon, Make Noise 0-Coast and Strega, OP-1 field, Farfisa, Fender, Orange**: no page on materials read; anything said about them is [memory].
- **Make Noise, Folktek, Bastl, Meng Qi, Landscape** board-as-panel artwork: not read.
- **Any real quote for a part this size**: none of the guides prices a 266 x 154 x 44 mm housing, an extrusion about 160 mm wide, or a 266 mm cast acrylic plate. All unit costs for those are my estimates.
- **Price of fluorescent and tinted cast acrylic sheet**: the Simply Plastics price did not render.
- **Textured powder coat premium, hot-foil, pad print and dye-sublimation prices**: no page found; estimates only.
- **JLCPCB's large-ENIG answer page** [page] https://jlcpcb.com/help/answers/detail/955-Large-PCBs-with-ENIG-coating held only an unanswered question.
- Sites that refused reading: none met.

## What I am least sure of

1. The extrusion die and CNC cost for a profile about 160 mm wide with a sloped hood: a large press is needed, and the CNC time could be twice my guess.
2. The injection-moulding tool cost for the two halves: my $12,000 to 50,000 is scaled from small-part examples.
3. Whether a four-layer board is needed for the coils (it changes the board cost, not the face's extra cost).
4. The whole-instrument weight (1.3 to 1.6 kg), which depends on keys, boards and a battery not covered here.
