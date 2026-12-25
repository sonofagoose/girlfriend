# Lights, knob and wheel sensors, switches and screen: parts and prices

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

Research worker report, read on 2026-12-19. Prices in US dollars. Buying quantity = number per instrument x 1,000 or x 10,000.

Marks: [page] from a fetched page, with its URL; [search] seen only in a search result; [mine] my own arithmetic or reading; [memory] my unverified recall; "(estimate)" where no page gave a price at that quantity. Exchange rates are [memory], not read today: GBP 1 = US$1.27; CNY 7.2 = US$1; HKD 7.78 = US$1; CAD 1.38 = US$1.

A note on the "as spec" column: the spec (D-012, D-015, D-035, Q-08) asks for flicker-free lights, contactless knobs, a motor wheel and a 2.4-inch IPS panel, but it does not name parts. "As spec" below is my reading of the most direct build of those words: addressable LEDs, MT6701 sensors, a gimbal motor, low-profile mechanical switches, a bright panel bonded under anti-reflective glass.

Distributor pages that show only a "from" price (LCSC) give their largest break; I treat it as the price at the 1,000-instrument quantity, which is hundreds of thousands of LEDs or thousands of sensors, and mark it so.

## 1. Lights

Needs: 32 key RGB (line of light about 40 mm through a smoked cap), 120 knob-ring RGB at about 4.6 mm spacing, 24 wheel-ring RGB, about 12 single or RGB under chord keys, capture bar and undo, 64 white on the crest, 1 ambient light sensor. That is about 188 RGB and 64 white: about 628 LED channels (188 x 3 + 64) [mine].

| Part | Part number | Unit price, 1,000 instr. | Unit price, 10,000 instr. | Per instr. | Source, date read |
|---|---|---|---|---|---|
| Addressable RGB 1.5 mm | SK6805-EC15 (OPSCO), LCSC C2890035 | 0.0489 (LCSC "from", largest break) | 0.035 (estimate: 30% off for a factory quote at 1.9 M pieces) | 156 | https://www.lcsc.com/product-detail/C2890035.html, 2026-12-19 |
| Addressable RGB 1.1 mm | SK6805-EC10-000, LCSC C22394946 | 0.0514 (LCSC "from") | 0.037 (estimate) | alternative to the above | https://lcsc.com/product-detail/RGB-LEDs-Built-in-IC_OPSCO-Optoelectronics-SK6805-EC10-000_C22394946.html, 2026-12-19 |
| Addressable RGB 1 mm | XL-1010RGBC-WS2812B (Xinglight) | 0.114 (DigiKey HKD 0.88976 at 20,000, nearest break) | 0.10 (estimate) | alternative | https://www.digikey.hk/en/products/detail/xinglight/XL-1010RGBC-WS2812B/25672944, 2026-12-19 |
| Side-emitting addressable RGB for key lines | SK6812 side-view 4020 class | 0.06 (estimate, [memory] of LCSC listings; not read) | 0.045 (estimate) | 32 | not read |
| Plain RGB 1 x 1 mm, no chip | FC-B1010RGBT-HG (NationStar), LCSC C158099 | 0.0128 (LCSC "from") | 0.009 (estimate) | 188 in the matrix scheme | https://www.lcsc.com/product-detail/C158099.html, 2026-12-19 |
| White 0603 or 0402 LED | any | 0.004 (estimate, [memory]) | 0.003 (estimate) | 64 | not read |
| Matrix driver, 351 LEDs (117 RGB), I2C | IS31FL3741A-QFLS4-TR (Lumissil) | 1.75 (DigiKey GBP 1.37726 at 2,500) | 1.40 (estimate: DigiKey GBP 1.35063 at 5,000 = US$1.72, less a factory quote) | 2 in the matrix scheme | https://www.digikey.co.uk/en/products/detail/lumissil-microsystems/IS31FL3741A-QFLS4-TR/12675545, 2026-12-19 |
| Matrix driver, 198 LEDs (66 RGB), SPI | IS31FL3743B-QULS4-TR (Lumissil) | 1.18 (DigiKey GBP 0.93029 at 2,500) | 0.95 (estimate: GBP 0.90129 at 7,500 = US$1.14, less a quote) | 1 (white crest) in the addressable scheme | https://www.digikey.co.uk/en/products/detail/lumissil-microsystems/IS31FL3743B-QULS4-TR/9759694, 2026-12-19 |
| Matrix driver, 216 LEDs (72 RGB) | AW20216S (Awinic), LCSC C7385556 | 0.68 (LCSC "from"; 1 in stock) | 0.55 (estimate) | alternative | https://www.lcsc.com/product-detail/C7385556.html, 2026-12-19 |
| Matrix driver, 198 LEDs | LP5860 (TI) | no price shown; out of stock | - | alternative | https://www.ti.com/product/LP5860/part-details/LP5860RKPR, 2026-12-19 |
| 5 V boost and load switch for addressable LEDs | any | 0.30 (estimate) | 0.25 (estimate) | 1 | not read |
| Ambient light sensor | LTR-303ALS or VEML7700 class | 0.30 (estimate, [memory]) | 0.22 (estimate) | 1 | not read |

