# Sockets, battery and speakers, 2026-12-26

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

The owner asked (R-45): "audit the I/O design of the device and let's weigh whether or not we really even need a battery and built-in speakers and the pros and cons... Before actually drawing anything, let's settle the ideal.." Done by Claude itself, on the design as it stood at revision 29; "today" means that. The owner said yes to all of it the same day (R-47): the battery in, the speakers out, six things doing more, the United States first. It was drawn on 2026-12-26 in revision 34.

Marks: **[page]** read on the fetched page or datasheet; **[search]** seen only in a search result. Arithmetic is marked "(Claude's sums)", unpriced or unmeasured guesses "(Claude's estimate)".

## The short answer

1. **Keep the battery.** A hammock has no mains, and on a stage a kicked cable would stop the band. It is also why one USB-C socket is enough. It adds about 21 dollars to the cost of each instrument, and 193 g.
2. **Leave the speakers out. This is the close one.** They add under 3 dollars, so money is not the reason. Speakers this small begin above the bass line and the kick, and this instrument has a bass hand. Leaving them out costs something real: with nothing plugged in, it is silent.
3. **Keep all eleven things on the back and add none.** Five stay as they are. Six do more, for about 80 cents in parts (Claude's estimate). Their names also go on top, where the player can read them.
4. **Shipping is no reason to leave the battery out of the debut, and the speakers can wait for a bigger model.** Added the same day, for the owner's next question (R-46): "Shipping it, and a debut without it", below.

The first three together make each one about 1.60 dollars cheaper than today, and it plays for as long (Claude's sums).

## The battery

**For**

- **A kicked cable does not stop the band.** Sound On Sound on the MPC Live II: "Take this to a gig instead of your laptop, and it'll keep running when someone kicks out the power cable." [page] [review](https://www.soundonsound.com/reviews/akai-mpc-live-ii) On the Live III: "The internal battery makes all the difference, and it's a great safety net in a live situation." [page] [review](https://www.soundonsound.com/reviews/akai-mpc-live-iii) Our power chip changes over by itself, "quick and seamless" by its datasheet. [page]
- **The hammock (R-07).** A Sound On Sound writer, on loving batteries: a laptop's cable "was always enough of a barrier" to picking an instrument up "for a casual noodle". With a battery, "I noticed that I was actually making music. On the sofa; in bed; in hotel rooms". [page] [column](https://www.soundonsound.com/people/why-love-batteries) The magazine's review of the Move says that a device which is not light, slim, tough and on its own battery will probably not be used around the house, "no matter how functional it is". [page] [review](https://www.soundonsound.com/node/4932613)
- **It is why one USB-C socket is enough.** The power chip takes power in and gives power out through the same pin. [page] Without a battery that socket could not feed a memory stick or a keyboard by itself: it would take a powered hub, or a second socket. And an old computer's port gives 2.5 W (the standard's figure, from memory), where playing takes 4.1 (Claude's sums).
- **No charger in the sound.** The Orchid's reviewer found chargers that "made awful screaming and whining sounds while plugged in", though most were fine. [page] [review](https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid) A laptop's adapter can hum in the same way. [page] [Sound On Sound](https://www.soundonsound.com/sound-advice/q-do-laptops-sound-worse-when-using-ac-adapter)
- **It sleeps, and wakes where it was.** Sleep needs power. Without a battery, every time it is unplugged is a cold start.
- **It takes no room.** It lies in the 8 mm step that the back row needs anyway.
- **All eight rivals meant to be picked up have one.** 1010music's blackbox had none, and its second version does. [page] Owners of Elektron's boxes, which have none, build them in themselves. [page] [one](https://www.elektronauts.com/t/digitakt-modified-with-internal-battery/91600/), [another](https://www.elektronauts.com/t/model-cycles-battery-mod/176473)

**Against**

- **Money.** With its tin, 16.15 dollars in parts at 1,000 and 11.63 at 10,000. Landed, 20.86 and 15.02 (Claude's sums). At a price of 799, that is about 21 dollars less kept on each one.
- **Weight.** 193 g of 1,264.
- **It ages.** A cell charged to the top lasts 300 to 500 full charges. [page] [Battery University](https://batteryuniversity.com/article/bu-808-how-to-prolong-lithium-based-batteries) At an hour a day that is about five to eight years (Claude's sums). A player: "I don't like internal batteries because they eventually stop taking a charge. I have a few devices that have dead internal batteries and replacements are not available." [page] [Elektronauts](https://www.elektronauts.com/t/digitakt-2-w-battery-pack/216221)
- **Shipping and paperwork.** Real, and smaller than it sounds: "Shipping it, and a debut without it", below.
- **Heat.** A hot car can harm it.

**Three promises that meet the ageing**

1. It comes out with a screwdriver, as today, and a spare is on sale for as long as the instrument is.
2. It plays from USB-C with the battery out, so an old battery never stops it. The power chip's datasheet does not promise this, so it has to be proved (T-7).
3. While it lives on a cable, it stops charging at 4.1 V in place of 4.2. "Every reduction in peak charge voltage of 0.10V/cell is said to double the cycle life", for about a seventh of the hours. [page] [Battery University](https://batteryuniversity.com/article/bu-808-how-to-prolong-lithium-based-batteries) The power chip can be told to. [page]

**Weighed instead**

| Instead | Why not |
|---|---|
| No battery | Something has to take its place: a second USB-C socket or a hub, a socket that holds its plug, a quieter supply. So it saves 12 to 15 dollars in parts, not 16 (Claude's estimate), and loses the hammock |
| A power bank on a cable | One more thing to carry and keep charged, and its cable can be kicked too |
| A large capacitor, to bridge a kicked cable | Seconds of play. No hammock |
| A battery that clips on, sold apart | Two products, a door and a connector to make, and dearer for everyone who wants it |
| One flat cell in place of two | About 7 dollars and 60 g less, and 2.8 hours in place of 5.6 (Claude's sums) |
| One round cell of a standard size | It needs about 77 mm of the back wall. The sockets need at least 187 of its 252 (Claude's sums) |

## Shipping it, and a debut without it

The owner asked this next (R-46): "What about shipping hassles with the battery? Should we make the debut product with no battery/speakers and then if it takes off so one with?" Read the same day, in the 2026 guides of the carriers and of those who make their rules.

**In short.** Leave the speakers out of the debut, and keep the battery in it. Let "if it takes off" decide the countries, not the instrument: sell the first run in the United States only.

**Ours is the easy kind to ship.** The rules sort batteries by how they travel. Easiest is one inside the machine it runs, of no more than 100 Wh, and 20 a cell. This one is 25 Wh, in two cells of 12.5.

| The journey | What it asks |
|---|---|
| One instrument to one buyer, by courier | A strong box. For one or two boxes, no battery mark and no dangerous-goods papers. [page] [FAA](https://www.faa.gov/sites/faa.gov/files/Lithium-Battery-Shipping-Guide_508_2026.pdf), [IATA](https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf) FedEx adds no dangerous-goods fee. [page] [FedEx](https://www.fedex.com/content/dam/fedex/us-united-states/services/Battery_Overview_2026.pdf) DHL Express writes "No requirements" for the label, the documents and the service. [page] [DHL](https://www.dhl.com/discover/content/dam/taiwan/shipping-with-dhl/start-shipping-with-dhl/general/2026_DHL_Express_Lithium_Sodium_Battery_Guidance_v2.1_2026.pdf) |
| By the United States post | No mark either. Abroad, it takes a small lithium battery only inside the equipment it runs, as ours is. [page] [USPS](https://pe.usps.com/text/pub52/pub52c3_028.htm) Which countries accept one was not read |
| From the factory, many boxes at once | The battery mark on each box, by sea as by air. [page] [the US rule](https://www.law.cornell.edu/cfr/text/49/173.185) By air also a line on the air waybill, and no more than 5 kg of battery in a box. [page] IATA |
| How full it may be | By air, 30% or less is advised for a battery inside its equipment, and is "not mandatory". [page] IATA |
| Its test report | The pack's maker has it. It must be there when someone asks. [page] IATA |
| Back for repair | A battery that is damaged, or unsafe by its maker's word, may not fly, inside a machine or out of it. [page] IATA Four screws take ours out, so the instrument can travel without it |
| A spare battery by itself | The hard kind. By air it goes on cargo planes only, at 30% or less, with a shipper's declaration and a fee. [page] IATA, FedEx |

**What does take work**

- **Warehouses.** Many turn down anything with a battery. One that does not says that of those a maker asks, "half of them either said no or quietly stopped replying". It takes batteries inside products, by ground, and not loose ones. [page] [Fulfillrite](https://www.fulfillrite.com/blog/lithium-battery-fulfillment-what-fulfillrite-handles/) Another puts the extra for handling at 1 to 3 dollars an order. [page] [Fulfyld](https://www.fulfyld.com/data/lithium-battery-fulfillment-benchmarks/) Both sell this service.
- **Europe.** A seller from outside registers the battery in each country, through a representative there. [search] [HSF Kramer](https://www.hsfkramer.com/de/insights/2025-10/eu-battery-regulation-latest-provisions-relating-to-battery-waste-management) But any electronics must be registered too, battery or not. Germany's office charges a maker about 16 euros once and 15 a year for the battery, and 60 once and 135 a year for the electronics (Claude's sums, from the office's own examples). [page] [stiftung ear](https://www.stiftung-ear.de/en/guides/costs-and-fees/) What the representative and the take-back scheme charge comes on top, and was not found.

Small makers do ship one. Synthstrom sends its Deluge out with the lithium battery installed, "in almost all cases" in about three business days. [page] [Synthstrom](https://synthstrom.com/frequently-asked-questions/)

**How the Orchid did it.** It has both, and had from the start: "built-in dual stereo speakers and rechargeable battery". [page] [JamBase](https://www.jambase.com/article/tame-impala-kevin-parker-orchid-synth) The first 1,000 went on sale on 18 December 2024 at 549 dollars, and "only US-based customers" could buy. [page] [MusicRadar](https://musicradar.com/music-tech/synths/we-anticipate-that-the-first-1000-will-sell-out-very-quickly-heres-how-to-get-your-hands-on-orchid-tame-impalas-ultra-hyped-chord-generating-synthesizer) They were gone "in mere seconds", by its maker's account, and on 29 May 2025 there were 3,000 more, for the rest of the world as well. [page] [MusicRadar](https://www.musicradar.com/music-tech/the-first-1000-units-sold-out-in-mere-seconds-tame-impalas-ultra-hyped-chord-generating-synth-is-back-for-a-second-drop-and-this-time-its-international) Outside North America, DHL or UPS deliver it. [page] [its maker](https://int.telepathicinstruments.com/products/orchid-orc-1) A famous musician stands behind it, so how fast it sold is no guide.

**First without a battery, then with one**

- **It has been done, and both makers ended by adding it.** Polyend's Tracker and 1010music's blackbox began without, and their second versions have one. [page] [Tracker Mini](https://www.soundonsound.com/reviews/polyend-tracker-mini), [blackbox 2](https://www.musicradar.com/music-tech/1010music-updates-its-blackbox-sampling-workstation-with-a-better-screen-onboard-battery-and-usb-audio-streaming) Sound On Sound on the Tracker Mini: its "battery and portability will undoubtedly be the biggest reason for buying".
- **Novation's second Circuit is what is proposed here.** The first had six AA batteries and a speaker. The second has a built-in lithium battery and no speaker. [page] [MusicTech](https://www.musictech.com/reviews/hardware-instruments/novation-circuit-tracks-review/)
- **It saves little.** 12 to 15 dollars in parts, as below, so about 15 to 19 landed (Claude's sums). It loses the hammock, and the net under a kicked cable.
- **It is paid for twice.** The full set of tests is 8,000 to 15,000 dollars (Claude's estimate), and much of it would be done again. It means a second stock, and the first buyers hold the lesser one.
- **The debut is the one that is judged,** and the Orchid beside it has a battery.

**Easy to leave out, hard to add.** While the design holds the battery's place, plug and charger, any run can go out without it, by leaving out the pack and its tin. That asks one thing: that it plays from USB-C alone, which T-7 has to prove. Left out of the design, it takes another round of the main board and of the tests to add. A battery sold later as a kit, to be fitted at home, is the hard kind to ship.

**The speakers are the other way round.** Shipping has no quarrel with them. If it takes off, a bigger second model is the place for them, because room for bass is what this one lacks.

**The United States first.** Europe's tests and registrations, and every other country's customs, then wait until it has sold. The price is that buyers abroad wait, and that a campaign for one country raises less.

## The speakers

**For**

- **Nothing to find and nothing to plug in.** The best case that was found, from Sound On Sound on the MPC Live II: "the built-in speakers meant that I frequently plonked myself down around the house for a few minutes of play time. It's surprising how off-putting dragging a PSU out from under the desk and finding headphones can be." [page] [review](https://www.soundonsound.com/reviews/akai-mpc-live-ii) And on Novation's first Circuit, whose speaker was "not exactly hi-fi": its being there was "one of the reasons I regularly found myself absentmindedly picking the Circuit up". [page] [review](https://www.soundonsound.com/reviews/novation-circuit)
- **The nearest rival has them, and its reviewer used them.** The Orchid's have "almost no bass response to speak of, but they work if you just want to fool around". The reviewer played it "more often than not with the built-in speakers switched on". [page] [review](https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid) The Move, the OP-XY, the Deluge and the MPC Live have them too.
- **Someone beside you hears it.** A parent plays a Move with a daughter that way. [page] [Elektronauts](https://www.elektronauts.com/t/ableton-move-user-thread/221204?page=199)
- **They are cheap:** 2.02 dollars in parts with their amplifier, 2.61 landed (Claude's sums).

**Against**

- **The bass hand goes missing.** Today's speaker begins at 600 Hz, give or take a fifth. [page] [its maker's sheet](https://www.lcsc.com/product-detail/C36499313.html) A bass note at 100 Hz comes out about 30 dB weaker than the notes above (Claude's sums). What is left of it is its overtones, as on a phone. The kick goes the same way. The parent above: "We ofter plug it into the aux input on our living room bluetooth speaker to be able to hear the kick and bassline".
- **They would be the worst thing on it.** MusicRadar: built-in speakers "rarely sound decent", though it liked the MPC Live II's, which are as wide as the machine. [page] [review](https://www.musicradar.com/reviews/akai-mpc-live-ii) Tape Op on the Move: "think laptop speakers". [page] [review](https://tapeop.com/reviews/gear/164/move) CDM: "not great, but it works in a pinch". [page] [hands on](https://cdm.link/ableton-move-hands-on/)
- **Small ones buzz.** Owners of Yamaha's Reface, which has small keys and small speakers, report "an unpleasant resonance of the housing/speakers" from about 60% volume up, and a buzz on chords in the middle and low registers that headphones do not have. One of them suspects its software. [page] [one](https://yamahasynth.com/community/reface-1/distortion-by-speakerhousing-resonance-in-the-reface-cp-and-dx), [another](https://yamahasynth.com/community/reface-1/reface-dx-speaker-buzz-noise) Ours would share a metal box with forty sprung switches.
- **One maker has taken them out.** Novation's first Circuit had one and the Circuit Tracks has none. MusicRadar: "honestly, it's not missed". [page] [review](https://www.musicradar.com/reviews/novation-circuit-tracks) Sound On Sound counts a speaker "as optional" on the Move, but not the battery.
- **A lap is their worst place.** A Move owner finds its speaker better on a hard table, and "Definitely not good on a lap". [page] [Elektronauts](https://www.elektronauts.com/t/ableton-move-user-thread/221204?page=199)
- **Your voice never comes out of them.** Beside a live microphone they would howl, so today's design keeps it out of them.
- **They hole the ends.** There are 63 holes in each end today, through the orange acrylic that is meant to glow. Under the lower hood they would have to be ovals, up to 2.10 dollars more for the two.

**What would turn this round.** If the owner pictures playing it out loud with nothing plugged in, in the hammock or for a friend, the speakers stay. Two of the reviews above say that a machine was picked up more often because it had one, and the Orchid's reviewer mostly played through its own.

**What it loses, said plainly.** With nothing plugged in, it is silent. Wireless earbuds will not do either. The newest kind of Bluetooth has a delay "potentially down to 25ms" [page] ([Sound On Sound](https://www.soundonsound.com/sound-advice/le-audio-evolution-bluetooth)), and older kinds were measured at 113 and 241 [search] ([RTINGS](https://www.rtings.com/headphones/learn/research/latency)). From key to sound, this instrument takes 3.4.

**Its first minute.** Someone who picks it up, plays a key and hears nothing may think it is broken. So with nothing plugged in, the first key makes the screen say where the sound comes out, and the strip blinks above PHONES. The outlets can already tell whether something is in them, so this costs nothing.

**How it is heard instead.** Headphones, from a stronger output (below). Any speaker or amplifier, by a cable. Speakers that take sound over USB-C, by one cable and on the battery: JBL's Flip 7 and Charge 6 have no 3.5 mm input but do take that. [page] [What Hi-Fi?](https://www.whathifi.com/speakers/wireless-speakers/jbl-flip-7-vs-jbl-charge-6-which-bluetooth-speaker-is-best-for-you) A Reface owner plays through a small Bose by wire, which "makes the experience very enjoyable".

**Weighed instead**

| Instead | Why not |
|---|---|
| Bigger speakers | No room. Behind each end there is a space 28 mm high today, and 20 under the lower hood. All else is keys, battery, boards and screen |
| One speaker, facing down | The same missing bass, and a lap covers it |
| A shaker that makes the metal or the table sing | About 10 mm of height that is not there. It would shake the keys and the microphone's socket, and a lap deadens it (Claude's estimate) |
| Bluetooth to a speaker | Too late to play on, as above. A metal body also needs a window for the aerial |

## The eleven things on the back

The owner's own set already plugs in: a voice straight in (R-09), a guitar (R-10), left and right with left alone as mono (R-09), and another machine's clock (R-08). Nothing in it lacks a socket, and no socket is there for show.

| Stays as it is | Why |
|---|---|
| MIC | A voice, straight in. XLR or 6.35 mm. It becomes its maker's upright twin under the lower hood (D-105) |
| 48 V | A switch that can be seen. In a menu it could be on without anyone knowing. A microphone socket with 48 V was the MPC reviewer's "top wish". [page] [review](https://www.soundonsound.com/reviews/akai-mpc-live-iii) |
| MIDI IN, MIDI OUT | Another machine's clock, and ours to another. About 21 cents each |
| POWER | Sleep and wake |

| Does more | Today | Then | Adds, in parts |
|---|---|---|---|
| PHONES | 0.5 V, so 8 mW a side into ordinary headphones. [page] Akai gives 50 for the MPC Live III. [search] [Akai](https://akaipro.com/mpc-live-3.html) | A small driver on the quiet supplies that are there already: 58 to 78 mW, which sounds nearly twice as loud (Claude's sums). It still starts low after every sleep. Without speakers this is the main way to hear it. It has a converter of its own already, so it can also play you the next clip before the room hears it, at no cost | 18 cents |
| GUITAR / LINE | One channel | A guitar as now, or a stereo line to play over or sample: a synth, a phone, a laptop. The socket is a stereo one already [page] ([Neutrik](https://www.neutrik.com/en/product/nmj6hcd2)), and the sound chip has inputs to spare [page] ([TI](https://www.ti.com/lit/ds/symlink/tlv320aic3204.pdf)). It takes two channels at once, so the microphone rests meanwhile | 11 cents |
| OUT L / MONO and OUT R | Plain | Balanced, as Roland does it on the SP-404MKII [page] ([Roland](https://www.roland.com/global/products/sp-404mk2/)), so a long cable to a PA picks up less hum. A plain cable works as before. And a setting that sends the band left and the voice right, so the person at the desk can mix them: a player asks for exactly that [page] ([Ableton's forum](https://forum.ableton.com/viewtopic.php?p=1802739)), and Boss's RC-500 offers it [page] ([Boss](https://www.boss.info/US/products/rc-500/)) | 8 cents, with the pedal |
| PEDAL | Two switches | Two switches, a sustain pedal or an expression pedal, so a foot can morph while both hands are on a guitar. Boss's RC-505mkII takes "up to two footswitches or an expression pedal" in each of its two. [page] [Boss](https://www.boss.info/global/products/rc-505mk2/specifications/) The main processor has four analogue inputs, and none is used today. [page] | with the outputs |
| USB-C | Charging, and a computer | Both ways. Into a computer, every track on its own channel, as the MPC Live III does with 24. [page] On its own power, a memory stick, a keyboard, USB-C earphones or a speaker. Through a hub it charges at the same time. The Orchid's port cannot charge and talk at once. [page] | 42 cents |

**A danger found on the way.** A mixer set to feed a condenser microphone can send its 48 V back up the cable. Sound On Sound's technical editor: with the wrong lead it goes "directly across the keyboard's output driver", and can do "permanent damage". [page] [Sound On Sound](https://www.soundonsound.com/sound-advice/q-has-phantom-power-damaged-keyboard) So both outputs need parts that stand it, whatever else is decided. They are in the 8 cents.

**Where they are**

- **The back is the right place.** Sound On Sound, on a groovebox whose headphone socket had moved from the front to the back: "although a front-facing jack seems to make sense on paper, in reality it gets in the way when the unit is on your lap". [page] [review](https://www.soundonsound.com/reviews/novation-circuit-tracks?amp) One with its sockets along the bottom could not be leaned on a lap "without applying pressure to the mini-jack sockets"; its reviewer wanted them "on the top or sides". [page] [review](https://www.soundonsound.com/reviews/polyend-tracker-mini)
- **PHONES on the left end** was weighed, since a speaker would leave room for it there. It would hole one glowing end and lengthen the main board, and a hand that picks the instrument up by its ends would land on the plug.
- **POWER stays at the back** for the same reason. On an end, picking the instrument up could put it to sleep in the middle of a song.
- **They stand far enough apart.** With an ordinary plug in every one, at least 4 mm is left between neighbours, and a finger still reaches the 48 V switch beside a full-size microphone plug (Claude's sums).
- **One flaw: the names.** They are on the back only, to be read from behind. A Yamaha player: "I do like it better when the jacks are labeled on top of the keyboard so you can tell by lining up your hand with the label that you're plugging in the right stuff." [page] [Yamaha's forum](https://yamahasynth.com/community/modx-series-synthesizers/just-a-minor-complaint/) So each name also goes on the metal's top edge above its socket, as small as the words on the front lip, right behind the strip of lights. About 5 cents of laser time (Claude's estimate), and not in the sums below.

**Left out, and why**

| Not there | Why |
|---|---|
| Bluetooth and Wi-Fi | Too late to play on. A radio also needs its own approval in each country |
| A card slot | The storage inside holds about eight full sessions, and a stick on USB-C takes them away |
| A second USB socket | With a battery and a hub, one does it all |
| CV, for modular synths | A small box turns MIDI into it, for the few who need it |
| More outputs | Band and voice can part on the two. Every track parts over USB-C |
| A second headphone socket | A splitter does it. Roland does fit two to the SP-404MKII, for playing "with a partner". [page] |
| Full-size MIDI sockets | An adapter does it. The small ones have been the standard since 2018 (S-78) |
| A microphone and a stereo line at the same moment | A sound chip with four inputs: about 46 cents, for one more thing at once than one person plays |
| Plain 6.35 mm sockets | About 6 dollars less for the four. The hand meets these at every show. The Orchid's reviewer would "prefer a more robust quarter-inch output jack" to its small one. [page] |

## What the others have

All **[page]**, each on its maker's page or in the review named above or below, unless marked.

| | Battery | Speaker | In | Out | Pedal | MIDI | USB |
|---|---|---|---|---|---|---|---|
| Orchid | yes | yes | none | one, 3.5 mm | none | out | USB-C: charges or talks |
| Move | up to 4 hours | yes | 3.5 mm, and a microphone inside | 3.5 mm | none | over USB | USB-C, and one for a keyboard |
| OP-XY | 16 hours | yes | 3.5 mm, and a microphone inside | 3.5 mm, and one for many jobs | none | in; out through the other | USB-C both ways |
| Deluge | 6 hours and more | yes | 3.5 mm microphone, 6.35 line | two 6.35, phones | none | both | USB-B |
| MPC Live III | up to 4 hours | yes | two XLR or 6.35 with 48 V | six | not read | two pairs | USB-C with 24 channels; sticks and keyboards |
| Push 3 | 2 to 2.5 hours | none named | two, line or instrument | two, balanced; phones | yes | both | both ways |
| Circuit Tracks | about 4 hours | taken out | two 6.35 | two 6.35, phones | none | both, and thru | USB-C |
| blackbox 2 | about 3 hours | none named | 3.5 mm stereo | three pairs and phones, 3.5 mm | none | both | two USB-C, one each way |
| SP-404MKII | six AA, about 3 hours | none named | two line, one microphone or guitar | two, balanced; two for phones | none | both | USB-C |
| RC-505mkII | none | none named | two XLR with 48 V, two pairs of line | three pairs, phones | two | both | USB-B |
| **This, as proposed** | about 5.6 hours | no | XLR or 6.35 with 48 V; guitar or stereo line | two, balanced; phones | one, any kind | both | USB-C both ways, every track |

Other pages read for this: [Deluge](https://synthstrom.com/product/deluge/), [OP-XY](https://teenage.engineering/products/op-xy), [Push 3](https://www.ableton.com/en/push/tech-specs/), [Move](https://www.ableton.com/en/move/tech-specs/), [blackbox 2](https://www.thomannmusic.com/1010music_blackbox_2.htm) and [its news](https://www.musicradar.com/music-tech/1010music-updates-its-blackbox-sampling-workstation-with-a-better-screen-onboard-battery-and-usb-audio-streaming), [SP-404MKII](https://www.soundonsound.com/reviews/roland-sp-404-mkii), [Circuit Tracks](https://www.soundonsound.com/reviews/novation-circuit-tracks?amp).

Of those with a battery, only the MPC Live III comes near this one, socket for socket. It weighs three times as much.

## What it comes to

Claude's sums, in dollars for each instrument. The new parts are Claude's estimates from prices read in the shop.

| | Parts, at 1,000 | At 10,000 | Landed, at 1,000 | At 10,000 |
|---|---|---|---|---|
| Today | 195.31 | 158.89 | 274.95 | 218.39 |
| The battery and its tin | 16.15 | 11.63 | 20.86 | 15.02 |
| The speakers and what drives them | 2.02 | 1.86 | 2.61 | 2.40 |
| Six sockets doing more | 0.79 | 0.74 | 1.02 | 0.96 |
| **Battery kept, no speakers, six do more** | **194.08** | **157.77** | **273.37** | **216.95** |

- **Hours.** 5.6, as today. The headphones' driver takes about what the speakers did.
- **Weight.** About 12 g less than the lower hood's 1,235 g.
- **Hard problems.** Still three. This adds none.

## If it is a yes: what changes

So that it need not be worked out again. It is drawn together with the lower hood (D-105).

- **Parts that go:** the speaker amplifier (P-54), the speakers (P-55), their holders and foam (P-56), their leads (P-76), and one of the four boosts (P-45). The mould for the small parts loses the speaker holder.
- **Parts that come,** all read at the shop on 2026-12-26:

| Part | Shop | Price at 1,000 | In stock |
|---|---|---|---|
| Headphone driver, Nisshinbo NJM4556A, 70 mA, runs from the quiet plus and minus 5 V | LCSC C3018893 | 0.1527 | 3,145 |
| Second buffer for the line, ST TL072 | LCSC C6961 | 0.0981 | 281,220 |
| USB-C chip that agrees who feeds whom, onsemi FUSB302B | LCSC C132291 | 0.3878 | 42,431 |
| Resistors, capacitors and diodes: balance, pedal, and 48 V kept out of the outputs | | 0.08 (Claude's estimate) | |

  A plainer USB-C chip, the WUSB3801Q (LCSC C2931342), is 0.2045. It cannot charge and feed a stick through a hub at the same time.
- **Shapes that change:** both ends lose their sound holes and stay whole. The speakers, their holders and their foam leave the 3D model.
- **Words that change:** what PHONES, GUITAR / LINE, PEDAL, both outputs and USB-C do; the sound path; the supplies and the power table; what the sockets' block does; the names on the top edge; what the screen says when nothing is plugged in; the parts not drawn.
- **Tests that grow:** T-1, a hub with a charger, a stick and a keyboard on the bought board. T-6, listen while it charges from three chargers and from a laptop, into a PA; and put 48 V on both outputs. T-7, play with the battery out; pull the cable while it plays.

## Not read, and unsure

- **Playing with the battery out.** The power chip's datasheet does not say. If it cannot, one more part has to stand in for the battery.
- **How well the names on top read in the dark.** To be seen on the full-size face (T-5).
- **How late a USB-C speaker is.** No maker prints it. It has to be measured.
- **Charging through a hub** is known to be fiddly to program. Rockchip boards do it with this chip, by the kernel's mailing lists. [search]
- **The European rules on batteries** were seen in search results only, but for Germany's fees.
- **What an insurer asks** for a product with a lithium battery in it was not looked for.
- **The shipping rules** are the 2026 guides, read by Claude. They change each January. Whoever ships the first run has to read that year's.
- **Prices for the new parts** are a shop's. A run of 1,000 is ordered ahead.
- **Refused automated reading, and left alone:** Gearspace, KVR, the MPC forum, Perfect Circuit, Ableton's help pages, the Orchid maker's help pages, Baker McKenzie on batteries, Crowd Supply's guide for makers, American Musical Supply and V13.
