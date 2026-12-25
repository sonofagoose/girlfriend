# Core electronics: processor, power, audio and connectors

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

Research worker report. Read 2026-12-19. Prices in US dollars unless stated.
Marks: [page] read on the page given (the URL is in the table or the source log); [search] seen only in a search result; [mine] my own sums or reading that no source states, the spec's "(Claude's sums)"; [memory] my unverified recall; "(estimate)" an unpriced guess, the spec's "(Claude's estimate)".
Rates used: 1 CNY = $0.139 (7.2 CNY to the dollar); 1 SGD = $0.77. Both [memory], not read today.

A warning that colours every price here: memory chips have roughly doubled in price since late 2025 [search: The Register, Nov 2025; DigiKey blog, Jan 2026]. Raspberry Pi raised every Compute Module 4 and 5 with 2 GB or more on 2 Feb 2026, by $10 (2 GB), $15 (4 GB) and $30 (8 GB) [page]. The Luckfox Core3566 module launched "for $24 and up" in 2023 [search: cnx-software] and now lists at $77.99 to $125.99 [page]. On a 2026 board the memory, not the processor, is the dearest chip: on LCSC's RK3576 board of Feb 2026 the LPDDR5 cost 260 CNY against 141 CNY for the processor [page].

LCSC and JLCPCB pages give only a "from" price in the copy the fetch tool sees, with no quantity table. I report that figure as the price at LCSC's largest break and mark the 1,000 and 10,000 figures built on it "(estimate)".

## 1. Processor (Q-07)

**Verdict.** A Rockchip RK3566 (four Cortex-A55 at 1.8 GHz) placed on the main board with Rockchip's RK817 power chip, 1 GB of LPDDR4 and 8 GB of eMMC, sleeping in suspend-to-RAM between sessions so it wakes in about a second. Build and test on an RK3566 module in the Compute Module 4 footprint first; ship chip-down at 1,000 and at 10,000.
**The gate.** Before this is canon, run Sonido's worst case (five eight-voice synths, seven rigs and the master, each with a reverb) on a cheap RK3566 board. If it does not fit in three of the four cores, step up to the RK3576 (eight cores), not to a Raspberry Pi.

### What the instrument asks, in numbers [mine]

- Synth load. On the RK3326 (Cortex-A35, 1.5 GHz) Sonido's eight-voice synth took 71 to 377 µs for four notes per 128-frame block, against a 2,667 µs budget (as earlier sessions read the engine's README; not re-checked). Worst case, eight voices on all five synth tracks: about 377 x 2 x 5 = 3.8 ms per block on an A35, or about 1.4 A35 cores. An A55 at 1.8 GHz is roughly 1.5 to 2 times an A35 at 1.5 GHz [memory], so about 0.7 to 1 A55 core.
- Effects load. On the Daisy Seed (Cortex-M7, 480 MHz) the reverb takes 62% of a 32-sample block (667 µs), so about 413 µs per 32 samples, or about 1.65 ms per 128 frames. An A55 at 1.8 GHz with NEON is perhaps 2 to 3 times an M7 at 480 MHz on such code [memory, rough]. Eight reverbs (seven rigs and the master) then take about 4.4 to 6.6 ms per 128-frame block: 1.7 to 2.5 A55 cores.
- Total worst case: about 2.4 to 3.5 of the RK3566's four cores. That fits, but not with room for the screen, the loops and Linux if the top of the range is true. Shared send effects (one reverb fed by all tracks) would cut the effects line by most of its size. The RK3326 (four A35) would not carry the worst case; the RK3576 (four A72-class big cores at 2.2 GHz and four A53 [memory]) carries it easily.
- Memory. A 16-bar stereo loop at 60 BPM lasts 64 s; at 48 kHz in 32-bit floats that is 384 kB/s, so 24.6 MB a loop; with one undo, 49 MB; two loops about 98 MB. Linux about 150 MB, Sonido well under 100 MB. So 512 MB would do and 1 GB is ample; 2 GB buys nothing the spec asks for today.
- Latency. A real-time Linux kernel driving ALSA directly with two 64-frame periods at 48 kHz gives 2.7 ms of buffering; with the codec's filters (about 1 ms) and a 0.125 ms key scan, key-to-sound is about 4 to 5 ms, well under the 10 ms asked [mine; the period size is a common setting, not measured here].

