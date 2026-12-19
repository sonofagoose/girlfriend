# The costed parts list

Rendered by `tools/parts.py` from `parts.toml`, built on 2026-12-19 from spec/instrument.toml at revision 8. Never edited by hand: change `parts.toml` and render again.

Prices are in US dollars. **Nothing here is a quote.** A price marked [page] was read on the page named; every other price is Claude's estimate, and says what it rests on. The sums are Claude's sums. A real quote for the keys, the body and the processor would move the totals more than anything else here.

Three builds:

- **As proposed**: the spec at revision 8 with every proposed decision in it (the wheel's motor D-035, the discs D-044, the latches D-045), and the audit's own answers where the spec is open (processor, power, sockets).
- **Lean, the level key kept**: every cut the audit proposes, with the custom level key (D-004) kept.
- **Lean, the key from keyboard switches**: the same, with the key made from gaming-keyboard switches (D-051).

## The sums (Claude's sums)

|  | As proposed, at 1,000 | As proposed, at 10,000 | Lean, the level key kept, at 1,000 | Lean, the level key kept, at 10,000 | Lean, the key from keyboard switches, at 1,000 | Lean, the key from keyboard switches, at 10,000 |
|---|---|---|---|---|---|---|
| Keys (32) | 51.15 | 24.80 | 36.11 | 17.25 | 24.69 | 14.20 |
| Lights (188 colour, 64 white) | 11.58 | 8.51 | 8.13 | 6.21 | 8.13 | 6.21 |
| Knobs (8) | 15.92 | 10.00 | 10.48 | 6.56 | 10.48 | 6.56 |
| Wheel | 11.61 | 7.40 | 5.56 | 3.10 | 5.56 | 3.10 |
| Small keys (capture, undo, chord types, Key, Voicing) | 1.90 | 1.23 | 1.90 | 1.23 | 1.90 | 1.23 |
| Screen | 11.91 | 8.95 | 9.91 | 7.45 | 9.91 | 7.45 |
| Processor, sound and power | 69.54 | 53.00 | 65.54 | 49.70 | 65.54 | 49.70 |
| Sockets | 11.60 | 9.62 | 11.60 | 9.62 | 11.60 | 9.62 |
| Boards under the keys and the hood | 14.24 | 9.89 | 16.74 | 11.89 | 16.74 | 11.89 |
| Body | 9.25 | 6.70 | 24.10 | 16.90 | 24.10 | 16.90 |
| **Parts** | **208.70** | **140.11** | **190.07** | **129.91** | **178.65** | **126.86** |
| Parts lost in building, 3% (Claude's estimate) | 6.26 | 4.20 | 5.70 | 3.90 | 5.36 | 3.81 |
| Building, packing and shipping | 17.50 | 10.00 | 17.50 | 10.00 | 17.50 | 10.00 |
| United States duty, 25.4% of the factory price | 58.28 | 39.07 | 53.41 | 36.40 | 50.42 | 35.60 |
| **Each instrument, landed** | **290.75** | **193.38** | **266.68** | **180.20** | **251.93** | **176.26** |
| Paid once (tools, fixtures, design, testing) | 195,000 to 415,000 | 213,000 to 440,000 | 143,800 to 314,000 | 143,800 to 314,000 | 80,800 to 184,000 | 80,800 to 184,000 |
| Paid once, shared over the run, each | 195 to 415 | 21 to 44 | 144 to 314 | 14 to 31 | 81 to 184 | 8 to 18 |
| **Each instrument with its share of what is paid once** | **486 to 706** | **215 to 237** | **410 to 581** | **195 to 212** | **333 to 436** | **184 to 195** |
| A usual direct price, 2.5 times landed (a rule of thumb, not a finding) | 727 | 483 | 667 | 451 | 630 | 441 |

Duty: [page] https://tariffs.wove.com/us/tariff/9207.10.00.60/korg-microkey-air-25-bluetooth-keyboard/from/CN (customs data of 2026-11-09). It is the second largest line and the least stable: the same instrument built in Vietnam was about 18 percent, in Mexico 10 to 15, and into the European Union about 10, as one trade body's slides had them in July 2026 (agents/keybed-and-making.md).

Not costed: the firmware and the work on Sonido, the look's design work, the free plugin (D-026), marketing, warranty returns, payment and campaign fees, and tax.

## Every part, as proposed

### Keys (32)

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Key cap, moulded, smoked | 32 | 0.12 | 0.05 | 3.84 | 1.60 | (Claude's estimate) from moulded keycap prices; agents/keybed-and-making.md, section 1 |
| Light line on the cap: paint, then laser | 32 | 0.10 | 0.06 | 3.20 | 1.92 | (Claude's estimate) two process steps, as on backlit keycaps; agents/keybed-and-making.md |
| Light guide under the cap | 32 | 0.05 | 0.02 | 1.60 | 0.64 | (Claude's estimate); agents/keybed-and-making.md |
| Steel carrier, stamped, 10 g | 32 | 0.15 | 0.06 | 4.80 | 1.92 | (Claude's estimate) about 1 cent of steel a part, on a die priced from [page] https://www.abismould.com/info/how-much-does-a-progressive-stamping-die-cost-103374224.html |
| Flexure arm, spring steel, two a key | 64 | 0.12 | 0.04 | 7.68 | 2.56 | (Claude's estimate); agents/keybed-and-making.md |
| Spring, 50 g preload | 32 | 0.05 | 0.02 | 1.60 | 0.64 | (Claude's estimate); agents/keybed-and-making.md |
| Click magnet, 3 x 1 mm, two a key | 64 | 0.025 | 0.015 | 1.60 | 0.96 | [page] https://totalelement.com/products/3mm-x-1mm-neodymium-rare-earth-small-craft-magnets-n52-600-pack (a retail pack; the volume price is Claude's estimate) |
| Damping pad, three a key | 96 | 0.013 | 0.007 | 1.25 | 0.67 | (Claude's estimate); agents/keybed-and-making.md |
| Putting the keybed together | 32 | 0.07 | 0.04 | 2.24 | 1.28 | (Claude's estimate); agents/keybed-and-making.md |
| Key sensing: coils in the board, their drive and multiplexers | 1 | 3.50 | 2.50 | 3.50 | 2.50 | (Claude's estimate) for coils read by the second processor; ready-made sensing chips would cost 25 to 40 dollars a keybed, and Azoteq's 20-key chip stops at 4,000 readings a second; agents/key-feasibility.md |
| Spinning disc, hub and cam (D-044) | 32 | 0.27 | 0.12 | 8.64 | 3.71 | (Claude's estimate) 8.60 and 3.70 dollars a keybed; agents/keybed-and-making.md |
| Latch and its driver (D-045) | 32 | 0.35 | 0.20 | 11.20 | 6.40 | (Claude's estimate) for a shape-memory wire flipping a toggle, 11.20 and 6.40 dollars a keybed; latching solenoids would cost 38 and 24; agents/keybed-and-making.md |
| **Sum** |  |  |  | **51.15** | **24.80** |  |

### Lights (188 colour, 64 white)

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Colour light with its own chip, 1.5 mm (SK6805-EC15): rings, wheel, small keys | 156 | 0.0489 | 0.035 | 7.63 | 5.46 | [page] https://www.lcsc.com/product-detail/C2890035.html (the page's lowest price; the 10,000 price is Claude's estimate) |
| Side-lighting colour light with its own chip: key lines | 32 | 0.06 | 0.045 | 1.92 | 1.44 | (Claude's estimate) not read; agents/ui-parts.md |
| Step-up to 5 volts and a switch to cut the lights' supply | 1 | 0.30 | 0.25 | 0.30 | 0.25 | (Claude's estimate); agents/ui-parts.md |
| Driver for 198 lights (IS31FL3743B): the bar lights as proposed, the key lines in the lean builds | 1 | 1.18 | 0.95 | 1.18 | 0.95 | [page] https://www.digikey.co.uk/en/products/detail/lumissil-microsystems/IS31FL3743B-QULS4-TR/9759694 (0.930 pounds at 2,500) |
| White light: the 64 bar lights | 64 | 0.004 | 0.003 | 0.26 | 0.19 | (Claude's estimate) not read |
| Sensor for the room's light | 1 | 0.30 | 0.22 | 0.30 | 0.22 | (Claude's estimate) not read |
| **Sum** |  |  |  | **11.58** | **8.51** |  |

### Knobs (8)

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Angle sensor chip (MT6701) | 8 | 0.88 | 0.55 | 7.04 | 4.40 | [page] https://www.lcsc.com/product-detail/C3003196.html (out of stock when read; the 10,000 price is Claude's estimate) |
| Magnet in the knob | 8 | 0.08 | 0.05 | 0.64 | 0.40 | (Claude's estimate) not read |
| Push switch under the knob | 8 | 0.05 | 0.03 | 0.40 | 0.24 | (Claude's estimate) not read |
| Bushing | 8 | 0.15 | 0.10 | 1.20 | 0.80 | (Claude's estimate) not read |
| Touch contact in the cap | 8 | 0.03 | 0.02 | 0.24 | 0.16 | (Claude's estimate); the touch sensing itself is the second processor's |
| Knob cap, turned aluminium, knurled, anodised | 8 | 0.80 | 0.50 | 6.40 | 4.00 | (Claude's estimate) from 1.15 dollars retail for a 20 mm knurled aluminium knob, [page] https://www.taydaelectronics.com/knurled-aluminum-black-knob-20-x-17mm.html |
| **Sum** |  |  |  | **15.92** | **10.00** |  |

### Wheel

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Clear wheel, 44 mm | 1 | 0.80 | 0.40 | 0.80 | 0.40 | (Claude's estimate) not read |
| Thin bearing | 1 | 0.60 | 0.40 | 0.60 | 0.40 | (Claude's estimate) not read |
| Angle sensor and magnet | 1 | 0.96 | 0.60 | 0.96 | 0.60 | As a knob's: [page] https://www.lcsc.com/product-detail/C3003196.html |
| Flat brushless motor, 32 mm (D-035) | 1 | 6.00 | 3.50 | 6.00 | 3.50 | (Claude's estimate) the least sure price here; 45.95 dollars one-off (S-29), and no volume price found |
| Motor driver (TMC6300) | 1 | 2.25 | 1.80 | 2.25 | 1.80 | [page] https://www.digikey.co.uk/en/products/detail/analog-devices-inc-maxim-integrated/TMC6300-LA/18693469 (1.771 pounds at 2,940) |
| Strain gauges and their amplifier, for the press | 1 | 1.00 | 0.70 | 1.00 | 0.70 | (Claude's estimate) not read |
| **Sum** |  |  |  | **11.61** | **7.40** |  |

### Small keys (capture, undo, chord types, Key, Voicing)

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Tactile switch, good make | 14 | 0.08 | 0.06 | 1.12 | 0.84 | (Claude's estimate) not read. Low-profile keyboard switches are about 15 mm square and do not fit the 12 mm pitch |
| Moulded cap | 13 | 0.06 | 0.03 | 0.78 | 0.39 | (Claude's estimate) not read |
| **Sum** |  |  |  | **1.90** | **1.23** |  |

### Screen

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| 2.4-inch panel, 320 x 240, 1,000 nits (Orient AFY240320B0) | 1 | 8.61 | 6.50 | 8.61 | 6.50 | [page] https://www.digikey.cn/en/products/detail/orient-display/AFY240320B0-2-4INTH/26682062 (70.09 yuan at 1,000 with tax; the 10,000 price is Claude's estimate) |
| Cover glass, 0.7 mm, printed border | 1 | 0.80 | 0.60 | 0.80 | 0.60 | (Claude's estimate) not read |
| Coat against reflections | 1 | 0.50 | 0.35 | 0.50 | 0.35 | (Claude's estimate) not read |
| Bonding the glass to the panel | 1 | 2.00 | 1.50 | 2.00 | 1.50 | (Claude's estimate) not read |
| **Sum** |  |  |  | **11.91** | **8.95** |  |

### Processor, sound and power

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Processor (Rockchip RK3566) | 1 | 11.00 | 9.00 | 11.00 | 9.00 | (Claude's estimate) no price could be read; agents/electronics-core.md |
| Memory, 1 GB | 1 | 7.00 | 6.00 | 7.00 | 6.00 | (Claude's estimate) 2 GB was 11.92 dollars, [page] https://www.lcsc.com/product-detail/DDR-SDRAM_CXMT-CXDB4CBAM-MK-A_C20598565.html ; memory prices about doubled in 2026 |
| Storage, 8 GB | 1 | 5.00 | 4.00 | 5.00 | 4.00 | (Claude's estimate) not read |
| Power chip: rails, charger, fuel gauge, clock (RK817-5) | 1 | 1.54 | 1.30 | 1.54 | 1.30 | [page] https://www.lcsc.com/product-detail/C5179490.html |
| Second processor for keys, knobs and lights (RP2350A) and its memory | 1 | 1.30 | 1.10 | 1.30 | 1.10 | [page] https://www.raspberrypi.com/news/rp2350-now-available-to-buy/ (0.90 on a reel of 500, 0.80 on 3,400); its memory is Claude's estimate |
| Sound converter (TLV320AIC3204) | 1 | 1.10 | 1.00 | 1.10 | 1.00 | [page] https://www.lcsc.com/product-detail/C24109.html |
| Microphone preamp chip (THAT1512) | 1 | 5.00 | 4.00 | 5.00 | 4.00 | [page] https://sg.element14.com/that-corporation/that1512s08-u/preamp-microphone-smd-1510-so8/dp/1354163 (6.69 Singapore dollars at 500) |
| 48 volt supply for a condenser microphone (D-053) | 1 | 3.00 | 2.00 | 3.00 | 2.00 | (Claude's estimate) 2 to 4 dollars; agents/electronics-core.md |
| Guitar buffer and line drivers | 1 | 1.50 | 1.00 | 1.50 | 1.00 | (Claude's estimate) three op-amps |
| MIDI input isolator | 1 | 0.40 | 0.30 | 0.40 | 0.30 | (Claude's estimate) not read |
| Charger (BQ25895) | 1 | 2.20 | 1.80 | 2.20 | 1.80 | (Claude's estimate) the page read showed no price |
| Regulators | 1 | 2.50 | 2.00 | 2.50 | 2.00 | (Claude's estimate) one line for the set |
| Battery pack: two 21700 cells, protection, from a maker that holds the shipping reports | 1 | 15.00 | 11.00 | 15.00 | 11.00 | (Claude's estimate) a name-brand cell is 7.99 dollars one-off, [page] https://www.18650batterystore.com/products/molicel-p45b |
| Small parts: resistors, capacitors, crystals, protection | 1 | 3.00 | 2.00 | 3.00 | 2.00 | (Claude's estimate) one line |
| Main board, six layers | 1 | 4.00 | 2.50 | 4.00 | 2.50 | (Claude's estimate); agents/electronics-core.md |
| Soldering the main board | 1 | 6.00 | 4.00 | 6.00 | 4.00 | (Claude's estimate); agents/electronics-core.md |
| **Sum** |  |  |  | **69.54** | **53.00** |  |

### Sockets

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Microphone socket, XLR and 6.35 mm in one (Neutrik NCJ6FA-H) | 1 | 2.30 | 2.12 | 2.30 | 2.12 | [page] https://www.masterelectronics.com/en/neutrik/ncj6fah-11967227.html |
| 6.35 mm socket, metal: instrument or line in, left out, right out, footswitch (D-048) | 4 | 1.80 | 1.50 | 7.20 | 6.00 | (Claude's estimate) not read |
| 3.5 mm socket: MIDI in, MIDI out, headphones | 3 | 0.40 | 0.30 | 1.20 | 0.90 | (Claude's estimate) not read |
| USB-C socket with protection | 1 | 0.60 | 0.40 | 0.60 | 0.40 | (Claude's estimate) not read |
| Power key | 1 | 0.30 | 0.20 | 0.30 | 0.20 | (Claude's estimate) not read |
| **Sum** |  |  |  | **11.60** | **9.62** |  |

### Boards under the keys and the hood

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Key and face board, 266 x 100 mm, four layers | 1 | 7.50 | 5.00 | 7.50 | 5.00 | (Claude's estimate) inside the ranges at [page] https://www.pcbcart.com/article/content/how-much-does-a-pcb-cost.html |
| Hood light board, 266 x 50 mm, two layers | 1 | 3.00 | 2.20 | 3.00 | 2.20 | (Claude's estimate), same page |
| Soldering both boards: about 1,500 joints | 1 | 3.00 | 2.20 | 3.00 | 2.20 | (Claude's sums) from 0.0012 to 0.0016 dollars a joint, [page] https://jlcpcb.com/help/article/pcb-assembly-price |
| Flat cables and their connectors | 1 | 0.74 | 0.49 | 0.74 | 0.49 | (Claude's estimate); agents/ui-parts.md |
| **Sum** |  |  |  | **14.24** | **9.89** |  |

### Body

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Moulded plastic shell, top and bottom, textured | 1 | 6.00 | 4.50 | 6.00 | 4.50 | (Claude's estimate) scaled from small parts at [page] https://www.teamrapidtooling.com/injection-molding-cost-1000-10000-parts-a-680.html . The spec names no material; this is the plain reading |
| Paint or soft coat | 1 | 2.25 | 1.50 | 2.25 | 1.50 | (Claude's estimate) not read |
| Screws, seal and feet | 1 | 1.00 | 0.70 | 1.00 | 0.70 | (Claude's estimate) not read |
| **Sum** |  |  |  | **9.25** | **6.70** |  |

### Building, packing and shipping

| Part | Number | Each at 1,000 | Each at 10,000 | An instrument at 1,000 | An instrument at 10,000 | Where the price comes from |
|---|---|---|---|---|---|---|
| Final assembly and test, about 70 minutes at 1,000 | 1 | 8.00 | 6.00 | 8.00 | 6.00 | (Claude's estimate) at Chinese factory rates recalled, not read; agents/keybed-and-making.md |
| Printed box, insert, cable, card | 1 | 6.50 | 3.50 | 6.50 | 3.50 | (Claude's estimate); agents/keybed-and-making.md |
| Sea freight to the United States | 1 | 3.00 | 0.50 | 3.00 | 0.50 | (Claude's sums) from 2,145 dollars a 40-foot container, [page] https://container-news.com/freightos-weekly-update-ocean-rates-tick-up-to-close-the-year-as-air-peak-fades |
| **Sum** |  |  |  | **17.50** | **10.00** |  |

## What changes in "Lean, the level key kept"

| Part | Number | Each at 1,000 | Each at 10,000 | Change at 1,000 | Change at 10,000 | What it means for the player | Where a new price comes from |
|---|---|---|---|---|---|---|---|
| Spinning disc, hub and cam (D-044) | none |  |  | -8.64 | -3.71 | Trade-off (D-050): no spun mass. The key resists speed by a magnet's drag instead, which is weaker and has no throw. |  |
| Latch and its driver (D-045) | none |  |  | -11.20 | -6.40 | Trade-off (D-050): one feel for every key. A drag is light enough on a soft tap that drums need no latch. |  |
| Drag fin and magnet (D-050) | 32 | 0.15 | 0.08 | +4.80 | +2.56 |  | (Claude's estimate) a stamped aluminium fin on the carrier and an 8 mm magnet beside it; not priced anywhere |
| Colour light with its own chip, 1.5 mm (SK6805-EC15): rings, wheel, small keys | none |  |  | -7.63 | -5.46 | Costs the player nothing (D-055), and better: these dim at 1,000 cycles a second, which a phone camera sees, and draw 50 to 95 mA while dark. |  |
| Side-lighting colour light with its own chip: key lines | none |  |  | -1.92 | -1.44 |  |  |
| Step-up to 5 volts and a switch to cut the lights' supply | none |  |  | -0.30 | -0.25 |  |  |
| Plain colour light, 1 x 1 mm: rings, wheel, small keys | 156 | 0.0128 | 0.009 | +2.00 | +1.40 |  | [page] https://www.lcsc.com/product-detail/C158099.html (lowest price shown; the 10,000 price is Claude's estimate) |
| Plain colour light, brighter package: key lines | 32 | 0.028 | 0.02 | +0.90 | +0.64 |  | (Claude's estimate) not read; the 1 mm part is too dim for a key line in sun; agents/ui-parts.md |
| Driver for 351 lights (IS31FL3741A), 29,000 cycles a second | 2 | 1.75 | 1.40 | +3.50 | +2.80 |  | [page] https://www.digikey.co.uk/en/products/detail/lumissil-microsystems/IS31FL3741A-QFLS4-TR/12675545 (1.377 pounds at 2,500; the 10,000 price is Claude's estimate) |
| Angle sensor chip (MT6701) | none |  |  | -7.04 | -4.40 | Costs the player nothing (D-055): two plain magnetic sensors a knob, read by the second processor, give the same endless turn. |  |
| Plain magnetic sensor, two a knob | 16 | 0.10 | 0.06 | +1.60 | +0.96 |  | (Claude's estimate) below the SS49E's 0.25 dollars one-off, [page] https://www.lcsc.com/product-detail/C22401868.html |
| Flat brushless motor, 32 mm (D-035) | none |  |  | -6.00 | -3.50 | Trade-off (D-052): a tapper ticks under the hand at each step, but cannot make a notch, a stop or push back. It fits the 14 mm body, which the motor does not. |  |
| Motor driver (TMC6300) | none |  |  | -2.25 | -1.80 |  |  |
| Strain gauges and their amplifier, for the press | none |  |  | -1.00 | -0.70 |  |  |
| Tapper under the wheel (D-052) | 1 | 0.60 | 0.40 | +0.60 | +0.40 |  | (Claude's estimate) not read |
| Tapper's driver (DRV2605L) | 1 | 2.30 | 1.10 | +2.30 | +1.10 |  | [page] https://www.lcsc.com/product-detail/C425927.html (lowest price shown; the 10,000 price is Claude's estimate) |
| Press sensing by a sprung gap and a magnetic sensor | 1 | 0.30 | 0.20 | +0.30 | +0.20 |  | (Claude's estimate) not read |
| Bonding the glass to the panel | none |  |  | -2.00 | -1.50 | Trade-off (Q-08): two more reflecting faces in sun. The bright panel stays. |  |
| Microphone preamp chip (THAT1512) | none |  |  | -5.00 | -4.00 | Costs the player nothing on paper (D-055): a preamp of two quiet transistors and an op-amp is in the same noise class. It costs design care. |  |
| Microphone preamp from two quiet transistors and an op-amp | 1 | 1.00 | 0.70 | +1.00 | +0.70 |  | (Claude's estimate) not read |
| Black mask and gold artwork on both boards (D-054) | 1 | 2.50 | 2.00 | +2.50 | +2.00 | The board becomes the face: this is what is seen through the glass. | (Claude's sums) gold over 30 percent of a board costs 0.90 dollars a square metre for each percent, [page] https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra |
| Moulded plastic shell, top and bottom, textured | none |  |  | -6.00 | -4.50 | Spends, not saves (D-054): metal under the palms and glass over the board. About the same money at 1,000 once tools are counted; about 12 dollars more at 10,000. |  |
| Paint or soft coat | none |  |  | -2.25 | -1.50 |  |  |
| Screws, seal and feet | 1 | 1.50 | 1.10 | +0.50 | +0.40 |  |  |
| Extruded aluminium tray, cut, machined, anodised (D-054) | 1 | 12.50 | 9.50 | +12.50 | +9.50 |  | (Claude's estimate) on a die and metal priced from [page] https://www.gabrian.com/cost-of-custom-aluminum-extrusions/ ; the machining time is a guess and could double |
| Smoked cast acrylic face, laser-cut, legends printed on its back (D-054) | 1 | 5.00 | 3.00 | +5.00 | +3.00 |  | (Claude's estimate) about 195 g of sheet and a few minutes of laser; no price found for a part this size |
| Two end cheeks, fluorescent cast acrylic (D-054) | 1 | 1.50 | 1.10 | +1.50 | +1.10 |  | (Claude's estimate); the sheet is a stock item, [page] https://www.simplyplastics.com/catalog/sheet/cast-acrylic-sheet/fluorescent-cast-acrylic-sheet/c-24/c-83/p-239 (its price did not load) |
| Strip of amplifier covering on the hood's back, name stamped in gold foil (D-054) | 1 | 2.60 | 1.60 | +2.60 | +1.60 |  | (Claude's sums) 14.85 dollars a yard, [page] https://www.tubesandmore.com/products/black ; the labour is Claude's estimate |
| Red jewel lens at the end of the bar lights (D-054) | 1 | 1.00 | 0.60 | +1.00 | +0.60 |  | (Claude's estimate) not read |
| **Sum of the changes** |  |  |  | **-18.64** | **-10.20** |  |  |

## What changes in "Lean, the key from keyboard switches", against "Lean, the level key kept"

| Part | Number | Each at 1,000 | Each at 10,000 | Change at 1,000 | Change at 10,000 | What it means for the player | Where a new price comes from |
|---|---|---|---|---|---|---|---|
| Light guide under the cap | none |  |  | -1.60 | -0.64 | Not needed: the light shines through the switch's clear housing. |  |
| Steel carrier, stamped, 10 g | none |  |  | -4.80 | -1.92 | Gone with the level key (D-004). |  |
| Flexure arm, spring steel, two a key | none |  |  | -7.68 | -2.56 | Gone with the level key: a switch slides on a stem, and a long cap needs a wire stabiliser, which can rattle. |  |
| Spring, 50 g preload | none |  |  | -1.60 | -0.64 | The switch has its own spring: 30 g as sold, other weights to order. |  |
| Click magnet, 3 x 1 mm, two a key | none |  |  | -1.60 | -0.96 | No click two thirds down, unless a switch maker builds one to order. |  |
| Damping pad, three a key | none |  |  | -1.25 | -0.67 |  |  |
| Putting the keybed together | 32 | 0.03 | 0.015 | -1.28 | -0.80 |  |  |
| Key sensing: coils in the board, their drive and multiplexers | none |  |  | -3.50 | -2.50 | Replaced by one magnetic sensor a key, as gaming keyboards read their keys at 8,000 a second. |  |
| Drag fin and magnet (D-050) | none |  |  | -4.80 | -2.56 |  |  |
| Low-profile magnetic key switch (D-051) | 32 | 0.35 | 0.22 | +11.20 | +7.04 | Trade-off (D-051): a proven switch, 3.5 mm of travel and 100 million presses, in place of the level key. Saves 60,000 to 130,000 dollars of tools. | (Claude's estimate) a third to a half of retail; Gateron's sells at about 0.80 dollars, [page] https://www.thockking.com/products/gateron-magnetic-jade-he-low-profile-lp-switches |
| Magnetic sensor under each switch | 32 | 0.10 | 0.06 | +3.20 | +1.92 |  | (Claude's estimate) below the SS49E's 0.25 dollars one-off; agents/keybed-and-making.md |
| Wire stabiliser, greased, under each white key | 19 | 0.07 | 0.04 | +1.33 | +0.76 |  | (Claude's estimate); agents/keybed-and-making.md |
| Steel plate that holds the switches | 1 | 0.96 | 0.48 | +0.96 | +0.48 |  | (Claude's estimate); agents/keybed-and-making.md |
| **Sum of the changes** |  |  |  | **-11.42** | **-3.05** |  |  |

## Paid once

| What | As proposed | Lean, the level key kept | Lean, the key from keyboard switches | Where the figure comes from |
|---|---|---|---|---|
| Tools for the keys: cap moulds, carrier and arm dies, fixtures, jigs | 135,000 to 265,000 | 93,000 to 180,000 | 30,000 to 50,000 | (Claude's estimate) 90,000 to 175,000 for the level key, 35,000 to 70,000 more for the discs, about 10,000 to 20,000 more for the latches, about 3,000 to 5,000 for a fin die; for switches, cap moulds and a plate only; agents/keybed-and-making.md |
| Tools for the body | 12,000 to 25,000 (for 10,000: 30,000 to 50,000) | 2,800 to 9,000 | 2,800 to 9,000 | (Claude's estimate) soft moulds for 1,000 and steel for 10,000, against an extrusion die, fixtures and print screens; agents/body-and-finish.md |
| Moulds for the small caps, the wheel and the light guides | 5,000 to 15,000 | 5,000 to 15,000 | 5,000 to 15,000 | (Claude's estimate) not read |
| Test fixtures for the line | 20,000 to 55,000 | 20,000 to 55,000 | 20,000 to 55,000 | (Claude's estimate); agents/keybed-and-making.md |
| Main board laid out by a design house that knows the processor | 15,000 to 40,000 | 15,000 to 40,000 | 15,000 to 40,000 | (Claude's estimate); agents/electronics-core.md |
| Radio-noise and safety testing for the United States and Europe | 8,000 to 15,000 | 8,000 to 15,000 | 8,000 to 15,000 | FCC testing 1,900 to 5,000 dollars [page, through agents/keybed-and-making.md]; the rest is Claude's estimate. A battery pack of the maker's own design would add 11,000 to 17,000, [page] https://www.epectec.com/batteries/battery-pack-certifications.html |
| **Sum, for a run of 1,000** | **195,000 to 415,000** | **143,800 to 314,000** | **80,800 to 184,000** |  |
