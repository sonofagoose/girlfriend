# The three hard problems, and who has already solved them, 2026-12-26

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

The owner asked (R-47): "what are the hard problems you speak of and why are they hard? Have they secretly already been solved? Here? Elsewhere?" Done by Claude itself, on the design as it stood at revision 31; "as drawn" means that. The dark line of light that it led to was drawn on 2026-12-26 in revision 34, with another light than the one named here, as noted there.

Marks: **[page]** read on the fetched page or datasheet; **[search]** seen only in a search result. Arithmetic is marked "(Claude's sums)", unpriced or unmeasured guesses "(Claude's estimate)".

A hard problem here means one thing: something in the metal and plastic that no page, sum or drawing can settle. It has to be built and touched. Software is never on the list.

## The short answer

| | Solved elsewhere? | Solved here? |
|---|---|---|
| HP-1, the key's motion | Yes, under the long keys of every computer keyboard. Not shown on a key this long that is drummed on | Nearly. As drawn, the wire is a little thin and nothing soft lies under a key's ends |
| HP-2, the key's feel | Half. Magnets read the whole press, and people do play keys like these. Nobody sells quite this one | No. Only the owner's hands can say |
| HP-3, lights in daylight | Yes, in aircraft cockpits, for decades | Partly wrong. The pale keys, which glow whole, would wash out in open shade |

None of the three needs an invention. One small sample on a bench, three keys and a few lights, settles all three before a mould is paid for (T-3, T-4).

## HP-1, the key's motion

**What it is.** Every key goes straight down by the same 3.5 mm, wherever the finger lands. It has to stay level, stay quiet, and still do both after years of drumming.

**Why it is hard.** Our white key is 49 mm long and stands on one switch. Its back edge is 34.5 mm from the middle of that switch. Press it there and it wants to tip like a seesaw. A bent steel wire ties the two ends together so that they sink as one. But a wire has to be a little loose in its holes, or the key sticks. That looseness is what tips, ticks and rattles.

**Who has solved it**