### The candidates

| Option | Part | Price at 1,000 | Price at 10,000 | Memory | Board skill | Start-up and wake | Power at load | On sale until |
|---|---|---|---|---|---|---|---|---|
| (a) chip-down | Rockchip RK3326, 4 x A35 1.5 GHz | $5.95 (LCSC C5182195 "from", out of stock; stored copy 2026-10-26) [page] | $5.50 (estimate) | LPDDR3 or DDR3, external | DDR routing, 6 layers [memory] | cold boot several seconds; suspend works on RK3326 handhelds [memory] | about 1.5 W (estimate) | 2018 part, out of stock at LCSC: a warning |
| (a) chip-down | Rockchip RK3566, 4 x A55 1.8 GHz | $11 (estimate; LCSC lists it as C2943786 but no price was readable) | $9 (estimate) | LPDDR4/4X, external | DDR4 routing, 6 layers, 0.65 mm BGA-565 [memory] | cold boot about 3 to 8 s, trimmable; suspend-to-RAM about 1 s to wake [memory; must be proved] | 1.5 to 2.5 W (estimate) | not stated by Rockchip on any page I read |
| (a) chip-down | Rockchip RK3576, 4 x A72 + 4 x A53 | $19.63 (141.25 CNY, LCSC board BOM, batch of 1,170) [page] | $17 (estimate) | LPDDR4/4X/5 | 8 layers likely, FCCSP-698 (estimate) | as RK3566 [memory] | 2.5 to 4 W (estimate) | not stated |
| (a) power chip | Rockchip RK817-5: power rails, charger, fuel gauge, RTC, audio codec | $1.54 (LCSC C5179490 "from") [page] | $1.30 (estimate) | | QFN-68 | power key and suspend handling | | |
| (b) module | Raspberry Pi CM4 (4 x A72 1.5 GHz) | from $41.25 (cheapest variant, list price; no public volume price) [page] | same (estimate: Raspberry Pi does not publish volume discounts [memory]) | 1 to 8 GB on board | 4 layers is enough on the carrier; two 100-pin connectors | cold boot about 8 to 15 s [memory]; no supported suspend-to-RAM [memory] | 3 to 5 W (estimate) | at least January 2034 [page] |
| (b) module | Raspberry Pi CM5 (4 x A76 2.4 GHz) | from $67.50 [page] | same (estimate) | 2 to 16 GB | as CM4 | as CM4 [memory] | 4 to 7 W (estimate) | at least January 2036 [page] |
| (b) module | Luckfox Core3566 (RK3566, CM4 footprint) | $77.99 to $125.99 one-off; no volume price [page] | $45 to $55 (estimate: Rockchip modules usually halve at volume) | 2 or 4 GB | as CM4 | as RK3566 | as RK3566 | no commitment on the page [page] |
| (c) crossover | STM32MP135 (one A7 at 1 GHz) | $7.59 at 714 (DigiKey) [page] | $6.50 (estimate) | external DDR3L | DDR routing | Linux | about 0.5 W (estimate) | ST's 10-year programme [memory] |
| (c) microcontroller | STM32H743 (M7, 480 MHz), two of them, with 64 MB SDRAM | $9 to $12 each (estimate; DigiKey page read showed no price, maker lead time 52 weeks) [page for lead time] | $8 each (estimate) | 1 MB inside; SDRAM about $4 (estimate) | 4 layers | on and playing in under 0.3 s [memory] | about 0.5 W each (estimate) | ST's 10-year programme [memory] |
| (c) microcontroller | NXP i.MX RT1176 (M7 at 1 GHz + M4) | $12 to $16 (estimate; not read) | $11 (estimate) | 2 MB inside, SDRAM outside | 4 to 6 layers | under 0.3 s | about 1 W (estimate) | NXP longevity programme [memory] |

The STM32MP135 is out: one A7 core is weaker than one A55, so it cannot carry seven tracks. STM32MP2 (two A35 at 1.5 GHz) [memory] is weaker than the RK3326 for this load.