What matters besides price:

- Flicker. SK6805-EC15 and -EC20 run their PWM at 1 kHz [page, LCSC C2890035; JLCPCB C2890036]; SK6805-EC10 at 4 kHz [page, datasheet https://www.mikrocontroller.net/attachment/676735/SK6805-EC10-000_REV.01_EN.pdf]. A phone at a fast shutter shows bands on 1 kHz PWM; 4 kHz is better but not clean at short exposures [memory]. IS31FL3741A and IS31FL3743B run at 29 kHz [page, datasheets https://static6.arrow.com/aropdfconversion/e21cec1178a749ffdf4a660493770bb9c510cceb/is31fl3741.pdf and https://www.mouser.com/datasheet/2/198/IS31FL3743B_DS-1949553.pdf]. On D-012's "flicker-free" only the matrix drivers pass.
- Standby. Each addressable LED draws about 0.3 mA (SK6805-EC10, typical) to 0.5 mA (SK6805-EC20) when dark [page]. 156 to 188 of them draw about 50 to 95 mA, about 0.25 to 0.5 W at 5 V, doing nothing [mine]. They must sit behind a load switch that cuts their supply, and they want 5 V (EC10: 3.7 V minimum, specified at 4.5 to 5.5 V [page]) where a lithium cell gives 3.0 to 4.2 V, so a boost converter too. The matrix drivers sleep at about 1.3 uA (IS31FL3743B) to 2 uA typical (IS31FL3741A, hardware shutdown) [page]; awake but dark, 1.8 mA max (3743B) and 4.5 mA typical (3741A) [page]. They run from 2.7 to 5.5 V, so straight from the cell.
- Drivers needed. 628 channels: two IS31FL3741A (702 channels) or four IS31FL3743B (792 channels) [mine]. IS31FL3741A has four I2C addresses [page]; IS31FL3743B is SPI [page].
- Brightness. A matrix divides each LED's time: IS31FL3741A scans 9 lines, so each LED is lit at most 1/9 of the time at up to 38 mA peak, about 4 mA average [mine from the datasheet]. That is enough for knob rings. For the 32 key lines, which must read in daylight through smoked plastic, give them their own IS31FL3743B set to scan fewer lines (it allows 1/2 to 1/11 [page]): at 1/6 scan, 96 channels, about 5.8 mA average each [mine], or use larger plain RGB parts (2020 class) for the key lines. The 1 mm plain RGB read above is dim (red 12 to 35 mcd, green 15 to 55, blue 3 to 10 [page]), fine under a knob ring, too dim for a key line in sun: the key lines need a brighter package (estimate US$0.02 to 0.03 each, not read).
- Wiring. A matrix needs rows and columns routed to every LED it drives; lights spread over three boards want one driver per board, not one driver for all. Two or three drivers by board is the sound count [mine].

Cheapest sound choice: plain RGB LEDs on matrix drivers, one or two drivers per board, the key lines on their own driver at a higher duty and in a brighter package. It is cheaper and also better on two of the spec's own demands: no flicker on phone video (29 kHz against 1 to 4 kHz) and nothing drawn when dark. It costs the player nothing. It costs the design work of laying out a matrix across boards. Per instrument: about US$6.5 at 1,000 and US$4.9 at 10,000, against about US$11.6 and US$8.5 for addressable LEDs (section 6).

## 2. Knobs and wheel

### Knobs (8, each: magnet, angle sensor, push switch under, touch cap)

| Part | Part number | Unit price, 1,000 instr. | Unit price, 10,000 instr. | Per instr. | Source, date read |
|---|---|---|---|---|---|
| Magnetic angle sensor, SOP-8, I2C and SSI | MT6701CT-STD-R (MagnTek), LCSC C3003196 | 0.88 (LCSC "from"; out of stock) | 0.55 (estimate: factory quote at 90,000) | 8 (+1 for the wheel) | https://www.lcsc.com/product-detail/C3003196.html, 2026-12-19 |
| Same, QFN-16 3 x 3 | MT6701QT-STD, LCSC C2913974 | 1.26 (LCSC "from"; out of stock) | 0.70 (estimate) | alternative | https://www.lcsc.com/product-detail/C2913974.html, 2026-12-19 |
| Magnetic angle sensor | AS5600-ASOM (ams OSRAM) | 1.99 (DigiKey at 1,000; 1.90 at 3,500) | 1.60 (estimate) | alternative | https://www.digikey.com/en/products/detail/ams-osram-usa-inc/AS5600-ASOM-SOIC8-LF-T-RDP/4914333, 2026-12-19 (marked discontinued at DigiKey) |
| 3D Hall sensor, four factory I2C addresses | TMAG5273 (TI) | no price without a login | - | alternative | https://www.ti.com/product/TMAG5273, 2026-12-19 |
| Diametric NdFeB disc magnet, about 6 x 2.5 mm | any | 0.08 (estimate, [memory]) | 0.05 (estimate) | 9 | not read |
| Push switch under the knob (4 mm SMD tactile) | any | 0.05 (estimate) | 0.03 (estimate) | 8 | not read |
| Knob axle bushing or small bearing | any | 0.15 (estimate) | 0.10 (estimate) | 8 | not read |
| Touch sensing | the main microcontroller's own touch pins, copper or conductive paint in the cap, a spring contact | 0 (chip) + 0.03 a contact (estimate) | 0.02 (estimate) | 8 | not read |
| Mechanical encoder with push, 24 detents | PEC11R-4220K-S0024 (Bourns) | 1.50 (DigiKey at 1,050) | 1.30 (estimate) | alternative | https://www.digikey.com/en/products/detail/bourns-inc/PEC11R-4220K-S0024/6164059, 2026-12-19 (stored copy of 2026-10-20) |
| Mechanical encoder, 24 detents, no push | EC12E2420301 (Alps) | 1.75 (DigiKey Canada CAD 2.41205 at 1,000) | 1.50 (estimate) | alternative | https://www.digikey.ca/en/products/detail/alps-alpine/EC12E2420301/21721603, 2026-12-19 |
| Cheap Chinese EC11-type encoder with push | various | 0.25 (estimate, [memory]) | 0.18 (estimate) | alternative | not read |
| Optical encoder | Bourns EM14, Grayhill 62A | not read; [memory] several dollars to over US$10 | - | alternative | not read |

Notes:
- Bus addresses. AS5600 has one fixed I2C address (0x36) [memory]; MT6701 also has one fixed I2C address [memory]. Nine on one I2C bus need an I2C multiplexer (about US$0.50, estimate) or, better, MT6701's SSI (an SPI-like read) with one chip-select line each [page: SSI listed for MT6701CT]. TMAG5273 offers four factory addresses and a register to set more [page], but it is a 3D Hall sensor, less suited to a clean angle than a purpose-made angle chip [memory].
- Mechanical encoders are rated about 30,000 turns (PEC11R, EC12E: 30K cycles minimum) [page], which the spec already cites (S-08). They stand taller (a shafted EC11 body is about 6.5 mm plus its shaft [memory]) and wobble; a contactless knob can be as low as its magnet and bushing.
- No catalogue thumb-roller with detents was searched: D-034 has already replaced the voicing roller with two keys, so it is no longer in the spec.

### The wheel (44 mm)

| Part | Part number | Unit price, 1,000 instr. | Unit price, 10,000 instr. | Per instr. | Source, date read |
|---|---|---|---|---|---|
| Flat 32 mm brushless gimbal motor | SmartKnob-type motor | 6.00 (estimate; the spec cites US$45.95 one-off retail, S-29) | 3.50 (estimate) | 1 | not read today |
| Three-phase driver | TMC6300-LA (Analog Devices) | 2.25 (DigiKey GBP 1.77061 at 2,940) | 1.80 (estimate) | 1 | https://www.digikey.co.uk/en/products/detail/analog-devices-inc-maxim-integrated/TMC6300-LA/18693469, 2026-12-19 |
| Angle sensor | MT6701 (the ninth, counted above) | - | - | - | - |
| Strain gauges and amplifier, or a Hall sensor reading a sprung gap | thin-film gauges with an HX711-class amplifier; or a linear Hall sensor | 1.00 (estimate) | 0.70 (estimate) | 1 set | not read |
| Thin bearing, about 20 x 27 x 4 mm | 6704-class | 0.60 (estimate) | 0.40 (estimate) | 1 | not read |
| Option (b): linear resonant actuator | coin or bar LRA | 0.60 (estimate) | 0.40 (estimate) | 1 | not read |
| Option (b): haptic driver | DRV2605LDGST (TI), LCSC C425927 | 2.30 (LCSC "from"; 220 in stock); TI shows no price without login | 1.10 (estimate, [memory] of TI's 1ku list near US$1) | 1 | https://www.lcsc.com/product-detail/C425927.html, 2026-12-19 |
| Option (b): DA7280 (Renesas) | DA7280 | not read | - | alternative | not read |
| Option (b): press sensing by FSR or sprung-gap Hall sensor | any | 0.30 (estimate) | 0.20 (estimate) | 1 | not read |

Per instrument: motor wheel about US$9.85 at 1,000 and US$6.40 at 10,000; tapper wheel about US$3.80 and US$2.10; plain wheel with no feel, US$0.90 and US$0.60 [mine, from the estimates above].

Cheapest sound choice, knobs: keep contactless. MT6701 read over SSI, a magnet in each knob, the main processor's own touch pins, a small tactile switch under each. About US$9.5 a set of eight at 1,000, US$6.0 at 10,000. Cheap mechanical encoders would save about US$3.5 a set at 10,000 but bring back the 30,000-turn life the spec chose to escape, a taller stack and a wobble. Not worth it on a knob that is played.

Cheapest sound choice, wheel: there is no cheap way to keep D-035's feel. The motor is about US$6.40 at 10,000; the tapper (LRA and DRV2605L) about US$2.10 and saves about US$4.30, but it only buzzes a tick: it cannot make a real notch, a stop at the end of a range or push-back, and the wheel spins free between ticks. That is a proposal with its trade-off, not a quiet change. The motor's real price at volume is the biggest unknown here; it needs a quote.

## 3. Switches

About 13 small keys: 8 chord keys 11 mm wide at 12 mm pitch, 2 function keys, undo, a capture bar on two switches: 14 switches [mine].

| Part | Part number | Unit price, 1,000 instr. | Unit price, 10,000 instr. | Per instr. | Source, date read |
|---|---|---|---|---|---|
| Low-profile mechanical switch | Kailh Choc V1 | 0.22 (estimate; retail US$0.60 one-off at keeb.io) | 0.16 (estimate) | 14 | https://keeb.io/products/kailh-choc-low-profile-switches-v1, 2026-12-19 (50 gf linear, 60 gf tactile [page]; travel and life not stated there) |
| Low-profile mechanical switch | Kailh Choc V2, Gateron low profile | not read | - | alternative | not read |
| SMD tactile switch with separate cap, quality (Alps, C&K, Omron) | Alps SKRP, C&K PTS526 class | 0.08 (estimate, [memory]) | 0.06 (estimate) | 14 | not read |
| SMD tactile switch, Chinese | TS-1187A class | 0.015 (estimate, [memory]) | 0.01 (estimate) | alternative | not read |
| Metal dome array (custom sheet) | any | 0.04 a dome (estimate) plus tooling a few hundred dollars (estimate) | 0.03 (estimate) | alternative | not read |
| Silicone rubber keypad with carbon pills | custom | 0.50 a pad (estimate) plus tooling US$1,500 to 4,000 (estimate) | 0.30 (estimate) | alternative | not read |

Notes:
- Fit. Choc V1 is about 15 x 15 mm across its body [memory]; at 12 mm pitch eight of them will not sit in a row. Gateron low profile is about the same [memory]. Low-profile mechanical switches only fit if the chord keys widen or the switches stagger in two rows. Small tactile switches (4 to 6 mm) fit with room.
- Feel. Choc V1: about 3 mm travel, 50 million presses [memory]. A tactile switch: 0.2 to 0.3 mm travel, 100,000 to 1,000,000 presses [memory]: a short, firm click. A rubber pad: 1 to 1.5 mm, soft, about a million presses [memory].
- Caps are moulded parts and belong in the enclosure worker's sums.

Cheapest sound choice: good tactile switches (Alps or C&K class) under moulded caps on a keel or hinge: about US$1.1 a set of 14 at 1,000, US$0.8 at 10,000, against about US$3.1 and US$2.2 for Choc. They fit the 12 mm pitch where Choc does not. They cost travel: a short click, not a key that sinks. Below 1,000 instruments the rubber pad's tooling outweighs its unit price; at 10,000 it is about the same as tactile switches and feels softer and cheaper to many hands [memory].

## 4. Screen

Spec: 2.4-inch, 320 x 240, IPS, 80 degrees all round; daylight is open (Q-08).

| Part | Part number | Unit price, 1,000 instr. | Unit price, 10,000 instr. | Per instr. | Source, date read |
|---|---|---|---|---|---|
| Standard 2.4-inch 320 x 240, SPI, ST7789, "full angle" | HS24CG003-ARX (HS), LCSC C5329583 | 2.51 (LCSC "from"; 173 in stock) | 2.20 (estimate) | 1 | https://www.lcsc.com/product-detail/C5329583.html, 2026-12-19 |
| Same class | HS24S010B (HS), LCSC C5329587 | 3.76 (LCSC "from") | 3.20 (estimate) | alternative | https://www.lcsc.com/product-detail/C5329587.html, 2026-12-19 |
| Bright 2.4-inch IPS, 1,000 nits, RGB and SPI, ST7789VI | AFY240320B0-2.4INTH (Orient Display) | 8.61 (DigiKey China CNY 70.09053 at 1,000, which includes 13% VAT; CNY 62.03 without) | 6.50 (estimate) | 1 | https://www.digikey.cn/en/products/detail/orient-display/AFY240320B0-2-4INTH/26682062, 2026-12-19 |
| Bright 2.4-inch IPS, 1,200 nits, parallel or 3-wire SPI | NHD-2.4-240320AF-CSXP (Newhaven), outline 42.8 x 59.91 x 2.55 mm | 13.94 shown, no breaks; quantity price by asking | - | alternative | https://newhavendisplay.com/2-4-inch-high-brightness-ips-tft-without-touchscreen, 2026-12-19 |
| Bright 2.4-inch IPS, 850 nits | CFAF240320A0-024SN (Crystalfontz) | 14.20 at 1,000 (the spec's own source S-30; not re-read) | - | alternative | spec S-30 |
| "Sunlight readable" 2.4-inch IPS, MCU and RGB | E24GA-I-CW850-R (Focus) | 16.20 at 100 (DigiKey marketplace; nearest break) | - | alternative | https://www.digikey.com/en/products/detail/focus-lcds/E24GA-I-CW850-R/17284369, 2026-12-19 |
| Cover: acrylic lens, printed black border | custom | 0.25 (estimate) | 0.15 (estimate) | 1 | not read |
| Cover: 0.7 mm strengthened glass, printed border | custom | 0.80 (estimate) | 0.60 (estimate) | 1 | not read |
| Anti-reflective coating on the cover | - | +0.50 (estimate) | +0.35 (estimate) | 1 | not read |
| Anti-glare etch instead | - | +0.30 (estimate) | +0.20 (estimate) | alternative | not read |
| Optical bonding (OCA or liquid) | - | +2.00 (estimate) | +1.50 (estimate) | 1 | not read |
| 2.0-inch 320 x 240 IPS, for comparison | ST7789 class | 2.00 (estimate, [memory]) | 1.70 (estimate) | - | not read |
| 2.8-inch 320 x 240 IPS, for comparison | ILI9341 or ST7789 class | 3.30 (estimate, [memory]) | 2.80 (estimate) | - | not read |

Notes:
- The LCSC HS panels do not say "IPS" on the page; they say "full angle" [page]. Their datasheets need reading before they count as IPS.
- The bright panels drive their backlight harder: more battery when the screen is up full. An ambient sensor (section 1) keeps that to daylight.
- The Newhaven outline, 42.8 x 59.91 mm, agrees with the 58.5 to 60.3 mm glass width in D-037 [page; mine].
- Bonding removes the air gap's two reflecting surfaces; with an AR cover it is what makes a bright panel read in sun [memory]. Unbonded, a bright panel still beats a standard one.

Cheapest sound choice: a standard IPS panel behind strengthened glass with an AR coat, unbonded: about US$3.8 at 1,000 and US$3.2 at 10,000, against about US$11.9 and US$8.9 for a 1,000-nit panel bonded under AR glass. It costs the screen in sun; the spec already says nothing should depend on the screen in full sun (Q-08), so this holds if that stays true. A middle way: the bright panel unbonded under AR glass, about US$9.9 and US$7.5.

## 5. Connectors

Three boards (keybed, light-and-knob board, main board) joined by flat cables.

| Part | Part number | Unit price, 1,000 instr. | Unit price, 10,000 instr. | Per instr. | Source, date read |
|---|---|---|---|---|---|
| 0.5 mm FPC connector, 24 to 40 pins | Hirose FH12 class or Chinese equivalent | 0.12 (estimate, [memory]) | 0.08 (estimate) | 4 | not read |
| FFC flat cable, 0.5 mm, short | any | 0.08 (estimate) | 0.05 (estimate) | 2 | not read |
| Panel FPC connector (if the panel's tail does not solder) | - | 0.10 (estimate) | 0.07 (estimate) | 1 | not read |
| Board-to-board stacking pair (alternative to FFC) | Hirose DF40 class | 0.60 a pair (estimate, [memory]) | 0.45 (estimate) | alternative | not read |

Per instrument about US$0.74 at 1,000 and US$0.49 at 10,000 [mine].

## 6. Sums for this scope (per instrument, US$; all rows lean on estimates, see each table)

| Group | As spec, 1,000 | As spec, 10,000 | Cheapest sound, 1,000 | Cheapest sound, 10,000 |
|---|---|---|---|---|
| Lights (spec: addressable LEDs, a matrix driver for the white crest, boost and switch, light sensor; cheapest: plain LEDs on 2 IS31FL3741A, light sensor) | 11.59 | 8.51 | 6.47 | 4.90 |
| Knobs (8 MT6701, magnets, bushings, push switches, touch contacts; same in both) | 9.52 | 6.00 | 9.52 | 6.00 |
| Wheel (spec: motor, TMC6300, strain gauges, bearing; cheapest: LRA, DRV2605L, FSR, bearing) | 9.85 | 6.40 | 3.80 | 2.10 |
| Switches (spec: 14 Choc V1; cheapest: 14 quality tactile) | 3.08 | 2.24 | 1.12 | 0.84 |
| Screen (spec: 1,000-nit panel, AR glass, bonded; cheapest: standard IPS, AR glass, unbonded) | 11.91 | 8.95 | 3.81 | 3.15 |
| Connectors | 0.74 | 0.49 | 0.74 | 0.49 |
| Total | 46.69 | 32.59 | 25.46 | 17.48 |

Workings [mine]:
- Lights as spec, 1,000: 156 x 0.0489 + 32 x 0.06 + 64 x 0.004 + 1.18 + 0.30 + 0.30 = 7.63 + 1.92 + 0.26 + 1.18 + 0.30 + 0.30 = 11.59. At 10,000: 156 x 0.035 + 32 x 0.045 + 64 x 0.003 + 0.95 + 0.25 + 0.22 = 5.46 + 1.44 + 0.19 + 0.95 + 0.25 + 0.22 = 8.51.
- Lights cheapest, 1,000: 188 x 0.0128 + 64 x 0.004 + 2 x 1.75 + 0.30 = 2.41 + 0.26 + 3.50 + 0.30 = 6.47. At 10,000: 188 x 0.009 + 64 x 0.003 + 2 x 1.40 + 0.22 = 1.69 + 0.19 + 2.80 + 0.22 = 4.90. The brighter key-line package (32 x about 0.015 more) and a third driver if the boards need one would add about US$0.5 to 1.7.
- Knobs, 1,000: 8 x (0.88 + 0.08 + 0.05 + 0.15 + 0.03) = 9.52. At 10,000: 8 x (0.55 + 0.05 + 0.03 + 0.10 + 0.02) = 6.00.
- Wheel, motor: 6.00 + 2.25 + 1.00 + 0.60 = 9.85; 3.50 + 1.80 + 0.70 + 0.40 = 6.40. Tapper: 0.60 + 2.30 + 0.30 + 0.60 = 3.80; 0.40 + 1.10 + 0.20 + 0.40 = 2.10. The wheel's angle sensor and magnet (the ninth) are counted only once; the knob row's sums cover eight, so add about US$1.0 at 1,000 and US$0.6 at 10,000 to both wheel columns for the ninth.
- Switches: 14 x 0.22 = 3.08; 14 x 0.16 = 2.24; 14 x 0.08 = 1.12; 14 x 0.06 = 0.84.
- Screen as spec: 8.61 + 0.80 + 0.50 + 2.00 = 11.91; 6.50 + 0.60 + 0.35 + 1.50 = 8.95. Cheapest: 2.51 + 0.80 + 0.50 = 3.81; 2.20 + 0.60 + 0.35 = 3.15.

The cheapest column saves about US$21 an instrument at 1,000 and US$15 at 10,000. Of that, the lights (about US$3.6 to 5.1) and the switches (about US$1.4 to 2.0) cost the player nothing, and the lights' change is better on flicker and standby; the wheel (about US$4.3 to 6.1) and the screen (about US$5.8 to 8.1) are trade-offs that need the owner's say. Add about US$1.0 (1,000) or US$0.6 (10,000) to every column for the wheel's angle sensor and magnet.

## 7. What I could not read, and what I am least sure of

- LCSC pages gave only a "from" price, no break table, to my reader. I treated "from" as the largest break. Several parts read were out of stock (MT6701 both packages, LP5860) or nearly so (AW20216S: 1).
- TI's pages (LP5860, TMAG5273, DRV2605L) show no price without a login; I did not log in.
- The buydisplay.com page failed to load; not retried elsewhere.
- Not read at all, priced by estimate: side-emitting addressable LEDs, white LEDs, IS31FL3743A, HT16D33, the gimbal motor at volume, magnets, bearings, strain gauges, FSRs, LRAs, DA7280, Choc V2 and Gateron, tactile switches, dome arrays, rubber keypads, cover glass, AR and AG treatments, optical bonding, 2.0-inch and 2.8-inch panels, Crystalfontz and Riverdi and Displaytech pages, FPC connectors and cables, Bourns EM14, Grayhill 62A, light sensors.
- Least sure: the gimbal motor at volume (US$3.50 to 6.00 is a guess; it drives the wheel's whole cost); optical bonding's price at this size; whether the cheap HS panels are true IPS with 80 degrees all round; how much brighter a key line needs to be through a smoked cap in daylight, and so which LED package the key lines need; the exchange rates, which I did not read today.
- Fit claims from memory to check: Choc V1 body about 15 x 15 mm (so it will not sit at 12 mm pitch); MT6701 and AS5600 each have one fixed I2C address.

## Appendix: raw notes as read

### A1. Lights


- FC-B1010RGBT-HG (NationStar), plain RGB 1 x 1 x 0.85 mm, no chip: LCSC C158099 "from" US$0.0128; R 12 to 35, G 15 to 55, B 3 to 10 mcd [page] https://www.lcsc.com/product-detail/C158099.html (stored copy 2026-10-30).

- SK6805-EC15 (OPSCO), 1.5 x 1.5 x 0.65 mm addressable RGB, LCSC C2890035: "from" US$0.0489 (no break table shown to my reader), 234,030 in stock; PWM 1 kHz [page] https://www.lcsc.com/product-detail/C2890035.html (read 2026-12-19, a stored copy of 2026-12-16).
- SK6805-EC20 (2.0 mm): quiescent 0.5 mA, PWM 1 kHz [page] https://jlcpcb.com/partdetail/OPSCOOptoelectronics-SK6805EC20/C2890036
- SK6805-EC10-000, 1.1 x 1.1 x 0.33 mm addressable RGB, LCSC C22394946: "from" US$0.0514; PWM 4 kHz [page] https://lcsc.com/product-detail/RGB-LEDs-Built-in-IC_OPSCO-Optoelectronics-SK6805-EC10-000_C22394946.html ; datasheet: static IDD 0.3 mA typ, VDD 3.7 to 5.5 V (spec at 4.5 to 5.5 V) [page] https://www.mikrocontroller.net/attachment/676735/SK6805-EC10-000_REV.01_EN.pdf
- XL-1010RGBC-WS2812B (Xinglight, 1 x 1 mm addressable), DigiKey HKD 1.09235 at 4,000; 1.03778 at 8,000; 0.98588 at 12,000; 0.93657 at 16,000; 0.88976 at 20,000 [page] https://www.digikey.hk/en/products/detail/xinglight/XL-1010RGBC-WS2812B/25672944 . At HKD 7.78 to US$1 (rate: [memory], the HKD peg band is 7.75 to 7.85): US$0.140 at 4,000, US$0.114 at 20,000 [mine].
- IS31FL3743B (Lumissil, SPI, 18 x 11 = 198 LEDs = 66 RGB, QFN-40 5 x 5): DigiKey UK GBP 0.93029 at 2,500; 0.91096 at 5,000; 0.90129 at 7,500 [page] https://www.digikey.co.uk/en/products/detail/lumissil-microsystems/IS31FL3743B-QULS4-TR/9759694 . Datasheet: PWM 29 kHz; shutdown about 1.3 uA; 1.8 mA max quiescent with LEDs off; 2.7 to 5.5 V [page] https://www.mouser.com/datasheet/2/198/IS31FL3743B_DS-1949553.pdf
- IS31FL3741A (Lumissil, I2C, 39 x 9 = 351 LEDs = 117 RGB, QFN-60 7 x 7): DigiKey UK GBP 1.37726 at 2,500; 1.35063 at 5,000 [page] https://www.digikey.co.uk/en/products/detail/lumissil-microsystems/IS31FL3741A-QFLS4-TR/12675545 . Datasheet: PWM 29 kHz; hardware shutdown 2 uA typ, 5 uA max; 4.5 mA typ with LEDs off but running; 4 I2C addresses [page] https://static6.arrow.com/aropdfconversion/e21cec1178a749ffdf4a660493770bb9c510cceb/is31fl3741.pdf
- AW20216S (Awinic, 18 x 12 = 216 LEDs = 72 RGB): LCSC "from" US$0.6822, 1 in stock [page] https://www.lcsc.com/product-detail/C7385556.html ; PWM frequency not on that page.
- TI LP5860 (18 x 11 = 198 dots, 66 RGB): TI page shows no price, out of stock; standby 10 uA max, shutdown 1 uA max [page] https://www.ti.com/product/LP5860/part-details/LP5860RKPR
- GBP to USD: 1.27 (rate: [memory], not read today).


### A2. Knobs and wheel


- MT6701QT-STD (MagnTek), QFN-16 3 x 3, I2C: LCSC C2913974 "from" US$1.2558, out of stock [page] https://www.lcsc.com/product-detail/C2913974.html
- MT6701CT-STD-R, SOP-8, I2C and SSI: LCSC C3003196 "from" US$0.8819, out of stock [page] https://www.lcsc.com/product-detail/C3003196.html
- AS5600-ASOM (ams OSRAM), SOIC-8: DigiKey US$1.99363 at 1,000; 1.89728 at 3,500 (reel); marked discontinued at DigiKey [page] https://www.digikey.com/en/products/detail/ams-osram-usa-inc/AS5600-ASOM-SOIC8-LF-T-RDP/4914333 . Single fixed I2C address 0x36 [memory]; the AS5600L lets the address be changed [memory].
- TMAG5273 (TI), 3D Hall, SOT-23-6: four factory I2C addresses plus a register to set others; sleep 5 nA; no price shown without a login [page] https://www.ti.com/product/TMAG5273
- PEC11R-4220K-S0024 (Bourns), 24 detents, push switch: DigiKey US$1.49989 at 1,050 (tray); rotational life 30,000 cycles minimum [page] https://www.digikey.com/en/products/detail/bourns-inc/PEC11R-4220K-S0024/6164059 (stored copy 2026-10-20).
- EC12E2420301 (Alps), 24 detents, no push switch: DigiKey Canada CAD 2.41205 at 1,000 (about US$1.75 at CAD 1.38 to US$1, rate [memory]); life 30,000 cycles min [page] https://www.digikey.ca/en/products/detail/alps-alpine/EC12E2420301/21721603