- **Every computer keyboard.** A space bar or a Shift has the same wire. It keeps the cap "level no matter whereabouts it is pressed". The usual complaint is a "stiffer and mushier feel". [page] ([Deskthority](https://deskthority.net/wiki/Stabiliser)) The patents on it ran out long ago. [page] ([one](https://patents.google.com/patent/US4468145))
- **A maker who uses our switch's family.** NuPhy's Air75 V2 has "pre-lubed Cherry-style stabilizers that ward off any rattle from the larger keys". [page] ([Tom's Hardware](https://www.tomshardware.com/reviews/nuphy-air75-v2)) Its magnetic Air60 HE has our kind of switch. Layers of foam and greased switches "make the Air60 HE sound fantastic". [page] ([PC Gamer](https://www.pcgamer.com/uk/hardware/gaming-keyboards/nuphy-air60-he-review/))
- **One music keyboard.** On the CME Xkey "the entire key moves down regardless of where it is pressed along its length", by about 3 mm. [page] ([Sound On Sound](https://www.soundonsound.com/reviews/cme-xkey)) What is inside it was not found.

**What goes wrong when it is not.** Blackstar's folding piano, tested in December 2025: "There is no damping: plastic meets plastic when you press". "A good office keyboard would be ashamed if it rattled as loudly." [page] ([Galaxus](https://www.galaxus.ch/en/page/works-well-rattles-horribly-folding-piano-disappoints-in-the-test-40969)) And the last bit of silence is dear. One keyboard maker spent five years and a six-figure sum on a wire that makes no sound. It has at least 21 parts. [page] ([PC Gamer](https://www.pcgamer.com/hardware/gaming-keyboards/one-boutique-keyboard-maker-spent-years-engineering-the-ultimate-stabilizer-by-recklessly-training-a-personal-cash-bazooka-on-the-question))

**Ours, worked out again.** The wire was treated as a bent beam in its two holes, with the play that the 3D model gives each hole. The switch's own guide is left out, so a real key should do a little better. How far a white key's back edge sinks below level when it is pressed there (Claude's sums):

| | Soft press, 40 g | Firm press, 100 g |
|---|---|---|
| As drawn: 1.5 mm wire, 0.1 mm of play in its rail | 0.37 mm | 0.53 mm |
| 1.8 mm wire, the same play | 0.32 mm | 0.39 mm |
| 1.8 mm wire, half the play | 0.18 mm | 0.26 mm |
| What the test allows (T-3) | 0.30 mm | 0.30 mm |

So the key as drawn would fail its own test on paper, and a thicker wire in closer holes would pass. The second fault is at the bottom of the press. The ends of the cap stop 0.30 to 0.35 mm above bare steel. Pressed at its end, the key lands plastic on steel, which is the folding piano's fault. A thin soft strip under each end takes that away. Both cost about 30 cents an instrument (Claude's estimate). They are D-108.

**What is left.** No maker says how long such a wire lasts, or how far a key tips when it is pressed at its end. Ten million presses at ten a second take about 12 days on a bench. If the wire fails, the way back is Hammond's: level keys on pairs of leaf springs ([US 2,253,782](https://patents.google.com/patent/US2253782)).

## HP-2, the key's feel

**What it is.** The key has to feel like an instrument to someone who plays keyboards, and like a pad to someone who drums.

**Why it is hard.** A piano key throws a weight, and the finger feels that weight. Ours pushes a spring, 30 g at the top and 50 at the bottom, for 3.5 mm. The danger has a name in several reviews below: it can feel like typing.

**For it**

- **Reading the press is solved.** A magnet reads the whole travel 8,000 times a second, so how fast a key goes down and comes up, and how hard it is held, are all known. The rest of the trade is going the same way. AmeNote and Azoteq expect their first keyboards that read the whole travel without contact in 2027, and say it plainly: "The feel remains dependent on the keyboard manufacturer". [page] ([Sonicstate](https://sonicstate.com/news/2026/10/29/musicchina26-amenote-azoteq-key-position-sensing))
- **People do drum on keys like these.** Teenage Engineering's EP-133 has "clicky mechanical keys", "pressure sensitive and fairly robust". [page] ([MusicRadar](https://www.musicradar.com/reviews/teenage-engineering-ep-133-ko-ii-review)) The keys of its OP-XY, a 2,299 dollar machine, "feel like a computer keyboard but are velocity sensitive". [page] ([Sound On Sound](https://www.soundonsound.com/reviews/teenage-engineering-op-xy?amp))
- **One person has played a magnetic computer keyboard as an instrument** "very frequently for a few years" and finds it "quite fun to use". [page] ([Hacker News](https://news.ycombinator.com/item?id=44308868)) They had little other keyboard experience, and the computer's own timing spoiled how it read loudness.
- **Short keys without a spring have been loved.** Miselu's C.24, a prototype of 2013, used magnets that push apart: "a wonderful semi-weighed feel which surpasses anything we've experienced with other mini-keyboards". [page] ([Engadget](https://www.engadget.com/2013-07-09-miselu-launches-c-24-wireless-music-keyboard-for-ipad.html))

**Against it**

- The Xkey, whose keys sink level like ours, "is not easy to be expressively precise". [page] ([Sound On Sound](https://www.soundonsound.com/reviews/cme-xkey))
- The folding piano "feels more like an office keyboard than a musical instrument". [page] ([Galaxus](https://www.galaxus.ch/en/page/works-well-rattles-horribly-folding-piano-disappoints-in-the-test-40969))
- No music keyboard on low-profile magnetic switches was found on sale. [search] That is either a gap or a warning.

**What is left.** The owner's hands. The spring can be changed without touching a mould (Claude's reading of the switch's drawing). **A first feel costs about 120 dollars:** the NuPhy Air60 HE has the same maker's low-profile magnetic switch. [page] ([NuPhy](https://pay.nuphy.com/products/nuphy-air60-he-magnetic-switch-gaming-keyboard)) Press its right Shift at both ends, then drum on it.

## HP-3, lights in daylight

**What it is.** A player has to see which key, ring or beat is lit, on a stage, by a window and outdoors.

**Why it is hard.** Daylight lights up the plastic itself. A pale cap in open shade is already bright before its light comes on, so the light has almost nothing to add. Hewlett-Packard's note on the subject puts the step an eye is sure of at 1.4 times as bright. [page] ([AN 1015](https://www.hpmemoryproject.org/an/pdf/an_1015.pdf))

**Who has solved it**

- **Cockpits.** Lit buttons for aircraft are tested under 10,000 footcandles, about 107,600 lux, which is full sun. They must be readable when lit, and must not show at all when dark. A thesis of 2004 measured four makers' LED buttons, and only one passed everything, so it is solved but not easy. [page] ([University of North Texas](https://digital.library.unt.edu/ark:/67531/metadc4520/m2/1/high_res_d/thesis.pdf)) The way is always the same: black until it is lit, a small lit area, a dark filter, a strong light.
- **A hobbyist, on a DJ controller.** The lights of a Pioneer DDJ-400 were "barely visible in strong daylight, especially outdoors". New lights in the same places cured it: they "remain very well visible even in sunlight". [page] ([Hackaday](https://hackaday.io/project/183348-ddj-400-high-brightness-mod), [the last page](https://hackaday.io/project/183348/log/202095-right-deck-mixer))
- **Not most music gear.** An owner on Ableton's Push 2: "still much too dim for me to use in a slightly shaded area", with "the pads all lookng almost white". [page] ([Ableton's forum](https://forum.ableton.com/viewtopic.php?p=1824136)) On Novation's Launchpad Mini: "Great for dark environments, bad for outdoors". [page] ([Thomann](https://www.thomannmusic.ch/novation_launchpad_mini_mk3_reviews.htm?rating=3)) Pale pads that glow whole are the common way, and this is what comes of it.

**Ours, worked out again.** The old sum (2026-12-19) was for a 1 mm line behind smoke, with a stronger light than the one bought since, and with no pale keys. Since then the sharps and the eight became pale and glow whole. This is how many times as bright each looks lit as unlit: white first, then the weakest colour. 1.4 is the least an eye is sure of (Claude's sums, with the light that gets out guessed):

| | By a window, 3,000 lux | Open shade, 10,000 | Sun, 50,000 |
|---|---|---|---|
| **As drawn** | | | |
| White key, pale line, front row | 2.8, 1.8 | 1.5, 1.2 | 1.1, 1.0 |
| White key, pale line, back row | 1.9, 1.4 | 1.3, 1.1 | 1.1, 1.0 |
| Pale sharp that glows whole, front row | 1.5, 1.2 | **1.1, 1.1** | 1.0, 1.0 |
| Pale sharp that glows whole, back row | 1.2, 1.1 | **1.1, 1.0** | 1.0, 1.0 |
| Each of the eight, glowing whole | 1.1, 1.1 | **1.0, 1.0** | 1.0, 1.0 |
| A knob's ring, behind the smoke | 15, 6.9 | 5.3, 2.8 | 1.9, 1.4 |
| **A thin line that is black until it lights, and a stronger light** | | | |
| White key, front row | 14, 5.8 | 4.8, 2.5 | 1.8, 1.3 |
| White key, back row | 7.3, 3.4 | 2.9, 1.7 | 1.4, 1.1 |
| Pale sharp, front row | 15, 6.2 | 5.1, 2.6 | 1.8, 1.3 |
| Pale sharp, back row | 7.9, 3.6 | 3.1, 1.8 | 1.4, 1.2 |
| Each of the eight | 7.9, 3.6 | 3.1, 1.8 | 1.4, 1.2 |

- **The pale keys are the fault.** If twice as much light got out as guessed, a pale sharp would still be at 1.3 in open shade. If only half as much got out, the dark line would still be at 2.0 or more.
- **A stronger light alone does not cure it:** a pale sharp in the front row goes from 1.1 to 1.4, in white only.
- **The dark line alone nearly does:** 1.7 to 2.7 in white with today's light.
- **The rings and the strip were right all along,** because they sit behind the smoke.
- **Full sun stays hard for the keys.** White reads there and most colours do not. The rings and the strip still do in white.

**The change this suggests (D-107, a proposal, because it is how the thing looks).** Every key and each of the eight shows its light in a thin line that is black until it lights. The sharps and the eight stay pale around it. In the white keys it is the same small part in darker plastic, at no cost. The sharps and the eight need 21 more small mouldings, about 1.05 dollars an instrument at 1,000 and 0.53 at 10,000. The stronger light is cheaper than today's under the keys, which gives back about 0.33. So about 70 cents at 1,000 and 20 at 10,000 (Claude's estimate).

- **The stronger light:** XINGLIGHT XL-3528RGBW-HM, two to three times as bright as ours: red 150 to 200, green 400 to 600, blue 120 to 180 mcd at 20 mA. [page] (its datasheet) It is 0.0207 dollars at 10,000 and more, 314,400 in stock. [page] ([LCSC C2843813](https://www.lcsc.com/product-detail/C2843813.html)) Today's gives about 100, 180 and 50 [page] ([EVERLIGHT 19-337](https://datasheet.chipsmall.com/19-337-R6GHBHC-A01-2T/196125.pdf)) and costs 0.0352.
- **As drawn in the end (revision 34):** NATIONSTAR's FM-Z1921RGBA-SH, brighter still and only 2.15 x 2.05 mm, so it stands in the switch's own window and the plate needs no extra hole (S-93). The lines above and below are about a light that was not taken.
- **It does not fit where today's sits.** It is 3.5 x 2.8 x 1.9 mm, and the window in the switch is 5 x 2.25. It needs a small hole of its own in the steel plate, in front of the switch. The plate passes its strength run by very little (2.01 where 2 is the least), so that run has to pass again. If it does not, today's light behind the dark line is still far better than what is drawn.

**Also weighed**

- **Pale keys that glow whole, as drawn:** lovely in the dark, lost by a bright window.
- **Dark sharps with a pale line:** they read, but the pale-on-dark look that tells the rows apart goes.
- **Both at once:** a pale cap that still glows softly round the dark line in the dark. Worth trying on the bench, since it is the same two parts.

**What is left.** Nobody has measured ours. T-4 puts the two kinds side by side outdoors.

## Solved here already

The list was once seven. Four went because the design dropped what caused them: a speaker beside a live microphone, a wheel with a motor that had to be smooth and crisp by turns, a spinning weight under each key, and a latch under each key. The switch, its sensor and its spring were solved by buying them. The 3D model shows that every part fits and moves without touching another, and four strength runs pass on it. All of that is on paper. Nothing has been built.

## The one sample that settles them

Three white keys and a sharp on a piece of plate, with real switches, wires bent by hand, printed caps and a small board; and beside it, four caps with lights behind them, to be carried outdoors. A few hundred dollars and about two weeks for the parts to come (Claude's estimate). It answers T-3 and T-4. It comes before any mould, and the moulds are the largest thing that is paid for once.

## Not read, and unsure

- **How much light gets out of a cap.** Guessed: a tenth through a line, nearly half through a whole pale cap. It is the guess that everything in the table leans on.
- **How far the light travels along the line.** Today's light enters it near its back end. It may fade towards the front.
- **The switch's own guide.** How much it helps to keep a long key level is in no datasheet.
- **What is inside an Xkey.** Not found.
- **Failed or refused, and left alone:** Perfect Circuit, Piano Clack, Pioneer DJ's forum, GitHub, Lines, Discchord, Lumatone's help pages, Everlight's own pages.
- Someone qualified should check the wire, the plate and the lights before anything is made.