### What comparable instruments use (all [memory] unless marked)

- Ableton Move: a Raspberry Pi Compute Module 4 [search: a Raspberry Pi item titled "Raspberry Pi Compute Module is the brain of Ableton Move"; iFixit's teardown names no chips [page]].
- Ableton Push 3 standalone: an Intel x86 processor running Linux; its slow start is a known complaint.
- Akai MPC Live and One: Rockchip application processors (RK3288 in the first generation, a newer Rockchip in later ones) running Linux.
- Synthstrom Deluge: Renesas RZ/A1L, one Cortex-A9 with no Linux; on in about a second.
- Polyend Tracker: NXP i.MX RT1062 (Cortex-M7, 600 MHz), no Linux.
- Electrosmith Daisy: STM32H750 (M7, 480 MHz) with 64 MB SDRAM.
- Teenage Engineering OP-1: an Analog Devices Blackfin DSP; the OP-1 Field: not known to me.
- Novation Circuit, Elektron, the Orchid: not known to me; not read.
The pattern: makers who chose a microcontroller or a bare A9 (Deluge, Polyend, Daisy) get instant-on; makers who chose Linux (Push 3, MPC, Move) get depth and slow starts. Suspend-to-RAM on a Rockchip part is the way to have both.

### Recommendation

- At 1,000: chip-down RK3566 with RK817 and 1 GB LPDDR4, if a design house with Rockchip reference layouts does the board (estimate: $15,000 to $40,000 of design work and two spins). The core chips then cost about $27 (estimate) against $45 to $70 for a module, a saving of $18,000 to $43,000 on 1,000 units [mine]: about break-even at 1,000, and the RK817 brings charger, fuel gauge and suspend in one $1.54 chip. If no such house is found, ship on a CM4-footprint RK3566 module; never on a Raspberry Pi module, because it has no supported suspend and so cannot be instant-on.
- At 10,000: the same chips; the saving becomes $180,000 to $430,000 [mine]. Consider the RK3576 only if the gate above fails.
- The cheapest sound alternative: two STM32H743 with SDRAM (about $25 of chips, estimate). It plays instantly and draws about a third of the power, but carries perhaps a third to a half of the RK3566's DSP (estimate), so the rigs would have to be thinner: fewer reverbs, fewer voices. That takes something from how it sounds, so it is a trade-off to spell out, not a quiet cut.

## 2. Second processor for keys, knobs and lights

**Verdict.** Raspberry Pi RP2350A: $0.80 on a 3,400 reel [page]. Linked to the main processor by SPI with an interrupt line, it also lights the keys and screen splash within 50 ms of the power key, so the instrument looks awake while Linux resumes.

| Part | Price | At 1,000 | At 10,000 | Notes |
|---|---|---|---|---|
| RP2350A (2 x M33 or RISC-V, 150 MHz, QFN-60) | $0.80 (3,400 reel), $0.90 (500 reel), post of 17 Mar 2025 [page] | $0.90 | $0.80 | needs a QSPI flash, $0.30 to $0.40 (estimate); PIO blocks can drive LED chains and read sensors at 8 kHz |
| RP2040 (2 x M0+, 133 MHz) | $0.70 (3,400 reel) [page] | $0.80 | $0.70 | enough for scanning; less headroom for velocity maths on 32 keys at 8 kHz |
| STM32G474 (M4F, 170 MHz, fast ADCs, HRTIM) | not read | $3.50 (estimate) | $3.00 (estimate) | choose it only if key sensing ends up analogue (ADC) rather than through inductive-sensing chips |
| ESP32-S3 | not read | $2.00 (estimate) | $1.70 (estimate) | carries a radio the spec does not want; no |

Link: SPI at 10 to 20 MHz with a "data ready" line is simple and has microsecond latency; a 32-key frame of velocity, release and pressure is under 200 bytes [mine]. USB between the two is possible but adds a hub and enumeration time. The key sensing itself (D-011's coils) needs inductive-sensing front ends, for example eight four-channel chips, which belong to the keys' own cost line, not to this core (not priced here).

## 3. Audio path

**Verdict.** A TI TLV320AIC3204 codec ($1.10 [page]) with a THAT1512 microphone preamp (about $5.15 at 500 [page]) in front of it, a JFET op-amp buffer for the guitar, and op-amp line drivers. That gives a microphone input about 15 dB quieter than any codec's own preamp, which is the difference a live vocal through a PA can hear.
**Cheapest sound path:** an ES8388 codec ($0.557 [page]) using its own microphone preamp, with the RK817's codec on headphones. Fine for line and guitar; audible hiss on a quiet singer with the PA turned up.

### Parts

| Function | Part | At 1,000 | At 10,000 | Per instrument | Source |
|---|---|---|---|---|---|
| Codec, 2 in 2 out, headphone driver inside | TI TLV320AIC3204IRHBR | $1.10 (LCSC C24109 "from") [page] | $1.00 (estimate) | 1 | lcsc.com/product-detail/C24109.html |
| Codec, cheap | Everest ES8388 | $0.557 (LCSC C365736 "from") [page] | $0.50 (estimate) | 1 | lcsc.com/product-detail/C365736.html |
| Codec, high end (4 in 4 out, 32-bit) | AKM AK4619VN | $3 to $4 (estimate; not read) | $3 (estimate) | 1 | |
| Codec inside the power chip | RK817 | included in the $1.54 | | | |
| Microphone preamp | THAT1512S08 | S$6.69 at 500 = $5.15 [page]; $5.00 at 1,000 (estimate) | $4.00 (estimate) | 1 | element14 Singapore, order code 1354163 |
| Microphone preamp, alternatives | SSM2019, INA217 | $4 to $7 (estimate; not read) | | 1 | |
| Microphone preamp, discrete | two low-noise transistors and an op-amp | $1.00 (estimate) | $0.70 (estimate) | 1 | |
| Guitar buffer (1 MΩ in) and line drivers | JFET dual op-amp (OPA1642 class) plus two dual op-amps (NE5532 or OPA1678 class) | $1.50 (estimate) | $1.00 (estimate) | 3 | |
| Headphone amplifier | inside the codec; or TPA6130A2 for more level | $0 / $1.00 (estimate) | $0 / $0.80 | 0 or 1 | |
| MIDI in over 3.5 mm | 6N138 or H11L1 optocoupler | $0.40 (estimate) | $0.30 (estimate) | 1 | |

### Noise by tier [memory and estimate; no noise figure here was read today]

- Codec's own microphone preamp (ES8388, TLV320AIC3204, RK817): equivalent input noise roughly -110 to -115 dBu at high gain (estimate). A dynamic stage microphone gives about -54 dBV per pascal [memory], so a vocal needs 40 to 55 dB of gain; at that gain such a preamp's hiss sits only about 60 to 70 dB under a sung peak (estimate).
- Discrete transistor pair, or THAT1512 / SSM2019 / INA217: -125 to -129 dBu at 60 dB gain [memory for THAT1512's datasheet figure of about 1 nV per root hertz]. That is the level of a decent mixer's channel.
- Codecs' converters: ES8388 about 95 dB SNR; TLV320AIC3204 about 93 dB ADC and 100 dB DAC; AK4619 about 102 to 106 dB [memory]. Any of these is quieter than the room on a stage.
- Which tier a live vocal needs: the discrete tier or the THAT1512. A dynamic microphone with a codec's own preamp works, but the hiss rises with the PA. Line and guitar are fine on any tier.

### Phantom power for a condenser

48 V at up to 10 mA per IEC 61938 [memory]; real condensers draw 2 to 7 mA. A boost converter from the battery to 48 V, two matched 6.81 kΩ resistors, protection, and two 47 µF 63 V coupling capacitors (tall, about 10 to 12 mm, they fit the 44 mm hood). Cost about $2 to $4 (estimate). Power: about 0.3 to 0.5 W from the battery while on (mine: 48 V x 7 mA = 0.34 W, at 80% efficiency). It adds a switching supply next to the quietest circuit on the board, so it must be laid out with care. It could be switched off by default.

## 4. Connectors

**Verdict.** One Neutrik combo (XLR and 6.35 mm) for the microphone, three 6.35 mm jacks (guitar or line in, out left, out right), three 3.5 mm jacks (MIDI in, MIDI out, headphones) and one USB-C: about 140 mm of the 266 mm back panel, all under 31 mm tall, so the 44 mm hood takes them with room to spare [mine].
**Soft power:** a momentary power key read by the RK817, not a slide switch, because instant wake needs the processor to sleep, not to switch off.

| Connector | Part | At 1,000 | At 10,000 | Per instrument | Source | Panel space (estimate) |
|---|---|---|---|---|---|---|
| XLR and 6.35 mm combo, horizontal PCB | Neutrik NCJ6FA-H | $2.30 [page] | $2.12 (10,000+) [page] | 1 | masterelectronics.com, Neutrik NCJ6FA-H | about 26 mm wide, 31 mm tall [memory] |
| Combo, generic Chinese | LCSC combo jacks | $0.90 (estimate) | $0.70 (estimate) | 1 | | similar |
| 6.35 mm jack, metal, PCB | Neutrik NMJ6HCD2 class | $1.80 (estimate; not read) | $1.50 (estimate) | 3 (+1 if a footswitch jack) | | 14 to 16 mm pitch each |
| 6.35 mm jack, generic | PJ-612 class | $0.40 (estimate) | $0.30 (estimate) | 3 | | same |
| 3.5 mm TRS | CUI SJ-3523 class / generic PJ-320 | $0.40 / $0.10 (estimate) | $0.30 / $0.08 (estimate) | 3 | | about 10 mm each |
| USB-C receptacle, 16 pins, with ESD diodes | generic mid-mount | $0.60 (estimate) | $0.40 (estimate) | 1 | | about 10 mm |
| Power key | tactile switch with long cap | $0.30 (estimate) | $0.20 (estimate) | 1 | | |

Sum of widths: 26 + 3 x 16 + 3 x 10 + 10 = 114 mm of connectors, about 140 mm with gaps [mine]. A fourth 6.35 mm jack for a footswitch still fits.

## 5. Power (Q-06)

**Verdict.** Two 21700 cells in parallel (about 32 Wh, 140 g) in the hood give about 8 to 9 hours of normal playing on the RK3566 core; one cell gives about 4.5 hours. Charge from USB-C at 5 V and 3 A without Power Delivery: about 2.5 to 3 hours from empty (mine).
**Certification:** a custom pack needs UN 38.3 ($5,000 to $7,000) and IEC 62133 ($6,000 to $10,000) [page]: $11 to $17 a unit at 1,000, $1.10 to $1.70 at 10,000 [mine]. Buy a pack from a pack house that already holds these reports where possible.

### Budget (all estimates unless marked)

| Load | Normal | Hard (bright screen, phantom on, every track busy) |
|---|---|---|
| RK3566, memory and eMMC under audio load | 2.0 W | 2.5 W |
| Screen, 2.4-inch IPS, backlight at about 350 nits | 0.25 W | |
| Screen backlight at about 1,000 nits | | 0.7 W |
| About 250 LEDs: say 50 lit at a 5 mA average at 3.3 V; driven through constant-current matrix chips, not addressable LEDs, which draw about 1 mW each even when dark [memory] | 0.5 W | 0.9 W |
| RP2350 and key sensing | 0.15 W | 0.15 W |
| Audio: codec, preamp, op-amp rails, headphones | 0.3 W | 0.4 W |
| Phantom power | 0 | 0.4 W |
| Regulator losses, about 10% | 0.3 W | 0.5 W |
| Total | about 3.5 W | about 5.6 W |
| Asleep in suspend-to-RAM | about 0.02 to 0.05 W: a full pack lasts weeks asleep | |

On a Raspberry Pi CM5 core the processor line alone is 4 to 7 W, and normal play rises to about 6 to 8 W: two 21700 cells then last about 4 to 5 hours (mine).

### Battery size [mine]

| Hours | Normal (3.5 W) | Hard (5.6 W) | Cells (21700, 4.5 Ah, 3.6 V, 16.2 Wh, 70 g each [page for the cell]) |
|---|---|---|---|
| 4 | 14 Wh | 22 Wh | 1 cell (normal); 2 (hard) |
| 6 | 21 Wh | 34 Wh | 2 cells (normal); 2 is just short for hard |
| 8 | 28 Wh | 45 Wh | 2 cells (normal); 3 (hard) |

21700 cells are 21.55 mm across and 70.15 mm long [page], so two side by side take about 44 x 70 mm of the hood's 48 mm depth and 266 mm width. 18650 cells (18 mm, 3.0 to 3.5 Ah, about 47 g [memory]) give 70% of the energy each. A pouch cell would want a flat place; the 14 mm body is too thin for a useful one under the keys.

### Parts

| Part | Part number | At 1,000 | At 10,000 | Per instrument | Source |
|---|---|---|---|---|---|
| Cell, 21700 name brand | Molicel P45B | $7.99 one-off, sold out; quote from 500 [page] | | 2 | 18650batterystore.com, Molicel P45B |
| Cell, 21700 at volume | Molicel, Samsung, EVE or BAK 21700 | $3.00 to $4.00 (estimate) | $2.50 to $3.50 (estimate) | 2 | |
| Pack: two cells, protection board, thermistor, wrap, lead, with UN 38.3 report, from a pack house | | $15 (estimate) | $11 (estimate) | 1 | |
| Charger, 5 A, I2C, USB detection | TI BQ25895RTWR | $2.20 (estimate; JLCPCB page showed no price) | $1.80 (estimate) | 0 or 1 | jlcpcb.com, C80200 |
| Charger and fuel gauge inside the power chip | RK817-5 | included | | | whether its charger is strong enough for 2 cells while playing is not checked |
| USB Power Delivery controller (only if fast charge is wanted) | TPS25750 or STUSB4500 class | $1.50 to $3.00 (estimate) | | 0 | |
| Fuel gauge (if not the RK817's) | MAX17048 or BQ27441 class | $1.00 to $2.00 (estimate) | | 0 | |
| Regulators: 3.3 V buck, clean analogue rails, op-amp negative rail | | $2.50 (estimate) | $2.00 (estimate) | set | |

### Shipping and certification

- UN 38.3: about $5,000 to $7,000, 4 to 6 weeks; IEC 62133: about $6,000 to $10,000, 6 to 8 weeks; UL: about $15,000 to $20,000, 10 to 12 weeks [page: Epec, estimates by organisation, not by pack size].
- A 32 Wh pack is far under the 100 Wh line, so instruments with their battery inside ship by air as "lithium ion batteries contained in equipment" (UN 3481) with the test summary, and with fewer labels than loose batteries [memory]. Dangerous-goods handling adds perhaps $100 to $300 a consignment (estimate).
- Amortised [mine]: $11,000 to $17,000 over 1,000 units is $11 to $17 each; over 10,000, $1.10 to $1.70.

## 6. Total costed core

**Verdict.** The recommended core costs about $76 a unit at 1,000 and about $59 at 10,000 (estimates; the parts priced from pages are marked in the tables above), before battery certification and design work. The cheapest sound alternative costs about $57 and $44.
**Where the money is:** the battery pack ($15), the processor, memory and flash ($23), the main board and its assembly ($10), then the jacks. Certification adds $11 to $17 a unit at 1,000.

| Line | Recommended part | At 1,000 | At 10,000 | Cheapest sound alternative | At 1,000 | At 10,000 | What the cut costs the player |
|---|---|---|---|---|---|---|---|
| Processor | RK3566 | 11.00 (estimate) | 9.00 (estimate) | same | 11.00 | 9.00 | |
| Memory | 1 GB LPDDR4 | 7.00 (estimate; 2 GB was $11.92 "from" [page]) | 6.00 (estimate) | same | 7.00 | 6.00 | none: 1 GB is ample (mine) |
| Flash | 8 GB eMMC | 5.00 (estimate) | 4.00 (estimate) | same | 5.00 | 4.00 | |
| Power chip | RK817-5 | 1.54 [page] | 1.30 (estimate) | same | 1.54 | 1.30 | |
| Second processor | RP2350A and flash | 1.30 (0.90 [page] + 0.40 estimate) | 1.10 | same | 1.30 | 1.10 | |
| Codec | TLV320AIC3204 | 1.10 [page] | 1.00 (estimate) | ES8388 | 0.56 [page] | 0.50 | slightly noisier converters; none audible on a stage |
| Microphone preamp | THAT1512 | 5.00 (estimate from $5.15 at 500 [page]) | 4.00 (estimate) | codec's own | 0 | 0 | about 15 dB more hiss on a vocal at high gain |
| Buffers and drivers | 3 op-amps | 1.50 (estimate) | 1.00 (estimate) | same | 1.50 | 1.00 | |
| MIDI in | optocoupler | 0.40 (estimate) | 0.30 | same | 0.40 | 0.30 | |
| Charger | BQ25895 | 2.20 (estimate) | 1.80 (estimate) | RK817's own | 0 | 0 | slower charging, perhaps no full-speed charge while playing (not checked) |
| Regulators | set | 2.50 (estimate) | 2.00 (estimate) | same | 2.50 | 2.00 | |
| Battery pack | 2 x 21700 | 15.00 (estimate) | 11.00 (estimate) | 1 x 21700 | 10.00 | 7.50 | about 4.5 hours instead of 8 to 9 |
| Combo jack | Neutrik NCJ6FA-H | 2.30 [page] | 2.12 [page] | generic | 0.90 | 0.70 | looser latch, shorter life, no Neutrik name on the back |
| 6.35 mm jacks | 3 x Neutrik | 5.40 (estimate) | 4.50 (estimate) | 3 x generic | 1.20 | 0.90 | plugs feel less firm; wear sooner on tour |
| 3.5 mm jacks | 3 | 1.20 (estimate) | 0.90 (estimate) | 3 x generic | 0.30 | 0.24 | |
| USB-C | with ESD | 0.60 (estimate) | 0.40 (estimate) | same | 0.60 | 0.40 | |
| Power key | | 0.30 (estimate) | 0.20 (estimate) | same | 0.30 | 0.20 | |
| Main board | 6 layers, about 100 x 40 mm | 4.00 (estimate) | 2.50 (estimate) | same | 4.00 | 2.50 | |
| Assembly | SMT, both sides | 6.00 (estimate) | 4.00 (estimate) | same | 6.00 | 4.00 | |
| Passives, crystals, ESD | one line | 3.00 (estimate) | 2.00 (estimate) | same | 3.00 | 2.00 | |
| **Total** | | **about 76** [mine] | **about 59** [mine] | | **about 57** [mine] | **about 44** [mine] | |
| Battery certification, amortised | UN 38.3 + IEC 62133 | 11 to 17 [mine from page] | 1.10 to 1.70 | same | | | |
| Board design, amortised | design house | 15 to 40 (estimate) | 1.50 to 4 (estimate) | | | | |

Not in this core: the screen, the 250 LEDs and their drivers, the key sensing chips, the knobs' angle sensors, the case. EMC testing for FCC and CE (perhaps $3,000 to $10,000, estimate) is also outside it.

For comparison: the same core on a Raspberry Pi CM5 would cost about $67.50 or more for the module alone [page], plus the rest less the processor, memory, flash and power chip, about $120 to $130 at 1,000 (mine), and it would neither sleep nor wake instantly.

## What I could not read or find; what I am least sure of

- No LCSC or JLCPCB page showed a quantity table; only "from" prices. The RK3566 had no readable price at all. Every 1,000 and 10,000 figure built on them is an estimate.
- Not read: Radxa CM3, Firefly, Banana Pi and Allwinner modules; STM32H7 and i.MX RT1170 prices; AK4619, SSM2019, INA217, NMJ6 jacks, 3.5 mm jacks, USB-C, BQ25895 prices; any volume price for 21700 cells.
- Least sure: (1) that the RK3566 suspends and resumes reliably with audio, screen and USB under a current kernel; this must be proved on a board. (2) My CPU-load sums, which rest on a ratio between an M7, an A35 and an A55 from memory; a benchmark of Sonido on an RK3566 board settles it. (3) Whether the RK817's charger can charge two cells while the instrument plays. (4) Which processors the Orchid, Elektron, Circuit and OP-1 Field use: not read. (5) The microphone preamp noise figures, from memory of datasheets.
- The memory price crisis may ease or worsen; Raspberry Pi says it expects to undo its rises once it abates [page].

## Source log

Notes saved as read (2026-12-19):
- RK3576 board BOM, LCSC TaishanPi-3M, batch of 1,170 (Feb 2026): RK3576 141.25 CNY, LPDDR5 260 CNY, eMMC 140 CNY, RK806S-5 PMIC 7 CNY, PCB 15.54, SMT 32.71, total 711.91 CNY per board. [page] https://wiki.lckfb.com/en/tspi-3-rk3576/cost-explanation/bom-20260209.html
- Raspberry Pi price rises of 2 Feb 2026: +$10 for 2 GB, +$15 for 4 GB, +$30 for 8 GB on CM4 and CM5. [page] https://raspberrypi.com/news/more-memory-driven-price-rises
- CM5: from $67.50; in production until at least January 2036. [page] https://raspberrypi.com/products/compute-module-5
- Luckfox Core3566: $77.99 to $125.99 one-off, no volume price (was $24 up at launch in 2023 [search] cnx-software). [page] https://www.luckfox.com/EN-Core3566
- RK3326 (C5182195): from $5.9473, out of stock (stored copy 2026-10-26). [page] https://www.lcsc.com/product-detail/C5182195.html
- RK817-5 (C5179490): from $1.537, 157 in stock (stored copy 2026-12-08). [page] https://www.lcsc.com/product-detail/C5179490.html
- CXMT CXDB4CBAM-MK-A, LPDDR4X 16 Gbit (2 GB): from $11.9182, out of stock (stored copy 2026-11-24). [page] https://www.lcsc.com/product-detail/DDR-SDRAM_CXMT-CXDB4CBAM-MK-A_C20598565.html
- RK3566 at JLCPCB (C2943786): no price shown. [page] https://jlcpcb.com/partdetail/RK3566/C2943786
- iFixit Ableton Move teardown names no chips. [page] https://www.ifixit.com/Guide/ableton-move-teardown/178653

- STM32MP135FAE7 at DigiKey: $12.27 (1), $8.24 (100), $7.59 (714). [page] https://www.digikey.com/en/products/detail/stmicroelectronics/STM32MP135FAE7/17775601
- RP2040 $0.70 and RP2350A $0.80 each on a 3,400 reel; RP2350B $0.90 (2,500 reel). Post of 17 March 2025. [page] https://www.raspberrypi.com/news/rp2350-now-available-to-buy/
- STM32H743VGT6 at DigiKey: maker lead time 52 weeks; price not on the copy read. [page] https://www.digikey.com/en/products/detail/stmicroelectronics/STM32H743VGT6/12337710
- TLV320AIC3204IRHBR (LCSC C24109): from $1.1001, 287 in stock. [page] https://www.lcsc.com/product-detail/C24109.html
- ES8388 (LCSC C365736): from $0.557, 30,418 in stock. [page] https://www.lcsc.com/product-detail/C365736.html
- Neutrik NCJ6FA-H combo at Master Electronics: $2.73 (100), $2.30 (1,000), $2.12 (10,000+). [page] https://www.masterelectronics.com/en/neutrik/ncj6fah-11967227.html
- THAT1512S08-U at element14 Singapore: S$7.02 (100), S$6.78 (250), S$6.69 (500), ex GST. [page] https://sg.element14.com/that-corporation/that1512s08-u/preamp-microphone-smd-1510-so8/dp/1354163
- Molicel P45B 21700: $7.99 one-off, sold out; 4,500 mAh typical, 70 g max, 21.55 x 70.15 mm max; quote needed from 500. [page] https://www.18650batterystore.com/products/molicel-p45b
- BQ25895RTWR at JLCPCB: no price on the copy read. [page] https://jlcpcb.com/partdetail/TexasInstruments-BQ25895RTWR/C80200
- CM4: from $41.25; in production until at least January 2034. [page] https://www.raspberrypi.com/products/compute-module-4/
- Battery certification: UN 38.3 about $5,000 to $7,000 and 4 to 6 weeks; IEC about $6,000 to $10,000 and 6 to 8 weeks; UL about $15,000 to $20,000. [page] https://www.epectec.com/batteries/battery-pack-certifications.html
