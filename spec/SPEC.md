# The instrument: specification

Revision 33, 2026-12-26. It has no name yet (Q-13). Rendered from `spec/instrument.toml`; do not edit this page. One file holds the design, its parts and its prices. Every page and picture is made from it, and a check fails when anything disagrees with it.

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid, on which one person builds a looping band live, plays over it, and can walk away to play guitar while it runs. It runs Sonido, the owner's own audio engine in Rust, and shows the harmony as it is played.

![The instrument, from the 3D model](../model/outside.png)

**Where the production power is.** Arrangement, sampling and sound: eight tracks that hold anything, 64 clips in eight sections built and launched live, any track the sound engine or a sampler, and loops that move with new chords.

| Mark | What it means | How many |
|---|---|---|
| The owner's | decided by the owner, in their own words | 28 |
| Decided | decided by Claude on the owner's order (R-42); the owner can overturn it | 17 |
| Proposed | Claude's proposal for how it plays or looks; waits for the owner's yes | 24 |

"(Claude's sums)" marks arithmetic, and "(Claude's estimate)" a guess with no price or measurement behind it. Sizes in millimetres, weights in grams, money in US dollars.

## At a glance

|  |  |
|---|---|
| Size | 262 × 156.5 × 47.8 mm, 71% of the Orchid's footprint |
| Weight | 1,264 g; the Orchid is 1,800 g |
| Keys | 32 full-travel keys in two rows, C3 to B3 and C4 to G5, 50 mm long, with speed, release and pressure |
| Controls | 8 knobs, one wheel, 8 chord keys. No other button, fader or touch |
| Tracks | 8, each holding anything, with 8 clips; 8 sections; any metre |
| Sound | Sonido, on every track: synth engine or sampler |
| Screen | 2.4 inches, 320 × 240 pixels, seen from every side, 1,000 nits |
| In and out | MIC, GUITAR / LINE, PEDAL, OUT L / MONO, OUT R, PHONES, MIDI IN, MIDI OUT, USB-C; 2 small speakers |
| Processors | Rockchip RK3566 with 1 GB LPDDR4 and 8 GB eMMC; Raspberry Pi RP2354B |
| Key to sound | 3.4 ms (Claude's sums) |
| Battery | 25 Wh, about 5.6 hours of playing, 2.6 flat out (Claude's sums) |
| Cost, landed in the United States | $275 each from a run of 1,000; $218 from 10,000 (Claude's sums) |
| Price | $799, sold direct, on its own page, in the United States first. The owner's: D-106. Proposed: D-101 |

**Decided, and not drawn yet: eleven things on the back, six of them doing more, and their names on top too** (D-053, owner). The table of the back and the pictures here still show what each did before. What the six do is in research/2026-12-26-sockets-battery-speakers.md. It waits for Q-30, below.

**Decided, and not drawn yet: the debut has no speakers of its own** (D-090, owner). The sound path, the power, the parts and their prices, the ends and the pictures here still show two small ones. It waits for Q-30, below.

**Decided, and not drawn yet: the whole hood 3.8 mm lower, at the same slope** (D-105, owner). Every number, picture and shape here still shows it as it was, 47.8 mm high. Drawn, it is 44.0, by the places in research/2026-12-26-space-and-material.md. It waits for Q-30, below.

**Decided, and not drawn yet: a thicker wire in closer holes, and a soft strip under both ends of every white key** (D-108, decided). The 3D model still shows a 1.5 mm wire with 0.1 mm of play in its rail, and bare steel under the ends. It waits for Q-30, below.

![The face from above, to scale](../drawings/face.png)

## Waiting for the owner's yes

How it plays and looks, where the owner has not decided yet. The drawings and the 3D model show these as proposed. One that sends you to a question below is not drawn yet.

|  | What | Why | What it costs to make | Also weighed |
|---|---|---|---|---|
| D-033 | The screen's picture: two equal rings round the border, and the rest for the chord's name and the staff | The middle is as large as the two rings allow, and the names stay readable from 40 cm. Every chord turns the cell of its root white, a suspended or a diminished one too. | nothing: it is software |  |
| D-036 | Each note stands on the staff of its own pitch | A low note played by the right hand is still a low note. Middle C is on the top staff. | nothing: it is software | Each hand on its own staff: the instrument cannot see hands, and one hand holds both rows (R-36). |
| D-039 | Each of the eight does one thing on every note, and keys pressed together stack | The near row gives the same chord and the far row adds the same interval on every note, in a key or out of one, so the hand learns one thing. | nothing: it is software | A label for every chord: a menu. |
| D-041 | One colour for each kind of sound; white is now, red is what a click will keep | One meaning for each colour across the face. Bass's yellow is close to the screen's yellow for the fifth chord (2.6 in CIEDE2000, where under 5 reads as one at a glance). T-4 tries aqua for bass beside it. | nothing: the lights are there |  |
| D-047 | A click on an empty knob, with nothing played, starts the sound's own part | A beat in one click, for a singer or a guitarist who wants to start now. It is asked for by name, so it is no surprise. | nothing in parts; beats and bass lines have to be made for the sounds | A row of drum buttons: wasted face. A list of patterns: a menu. |
| D-048 | The pedal: its first switch keeps, its second goes to the next section | The two things a guitarist needs with both hands on a guitar. | nothing: the socket is there, and any two-switch pedal works |  |
| D-059 | It wakes as it slept, but stopped; the first time, with a chord sound in your hands, in C | You can play at once, and nothing starts by itself. | nothing: it is software |  |
| D-062 | Loops move with new chords | 16 bars built once become a verse and a chorus. The owner agreed to the direction ("I totally agree with you"), and has not heard it. | nothing: it is software |  |
| D-063 | The room: an effect that rings in the chord being played | Drums, voice and guitar sound as if they belong to the song. A knob holds it like any other sound. | nothing: it is software |  |
| D-066 | A recorded sound can be cut up across the keys | It is how a voice or a guitar becomes something to play. | nothing: it is software |  |
| D-067 | A muted loop goes on in silence, so it comes back where it would have been | It never comes back out of step with the rest. | nothing: it is software |  |
| D-070 | One patch holds the whole sound | Choosing a sound is one act. | nothing in parts; patches have to be made |  |
| D-074 | Finish a song on it, or open the session in Ableton | A song can be finished without a computer, or carried on with one (R-31). | nothing in parts; the export is work on the editor |  |
| D-079 | You play the outside of the chord; it plays the inside | The owner starts from roots and then looks for the top note (R-35). Play any note inside and it gives way to you (R-36). | nothing: the back row is there | A roller for voicings: one more control, and it chooses the top note for you. |
| D-081 | A knob turns for level and clicks for mute, and its ring is the whole loop | The most common acts, level and mute, take one hand and no look. | nothing: the rings are there |  |
| D-082 | An empty knob finds the next sound: turn to try, click to keep | The empty knob is already where the part will go. The eight show its clips while it is held (D-093), so the wheel chooses the kind of sound. | nothing: it is software |  |
| D-083 | KEY is one finger across Maj and Min, TEMPO across Sus and Dim; then roll the wheel | Neither earns a button (R-33). The two must go down within a fiftieth of a second of each other (Claude's starting value), so sliding from one to the other changes nothing. | two words marked by laser on the front lip |  |
| D-084 | Push the wheel: volume, stop and start | Volume and stop are always under the thumb. | nothing: the wheel presses already |  |
| D-092 | The look: orange ends that glow, gold behind the smoke, pale sharps | High-quality and classy, and a little groovy, a little rock-n-roll and a little psychedelic (R-22). | about 3 dollars for the orange ends, the gold print and the smoked deck (Claude's estimate) | Walnut ends. The metal in one deep colour. A strip of amplifier cloth across the back. |
| D-101 | 799 dollars, sold direct | The Orchid, twelve keys and no inputs, sells out at 649. A shop would keep 30 to 40%. | none | 699: about 100 dollars less kept on each. 899: near the Digitakt's 1,099, and a harder first yes. |
| D-102 | A bass, chords and a solo, each on its own keys | R-36: a root under the little finger, a third and a fifth above it, and a solo in the right hand, at once. Hold a knob, touch a key, and that sound takes the row from there up. | nothing: it is software | A split point in a menu. One sound under every key: the bass and the solo would have to share it. |
| D-107 | Every key and each of the eight shows its light in a thin line that is black until it lights | Daylight lights up pale plastic. In open shade a pale key that glows whole looks at most 1.1 times as bright lit as unlit, and an eye is sure of 1.4 (S-46). A line that is black until it lights, with a stronger light behind it, looks 3 to 5 times as bright in white, and about twice in the weakest colour (Claude's sums). Cockpits have done it so for decades (S-85). The sharps and the eight stay pale around the line. The stronger light (S-84) needs a small hole of its own in the steel plate, so the plate's strength run has to pass again. See Q-30. | 21 more small mouldings, less a cheaper light: about 70 cents each at 1,000, and 20 at 10,000 (Claude's estimate) | Pale keys that glow whole: lovely in the dark, lost by a bright window. Dark sharps with a pale line: the pale-on-dark look that tells the rows apart goes. Only a stronger light: a pale sharp in the front row comes to 1.4 in white, and to less in any colour. |
| D-109 | A silent switch under every key, and the magnet in the key itself | Key players love a light sprung key that is quiet and soft at both ends, and hate clack and sponge (S-91). A key is nearly as loud coming back up as going down, and only something soft inside the switch stops that (S-92). Gateron sells such a switch for the same hole at half the shop price of its magnetic one, in three weights that clip in, so a player can change the feel (S-90). Its contacts are not used: a small magnet in each key is read by the same kind of sensor as now, so what is read is the key. It would take the place of the magnetic switch (D-086). The push stays about as it is. The travel becomes 3.2 mm, 0.3 less, and the switch is rated for 60 million presses, not 100: 23 years at an hour a day of two hits a second (Claude's sums). Each magnet is closed into its key for good, because a loose one is dangerous if swallowed. See Q-30. | about 5 dollars less an instrument at 1,000, and 3 less at 10,000 (Claude's estimate) | The magnetic switch as it is: plastic lands on plastic inside it, at both ends. A silent magnetic one: no maker was found with a low one, so it would be made to order. Hammond's leaf springs moulded as one comb: no switch at all, and perhaps 3 dollars less again at 10,000, after a mould and a year of proof (Claude's estimate). It is the way back if the wire fails. Rubber domes: the sponge that players hate. |
| D-110 | The keys fit themselves to the player: how they answer a touch, and how deep they speak | A session player of twenty years nearly took a keyboard back until they changed how it answers their touch (S-91). Here, when it is asked to, it listens to a minute of soft, normal and hard playing and sets that by itself. The web editor can change it or put it back. Each sound says how deep a key speaks: drums and organs at the very top, the rest about 1 mm down, where a soft note comes some 20 ms sooner than it would at the bottom (Claude's sums). Each key learns where its own top and bottom lie. | nothing: it is software | One fixed response for everyone: right for some hands, and a reason for others to send it back. A list of curves to choose from: a menu, and a guess. |

## How it compares

|  | Price | Size, mm | Weight, g | Battery | Tracks | Played on | 48 V microphone | Guitar | Sections | Metre | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **This** | $799 | 262 × 156.5 × 47.8 | 1,264 | about 5.6 hours | 8 | 32 keys, 8 chord keys | one | yes | 8, copied live | any, shown in light |  |
| Orchid | $649 | 305 × 190 × 50 | 1,800 | yes | one loop | 12 keys | no | no | one | in a submenu | S-02, S-50, S-66 |
| Move | $549 | 313.5 × 146.3 × 34 | 970 | up to 4 hours | 4 | 32 pads | no | through another box | clips in a grid | a number in a menu | S-49, S-63, S-66 |
| Push 3, standalone | $1,799 | 380 × 318 × 45 | 3,950 | 2 to 2.5 hours | many | 64 pads | none stated | yes | Live's scenes | a number under a held button | S-62 |
| MPC Live III | $1,699 | 435 × 256 × 67 | 3,900 | up to 4 hours | 32 and 16 | 16 pads | two | not a true one | a grid, 8 by 8 | a field | S-49, S-65 |
| Deluge | $1,699 | 305 × 208 × 46 | 1,500 | 6 hours and more | many | 128 pads | no | line | rows | by the clip's length | S-49, S-65 |
| OP-XY | $2,299 | not read | not read | 16 hours | 8 and 8 | two octaves of button keys | no | line | scenes and songs | not found | S-50 |
| RC-505mkII | not read | 420 × 234 × 67 | 1,800 | none | 5 | a voice or an instrument | two | two | memories | fixed before recording | S-49, S-64 |

## The body

*The owner's: D-003, D-054, D-105. Decided: D-087*

|  |  |
|---|---|
| Width, over the ends | 262 mm |
| Depth | 156.5 mm |
| Height, table to the top of the ends | 47.8 mm |
| Sockets stand out behind | 3.7 mm |
| Weight | 1,264 g |
| Metal, width | 252 mm |
| Metal, depth | 154 mm |
| Each end | 5 mm thick |
| Each end reaches in front of the metal, and behind it | 1.5, 1 mm |
| Floor | 1.6 mm |
| Back wall | 2.6 mm |
| Front lip, above the metal's underside | 12.5 mm |
| Hood lies back | 18.5 degrees |
| Hood's front edge: from the front of the metal, and up from its underside | 104.2, 29.2 mm |
| Feet | 2.5 mm |
| Metal | one extrusion of aluminium: floor, front lip, key step, hood and back wall in one piece (D-054, owner) |
| How it closes | the three trays (front keys, back keys and hood) and the main board are joined on a cradle and tested while open. The hood's two cables are unplugged again, and the metal is pushed over the key trays and the main board, which is held a little forward and then pushed back until its sockets meet the wall. The hood slides in from the right and is plugged in through the open end. The battery goes in from the left; two ends and eight screws close it |
| The main board sits forward while the metal goes on | 6.4 mm |
| Heat | the processor presses a soft pad on the metal floor; no fan |

## The look

*Proposed: D-092, D-107*

|  |  |
|---|---|
| The metal | black, anodised, with its words marked by laser |
| The ends | fluorescent orange acrylic, whose edges gather the light and glow |
| The hood's face | smoked, so a light shows only when it is lit; gold rays printed behind it spread from the screen |
| The keys and the eight | dark naturals with a 2 mm line of light, on the top and down the front; pale sharps that glow whole; the eight pale, and glowing whole |
| The wheel and its deck | clear, with curling gold lines printed under it, in a smoked deck with the same lines |

## The face

*The owner's: D-080, D-001, D-003, D-030, D-060*

|  |  |
|---|---|
| The rule | Beside the front row, the wheel, and to its right the eight in two rows of four. Nothing else is in that area. The hood holds eight knobs, the screen between knobs 4 and 5, and the strip of lights on its crest. |
| The places | what goes where is the owner's; the exact millimetres are Claude's, worked out on the 3D model |
| A sharp's switch, behind the white keys' in its row | 22.5 mm |

x is measured from the middle, y from the front of the metal.

| What | x | y |
|---|---|---|
| Front row, C3 to B3: white keys | -115.5, -94.5, -73.5, -52.5, -31.5, -10.5, 10.5 | caps 4.5, 53.5; switches 19 |
| Front row: sharps | -107.04, -81.96, -45.06, -21, 3.06 | switches 41.5 |
| Back row, C4 to G5: white keys | -115.5, -94.5, -73.5, -52.5, -31.5, -10.5, 10.5, 31.5, 52.5, 73.5, 94.5, 115.5 | caps 54.5, 103.5; switches 69 |
| Back row: sharps | -107.04, -81.96, -45.06, -21, 3.06, 39.96, 65.04, 101.94 | switches 91.5 |
| Wheel, 40 mm across | 42.5 | 29 |
| Its deck, 42.5 × 49 mm, printed PUSH + TURN VOLUME and PUSH STOP | 42.5 | 29 |
| The eight, each 14.25 × 24 mm, near row: Maj, Min, Sus, Dim | 72.125, 87.375, 102.625, 117.875 | 16.5 |
| The eight, far row: M7, 7, 9, 6 | 72.125, 87.375, 102.625, 117.875 | 41.5 |
| Knobs 1 to 8, 16 mm across | -113.45, -88.35, -63.25, -38.15, 38.15, 63.25, 88.35, 113.45 | 23.7 up the hood |
| Screen's window, 49.4 × 37 mm | 0 | 23.7 up the hood |
| Strip, 80 lights in one even row | -119.475 to 119.475 | 43.4 up the hood |

Marked on the front lip: KEY under Maj and Min, TEMPO under Sus and Dim.

### Heights, above the metal's underside, keys up

|  | mm |
|---|---|
| Front naturals | 16.9 |
| Front sharps | 21.9 |
| Back naturals | 24.9 |
| Back sharps | 29.9 |
| Hood's front edge | 29.2 |

## The keys

*The owner's: D-001, D-005, D-006, D-104. Decided: D-007, D-008, D-009, D-086, D-088, D-108. Proposed: D-109, D-110*

|  |  |
|---|---|
| Key length, front to back, with its gap | 50 mm |
| White keys, centre to centre | 21 mm |
| White key's top, without the gaps | 20.3 × 49 mm |
| Sharp | 8.5 × 24.5 mm |
| Sharps stand above the white keys by | 5 mm |
| The back row stands higher by | 8 mm |
| Top of a white key in front, above the metal's underside | 16.9 mm |
| Travel | 3.5 mm |
| Force | 30 gf at the top rising to 50 gf at the bottom, the switch maker's own figures (S-73) |
| Switch | Gateron's low-profile magnetic switch, one under every key and each of the eight |
| What keeps a key level | beside each white key's switch a greased rail holds a bent steel wire that ties the cap's two ends together, so it sinks level |
| Plate | black stainless steel, floating in silicone along both long edges |
| Under the front row | a plain silicone sheet on the floor; every switch's foot stands on it, so a palm goes straight into the floor |
| How it is read | a magnetic sensor under every switch: speed, release and pressure. A drum sound can fire at the very top of the travel |

## The eight

*The owner's: D-080. Proposed: D-039*

|  |  |
|---|---|
| What they do | The near row is the kind of chord, the far row what is added. Tap to keep a kind on, tap again to let it go, or hold to use it only while held. |
| Acts on | the chord keys and chords in the key act on whichever sound a key plays, except drums |
| One finger | the caps sit so close that one finger on a seam presses two, and one where four meet presses four |

|  |  |
|---|---|
| Near row | Maj, Min, Sus, Dim |
| Far row | M7, 7, 9, 6 |

| Pressed together | Gives |
|---|---|
| Maj + M7 | major seventh |
| Min + 7 | minor seventh |
| Sus + 9 | suspended ninth |
| Dim + 6 | diminished seventh |
| Maj + 7 | dominant seventh, with two fingers |
| Min + Sus + 7 + 9 | minor eleventh, one finger where the four meet |
| Maj + 7 + 9 + 6 | thirteenth |

## The knobs

*The owner's: D-060. Decided: D-091*

|  |  |
|---|---|
| What it is | lead-free brass, one piece, finely grooved, with stiff grease in a milky bearing; turns for ever and clicks 0.3 mm |
| How it is read | a ring magnet on the knob's foot and two sensors under the light board: the angle from their ratio, the click from their strength, and no contact to wear out |
| Its ring | sixteen windows in four groups of four, and one thin ring hugging the knob |
| The ring's inner and outer edge, from the knob's centre | 10, 12.3 mm |
| Lights in each | 20 |

## The wheel

*Decided: D-052*

|  |  |
|---|---|
| What it is | clear acrylic on a brass hub in an oil-filled bearing, its lights under it; turns for ever and presses 0.6 mm |
| How it is read | a magnet on its shaft and two sensors under the board: the angle from their ratio, the press from their strength |
| Ticks | a small tapper under it gives one tick a step while it changes something in steps; morphing is smooth and silent |
| Lights | 24 |

## The strip

*The owner's: D-094*

|  |  |
|---|---|
| What it shows | One even row along the hood's crest. A light is a beat, and a light left dark is the bar line, so the row forms any metre. |
| Now | the beat now is brightest, with a short fading trail |
| If the metre changes | a loop keeps its length in beats |

| Metre | The strip shows |
|---|---|
| 4/4 | 16 bars, in groups of four |
| 3/4 | 16 bars of three |
| 5/4 | 8 bars at a time |
| 6/8 | 8 bars at a time: two threes, the first of each brighter |
| 7/8 | 8 bars at a time: two, two and three, the first of each brighter |

## The screen

*The owner's: D-030, D-031, D-032, D-038*

|  |  |
|---|---|
| The picture | One view, never two. The circle of fifths, squared off, fills the border in two rings of equal thickness: the twelve major keys outside, their relative minors inside. The key's six chords are lit in colour, and the chord sounding is white. |
| Only shows | nobody touches it, and nothing needs it in full sun |

![The screen at rest and while things are held](../drawings/screen.png)

### The screen's panel

*Decided: D-096*

|  |  |
|---|---|
| Panel | 2.4 inches, 320 × 240 pixels, seen from every side, 1,000 nits |
| Picture | 48.96 × 36.72 mm |
| Pixel | 0.153 mm |
| Glass | 60.3 × 42.7 mm |
| Where | under a window in the light board, behind the smoked face |

### The middle of the screen

*Proposed: D-033, D-036*

|  |  |
|---|---|
| At rest | the chord's name over a double staff with the key signature, its Roman numeral between the staves, and the notes sounding now, each on the staff of its pitch |
| While something is held | that thing instead: a track's eight clips, the eight sections, the key, the tempo or the metre; a knob's name and value while it turns |
| Naming a chord | a chord is named once no new note has come for about 60 ms (Claude's estimate); fewer than three notes are named as notes |
| In the rings | the chord sounding turns one cell white: its root's, on the inner ring if its third is minor and on the outer ring if not. So a suspended or a diminished chord has a cell too |

### The picture's sizes

*Proposed: D-033*

|  |  |
|---|---|
| Keys on each side | 3 |
| Clockwise from the top left | F; C; G; D; A; E; B; F♯; D♭; A♭; E♭; B♭ |
| Outer and inner ring, top and bottom | 3.05, 3.05 mm |
| Both rings at the sides, against top and bottom | 1.8 times as thick |
| Line between two keys | 0.35 mm |
| Room round a name | 0.25 mm |
| The m of a minor, against its letter | 0.7 times as tall |
| Between two lines of the staff | 1.53 mm |

|  |  |
|---|---|
| Lettering | major 3; minor 2.4; name 4.2; numeral 3.4; held 4.2; held number 6; small 2 mm |

| Colour on the screen |  |
|---|---|
| Line | `#000000` |
| Middle | `#0d0d10` |
| Unlit outer | `#363636` |
| Unlit inner | `#2b2b2b` |
| Unlit ink outer | `#d8d8d8` |
| Unlit ink inner | `#b8b8b8` |
| Lit ink | `#1a1a1e` |
| Sounding | `#ffffff` |
| The chord I of the key | `#fc966c` |
| The chord ii of the key | `#fcaeba` |
| The chord iii of the key | `#fceaa8` |
| The chord IV of the key | `#fc7e84` |
| The chord V of the key | `#fcd25a` |
| The chord vi of the key | `#fcbaa2` |

## Drawings

Cut through in two places. The colours only tell the pieces apart, and the numbers are those of the parts list.

![The 3D model cut through a key of each row, a knob and the battery, and through the wheel, a sharp and the screen](../model/cut.png)

![From above, from behind and from the right, to scale, with every size that matters](../drawings/sizes.png)

## What the lights mean

*Proposed: D-041, D-081*

|  |  |
|---|---|
| The rule | A light in a key, a ring or the wheel wears the colour of the kind of sound it belongs to. White is now: a key pressed, the chord sounding, the beat, a value the wheel is changing. Red is what a click will keep, and nothing else. Dark is empty, or outside the key. |
| Keys | a dim line in the sound's colour; the notes of the chord playing now are bright; a key pressed is white |
| The wheel | how far the sound in your hands is morphed, in that sound's colour; while the wheel changes anything else, how far along that is, in white |
| A ring while its loop plays | the whole loop, clockwise from the top: what has gone is bright, what is to come is dim |
| A ring that is muted | the thin ring bright, the windows very dim, so the state never rests on colour alone |
| A ring that waits | it blinks until the bar line |
| The sound in your hands | the thin ring alone; for a microphone or a guitar the windows show its level, and a full ring is too loud |
| Never colour alone | each track also has its fixed knob, each chord its cell and its name |

| Colour |  |
|---|---|
| Drums | `#ff8c42` |
| Bass | `#ffd23f` |
| Chords | `#7bd88f` |
| Lead | `#4cc9f0` |
| Pad | `#b388ff` |
| Mic | `#ff7ac6` |
| Line | `#e9d8a6` |
| Keep | `#ff3b30` |
| Now | `#ffffff` |

## How it plays

*The owner's: D-002, D-018, D-071. Proposed: D-047, D-048, D-066, D-079, D-081, D-082, D-083, D-084, D-102*

|  |  |
|---|---|
| The rule | Hold a thing, pick with the eight, turn the wheel (D-071, owner). Nothing guesses, nothing plays by itself, and what is asked lands on the next bar line (R-38, owner). |
| Click or hold | a press is a click when it is shorter than a third of a second, turns less than ten degrees and nothing else is touched during it. Any other press is a hold, and never a click, so a hold can never mute or stop (Claude's starting values) |

### Chords and notes

| Do this | It gives |  |
|---|---|---|
| Front row, with a kind of chord on | the root | Proposed: D-079 |
| Back row, same hand | the top note; the instrument fills the notes between, close under the top so they hardly move, and lights them | Proposed: D-079 |
| Play the third, the fifth or a tune yourself | exactly what you play; every note held on the chord's keys goes into the chord | Proposed: D-079 |
| Hold a knob and touch a key | that sound takes the row from that key up, so a bass, chords and a solo each have keys of their own | Proposed: D-102 |
| No kind of chord on | both rows are a plain keyboard (R-05, owner) | The owner's: D-001 |

![Both hands on the face, and what each thing does](../drawings/how-it-plays.png)

### The controls

|  | Turn | Push in and turn | Click | Hold |  |
|---|---|---|---|---|---|
| **An empty knob** | try the sounds of that kind | the length to keep | keep the last full round of that length; with nothing played, start the sound's own part: a kit's beat, or a bass that follows the chords (D-047) | its eight clips on the eight; the wheel rolls through the kinds of sound; a key touched is where this sound starts (D-102) | Proposed: D-082 |
| **A knob with a loop** | level | filter | mute, or bring back; keep, if a pass is waiting (red) | its eight clips on the eight; the other seven knobs shape its sound: Tone, Shape, Attack, Release, Space, Echo, Drive; the wheel changes its patch; a key touched is where this sound starts, and a recorded sound is cut up across the keys from there. Double click: hear it alone, until the next | Proposed: D-081, D-066 |
| **The wheel** | morph the sound in your hands | output volume | stop on the next downbeat; push again before it to play on; push when stopped to start from the top | the eight sections on the eight | Proposed: D-084 |
| **Maj and Min together, one finger (KEY)** | roll the wheel: the key walks the circle of fifths, a tick a step | push the wheel: major or minor | chords in the key, on or off | the screen shows the circle with the new key | Proposed: D-083 |
| **Sus and Dim together, one finger (TEMPO)** | roll the wheel: beats a minute | push the wheel and roll: the metre (D-094, owner) | tap four times: the tempo | the other six are the feel: straight, swung, and the click | Proposed: D-083 |
| **The pedal** |  |  | first switch: keep what was just played. Second switch: the next section |  | Proposed: D-048 |

## Tracks, clips and sections

*The owner's: D-060, D-061, D-014*

|  |  |
|---|---|
| Tracks | 8 |
| What a track is | One under each knob. A track holds anything: the sound engine, a sampler, a voice or a guitar. Each loop keeps its own length, and all of them go round on one clock. |
| A loop's length | 1, 2, 4, 8, 16 bars |
| It starts from | 16 bars |

![Clips under a knob, sections under the wheel, and the strip in five metres](../drawings/sections-and-metres.png)

### Clips

*The owner's: D-093*

|  |  |
|---|---|
| Each track | 8 |
| How to reach them | hold the knob: the eight are its clips, read like a page, far row first |
| A lit key | it holds a loop; the bright one is playing. Press it and it takes over on the next bar |
| A dark key | it is empty. Press it and the next loop kept on that knob goes there |
| The bright key again | the last layer comes off; press once more and it is back |
| On the screen | the same two rows of four, with each loop's length in bars |

### A new clip's length

*Proposed: D-082*

|  |  |
|---|---|
| How it is set | with the knob and a dark key held, roll the wheel. So the length can be set on a knob that already holds loops |

### Sections

*The owner's: D-093, D-095*

|  |  |
|---|---|
| How many | 8 |
| How to reach them | push the wheel in and hold: the eight are eight sections |
| A lit key | press it and every track goes there on the next bar |
| A dark key | press it and everything playing is copied there, with its mutes, with no change to the ear |
| Made by | copying what is playing, then muting parts or playing one part again |
| On a change | a track with nothing of its own in the new section plays on |
| Remembers | its mutes |
| On the screen | the same two rows of four, with the tracks each section holds |

### Keeping what was played

*The owner's: D-093*

|  |  |
|---|---|
| A click | keeps the last whole phrase of the length chosen, counted from the top of the clock. It may come at any time in the round after the good one |
| Shown first | those bars glow red on the strip before the click |
| On a clip that sounds | the pass goes on top |
| On a clip that is muted | the pass takes its place, so a bad take needs no undo |
| When | it lands on the next bar line, and the ring blinks until it does |
| No guessing | the length is the one chosen; the tempo is tapped, rolled or clocked; the key is set by hand |

### What else a loop can do

*Proposed: D-062, D-067, D-074, D-059*

|  |  |
|---|---|
| New chords | a loop remembers its place in the chord, so new chords in the left hand move the bass and the melody with them (the owner agreed to the direction) |
| A muted loop | keeps going round silently, so it comes back where it would have been |
| Finishing a song | playing the sections through is the song, kept as a stereo take and its parts; or the session opens in Ableton with tracks, clips and scenes |
| What is kept | every clip, section, sound and setting is written to storage as it is made, and is there after sleep, a flat battery and the next day |
| A new tempo | recorded sound stretches to follow, at the same pitch |
| On waking | as it slept, but stopped, and with the headphones turned low; the first time, a chord sound in your hands, in C, with nothing looping |
| In a minor key | the chord on the fifth is minor, as in the owner's own app |

## Sound

*The owner's: D-068*

|  |  |
|---|---|
| The engine | Sonido: synth engines, 36 effects, rigs that morph between two settings, and a theory crate that knows keys, chords and the smallest moves between them |
| Patches | synth, sound and effect patches and rigs are made in Sonido's web editor and loaded over USB |
| No menus | anything that would need a menu, a name or a word lives in the editor on a laptop |

### What a sound holds

*Proposed: D-063, D-070*

|  |  |
|---|---|
| One patch | one patch holds the whole sound: the synth or sample, its effects, its morph and, for drums, a beat |
| The room | an effect a knob holds like any other sound: whatever is sent to it rings in the chord being played |
| Gain | for a microphone or a guitar, Drive is the input's gain, set by hand |

## The electronics

*Decided: D-057, D-096, D-103*

|  |  |
|---|---|
| What | Two processors on four boards. The main one runs Sonido, the loops and the screen. The second one reads every key, the knobs and the wheel, and drives every light, so a key is read on time however busy the main one is. |
| Made from | chips their makers sell today. Each one's shop number, its price and the stock on the day it was read are under Parts. A run of 1,000 is ordered ahead; no shop's shelf holds all of it |
| The cables between the boards | flat, 0.5 mm apart, straight, at the right-hand end |
| Ways in each cable | 20 |

| What is inside | Chip | On | Does |
|---|---|---|---|
| Main processor | Rockchip RK3566 | Main board | Sonido, the loops, the screen |
| Memory | 1 GB LPDDR4 | Main board | the loops being played |
| Storage | 8 GB eMMC | Main board | sounds, clips, sessions |
| Power chip | Rockchip RK817-5 | Main board | supplies, charger, gauge, headphones |
| Sound converter | TI TLV320AIC3204 | Main board | two in, four out |
| Back sockets | mic, guitar, L, R, phones | Main board | preamp, drivers, speaker amplifier |
| USB-C and MIDI | USB 2; MIDI in and out | Main board | charging, editor, computer, clock |
| Second processor | Raspberry Pi RP2354B | Back key board | reads the hands, drives the lights |
| Back row | 20 sensors, 20 lights | Back key board | a pair under every key |
| Front row, wheel, the eight | 22 sensors, 44 lights | Front key board | under the keys and the wheel, and the tapper |
| Knobs, rings, strip | 16 sensors, 320 lights | Light board | under the knobs and along the crest |
| Screen | 2.4 inches, 320 × 240 | Light board | the circle and the staff |
| Battery | two flat lithium cells | Under the back row | in a steel tin, and comes out |

|  | From | To | By | Carries |
|---|---|---|---|---|
| 1 | Second processor | Main processor | SPI | keys, knobs, wheel; what to light |
| 2 | Main processor | Screen | SPI | the picture |
| 3 | Main processor | Sound converter | I2S | sound in and out |
| 4 | Sound converter | Back sockets | analogue | microphone, guitar, left, right, speakers |
| 5 | Main processor | Power chip | I2S, I2C | headphone mix, battery state |
| 6 | Power chip | Back sockets | analogue | headphones |
| 7 | Main processor | Memory | LPDDR4, 32 bits | everything running |
| 8 | Main processor | Storage | eMMC, 8 bits | everything kept |
| 9 | Main processor | USB-C and MIDI | USB 2, serial | patches, sessions, sound, MIDI |
| 10 | USB-C and MIDI | Power chip | 5 V, 3 A | charging |
| 11 | Battery | Power chip | 3.7 V | power |
| 12 | Back row | Second processor | analogue, SPI | key heights in, lights out |
| 13 | Front row, wheel, the eight | Second processor | analogue, SPI, I2C | key heights in, lights and ticks out |
| 14 | Knobs, rings, strip | Second processor | analogue, SPI, I2C | knob angles in, lights out |

The same numbers stand on the lines of the picture.

![Every chip and board, and what passes between them](../drawings/system.png)

### Main processor

*Decided: D-057, D-096*

|  |  |
|---|---|
| Chip | Rockchip RK3566, four Cortex-A55 cores at up to 1.8 GHz |
| Memory | 1 GB LPDDR4, one chip, 32 bits wide |
| Storage | 8 GB eMMC |
| Runs | Linux with a real-time kernel; Sonido, the looper and the screen, all in Rust |
| Why this one | the cheapest chip found that is likely to run eight tracks of Sonido with effects, and is sold with its own power chip |
| Proved by | T-1 proves it on a bought board before any board is laid out |
| If it fails | the next chip up, Rockchip's RK3576, on the same plan; never a bought module |

### Second processor

*Decided: D-057, D-096, D-103*

|  |  |
|---|---|
| Chip | Raspberry Pi RP2354B, two Cortex-M33 cores at 150 MHz, 2 MB of flash inside |
| Runs | Rust, with nothing under it: keys, knobs, wheel, tapper, power key, every light |
| After the power key | the keys light within a twentieth of a second, while the main processor wakes |
| Pins it has | 48 |

| Pins used for | How many |
|---|---|
| analogue inputs, one for each sixteen-way switch | 5 |
| address of the sixteen-way switches | 4 |
| power to the five groups of sensors | 5 |
| light drivers: clock, data, six selects, enable | 9 |
| link to the main processor: four wires and an attention line | 5 |
| I2C to the tapper's driver and the room light sensor | 2 |
| power key and its light | 2 |
| wake and asleep, to and from the main processor | 2 |
| **Used** | **34** |

### Boards

|  | Size, mm | Layers | Where | Carries |
|---|---|---|---|---|
| Main board | 220 × 38, with an ear 15.4 × 8.3 | 6 | back of the floor, processor underneath against a soft pad on the metal | processor, memory, storage, power chip, sound converters, preamp, every socket |
| Light board | 251.2 × 45.4 | 4 | in the hood, behind the black mask and the smoked face | the strip's lights, the rings' and the rims', their drivers, the knobs' sensors, the room light sensor, the plug for the screen |
| Front key board | 251.2 × 46.8 | 4 | under the front row, the wheel and the eight | the sensors and lights of the front row, the wheel and the eight, their drivers, the tapper and its driver |
| Back key board | 251.2 × 39.4 | 4 | under the back row | the second processor, the back row's sensors and lights, their driver |

### Cables

|  | Length, mm | Carries (ways) |
|---|---|---|
| Front key board to back key board | 36 | ground 3; 3.3 V 1; 5 V for lights 1; sensor readings 2; switch address 4; sensor power 2; light drivers 5; I2C to the tapper's driver 2 |
| Back key board to main board | 42 | ground 4; 3.3 V 2; 5 V for lights 3; link to the main processor 5; power key and its light 2; wake and asleep 2; loading the second processor 2 |
| Back key board to light board | 50 | ground 3; 3.3 V 1; 5 V for lights 2; knob readings 1; switch address 4; sensor power 1; light drivers 6; I2C to the room light sensor 2 |
| Light board to main board, for the screen | 36 | ground, one beside each fast line 11; 3.3 V 1; backlight 2; clock, data, select, data or command, reset, start of a picture 6 |

### Reading the hands

*Decided: D-055, D-097*

|  |  |
|---|---|
| Sensor | MT9102ET, a plain magnetic sensor, 1.6 mV a gauss at 3.3 V |
| A reading takes | 2 microseconds |
| Passes a second | 8,000 |
| Knob sensors read on each pass | 2 |
| Groups, powered one by one | front keys; the eight and the wheel; back keys, left; back keys, right; knobs |
| Each draws | 6 mA |
| Resting | a group whose keys are still is powered for 80 microseconds, a thousand times a second, and goes to full speed within a millisecond of the first movement (Claude's sums) |
| Levels | each switch's own top and bottom are measured in the factory and again as it is played, so no key drifts |

| Worked out from the face |  |
|---|---|
| Sensors | 58: 1 under each of 40 keys, 2 under each of 8 knobs, 2 under the wheel. Front key board 22; back key board 20; light board 16 |
| All of them on | 348 mA |
| Sixteen-way switches | 5: front key board 2; back key board 2; light board 1 |
| Read on every pass | 42 sensors, and 2 of the knobs', in 88 of the 125 microseconds a pass has (Claude's sums) |

### Lights

*Decided: D-055, D-096*

|  |  |
|---|---|
| Kinds | small colour lights in the rings, the rims, under the wheel and in the eight; brighter colour lights under the keys; a white and a red side by side at each place on the strip |
| Lights a driver can hold | 216 |
| Why two under the front row | a driver lights its rows in turn, so the fewer lights it holds, the brighter each can be. The front keys have one to themselves; the wheel and the eight share the other |
| Dimming | 62,500 dimming cycles a second and at least 4,600 refreshes, so a phone's camera sees no flicker (Claude's sums from the driver's datasheet, S-77) |
| Daylight | a sensor behind the smoked face sets the brightness for sun, stage or a dark room |

| Worked out from the face |  |
|---|---|
| Lights | 384: 192 small colour, 32 brighter colour, 80 white, 80 red. Front key board 44; back key board 20; light board 320 |
| Drivers | 6: light board 3; front key board 2; back key board 1 |

## Sound in and out

*The owner's: D-053, D-090. Decided: D-055*

|  |  |
|---|---|
| Rate | 48,000 samples a second, 24 bits |
| Microphone | 48 V through two matched 6.81 kilohm resistors, then two quiet transistors and an op-amp, then the converter's left input, whose own 0 to 47.5 dB of gain replaces a gain knob |
| Guitar or line | a buffer of 1 megohm, then the converter's right input. Guitar or line is a setting, so there is no switch |
| Outputs | left and right through a quiet driver at line level. With nothing in the right socket, the left carries both, so left alone is mono (R-09, owner) |
| Headphones | from the power chip's own converter, so they can carry the click and nothing else does |
| Speakers | from the main converter's second output through a small amplifier. Off while headphones or an output is plugged in, and they never carry the live microphone, so they cannot howl |
| A microphone of its own | none (R-38, owner) |

## The back, from the left as seen from the front

*The owner's: D-053*

x is measured from the middle, and up from the metal's underside.

| Label | x, mm | Up, mm | Hole, mm | Socket | Does |
|---|---|---|---|---|---|
| MIC | -93 | 17.05 | 22.4 | takes XLR or 6.35 mm, held by a spring | a microphone, with 48 V when switched on |
| 48 V | -74 | 7.1 | 4.6 × 2.6 | slide switch | power for a condenser microphone |
| GUITAR / LINE | -58 | 12.69 | 11.4 | 6.35 mm | a guitar, a bass or a line, through the effects, and loopable |
| PEDAL | -37 | 12.69 | 11.4 | 6.35 mm | a two-switch pedal of the common kind; nothing needs it |
| OUT L / MONO | -16 | 12.69 | 11.4 | 6.35 mm | left, or everything in mono |
| OUT R | 3 | 12.69 | 11.4 | 6.35 mm | right |
| PHONES | 22 | 11.55 | 6.4 | 3.5 mm | headphones, with the click if wanted |
| MIDI IN | 37 | 11.55 | 6.4 | 3.5 mm | clock and notes in, wired the standard way, type A (S-78) |
| MIDI OUT | 52 | 11.55 | 6.4 | 3.5 mm | clock and notes out, wired the same way |
| USB-C | 70 | 6.23 | 9.5 × 3.8 | USB-C | charging, patches, sessions, sound and MIDI to a computer |
| POWER | 90 | 8.55 | 8.4 | lit key | sleep and wake |

## Power

*The owner's: D-089. Decided: D-097*

|  |  |
|---|---|
| Battery | two flat lithium cells side by side in wiring, end to end in place, 110.5 × 40 × 6.2 mm each, with a safety board and a heat sensor |
| Energy | 25 Wh |
| Share that can be used | 0.92 |
| Where it sits | a closed steel tin under the back row; four screws take the left end off and an orange ribbon pulls it out |
| Power chip | RK817-5: the processor's supplies but for its cores', the charger, the battery gauge, the clock, and the headphones' converter |
| Charging | USB-C at 5 V and 3 A from any charger; no fast-charge chip. About 2.5 hours asleep, 4 while playing (Claude's sums) |
| Sleep | the power key puts it to sleep, never off, so the session is where it was. Asleep, about three weeks (Claude's sums) |
| Heat | charging stops when the cells reach 45 C; at 60 C it warns, keeps everything and sleeps |
| Other supplies | four small boosts: 5 V for the lights, 5 V for the speakers, 48 V for the microphone, about 6 V for the screen's own light. One supply for the processor's cores. Two quiet 5 V supplies, plus and minus, for the sound |
| Lost in the supplies | 0.12 |
| Measured | every load below is Claude's estimate from datasheets; T-7 measures them |

| Load, watts | Playing | Flat out |
|---|---|---|
| Processor, memory and storage | 2.00 | 2.50 |
| Lights | 0.50 | 2.00 |
| Screen | 0.25 | 0.70 |
| Key, knob and wheel sensors | 0.35 | 1.15 |
| Second processor | 0.10 | 0.10 |
| Sound: converters, preamp, drivers | 0.30 | 0.40 |
| Microphone's 48 V | 0.00 | 0.40 |
| Speakers | 0.10 | 0.60 |
| **From the battery, with what the supplies lose** | **4.1** | **8.9** |
| **Hours** | **5.6** | **2.6** |

## Firmware

*Decided: D-098*

|  |  |
|---|---|
| Who does what | the second processor turns magnets into notes with a speed and a time, and lights what it is told. The main one turns notes into sound, keeps the loops, and draws the screen |
| Clock | one sample clock, the converter's. Every loop, light and MIDI tick is counted from it, so nothing drifts apart. When another machine's clock comes in, the tempo follows it (R-08, owner) |
| Saving | a clip is written to storage while it is being played, and the session's state on every change. Pulling the battery loses at most the last second |
| Updates | from the web editor over USB. Two copies of the system are kept, so a failed update starts the old one |
| Rescue | hold the power key for ten seconds to restart; hold it with C and B on the front row to start the old copy |
| Radio | none: no Wi-Fi and no Bluetooth |

| From key to sound | ms |
|---|---|
| Key read | 0.13 |
| Decided, and sent to the main processor | 0.2 |
| Two buffers of 64 samples | 2.67 |
| Converter | 0.4 |
| **All of it** | **3.4** |

- Memory: eight tracks of 16 bars at 40 beats a minute, stereo, take about 295 MB; the system and Sonido about 200 (Claude's estimate). 1 GB leaves room; whether 512 MB would do is measured in T-1.
- Storage: a session with all 64 clips full of recorded sound, 16 bars at 90 beats a minute, takes about 0.8 GB, so about eight fit beside the sounds; clips of notes take almost nothing (Claude's sums).

## Safety and rules

*Decided: D-099*

|  |  |
|---|---|
| Checked by | Claude, on the 3D model and on paper. Nobody qualified has checked it. Someone qualified must, before anything is built or sold. |

- The cells have 1 mm to swell in their tin, and the pack is bought with its own shipping test reports.
- A steel wall stands between the battery's plug and the acrylic end, and a clip closes the notch its lead comes through.
- The acrylic ends burn slowly and can splinter: nothing hot touches them, and their edges are rounded.
- When the cells grow hot, charging stops, and then the instrument sleeps (the temperatures are under Power). A hot car can still harm them, and the manual says so.
- Nothing outside is live above 5 V but the microphone socket, whose 48 V is limited to 14 mA.
- Headphone level starts low after every sleep.
- Edges a hand can reach are broken by at least 0.3 mm; no gap between keys can trap a finger.

| Where | What it must pass |
|---|---|
| United States | FCC Part 15 B, for radio noise |
| European Union | CE: electromagnetic compatibility, RoHS, and the battery regulation 2023/1542, which from 18 February 2027 asks that the owner can take the battery out (S-54); it can |
| Everywhere it is shipped | UN 38.3 for the battery, IEC 62133-2 for the cells, IEC 62368-1 for the whole |

## Hard problems and tests

Each is something in the metal and plastic that no page, sum or drawing can settle. It has to be built and touched.

|  | Problem | Solved already | Left | Settled by |
|---|---|---|---|---|
| HP-1 | **The key's motion.** Level, quiet and unchanged through years of drumming. Our white key is 49 mm long and stands on one switch. Pressed near an end it wants to tip, and the wire that stops it has to be a little loose, so it can rattle. | Every computer keyboard levels its long keys with such a wire, and one that uses our switch's family is praised for being quiet (S-88). Gateron sells a twin of our switch that lands softly both ways (S-90). | Nobody has shown it on a key this long that is drummed on for years. On a keyboard with silent switches the space bar, a long key on such a wire, still slaps (S-92). So a thicker wire and a soft strip come first (D-108). | T-3 |
| HP-2 | **The key's feel.** It has to feel like an instrument to a keyboard player and still drum well. A piano key throws a weight; ours pushes a spring, so it can feel like typing. | A magnet reads the whole press. People already drum on mechanical keys that read pressure, and like them (S-89). And key players do love a light sprung key when it is quiet, soft at both ends and answers a light touch (S-91). | Whether this spring, on this key, is an instrument. No number settles it; the owner's hands do, and the first touch costs 17 dollars (T-11). The spring can be changed without a new mould. | T-3 |
| HP-3 | **Lights readable under the hands, in daylight.** Daylight lights up the plastic itself, so a lit key has to beat its own brightness in the sun. | Cockpit buttons are made to be read in full sun: black until lit, a small lit area, a dark filter, a strong light (S-85). A hobbyist cured a DJ controller with stronger lights (S-86). | On paper our rings and the strip read in open shade, and a pale key that glows whole does not (D-107). Nobody has measured it. | T-4 |

|  | Test | How | Passes when | Before |
|---|---|---|---|---|
| T-1 | Sonido on a bought RK3566 board | eight tracks, effects on each, a morph, the screen running, buffers of 64 samples, for an hour | no dropout; two of the four cores left mostly free; memory used written down | any board is laid out |
| T-2 | Sleep and wake | wake it a thousand times with sound, screen and USB in use | keys lit in 0.05 s, sound in 2 s, nothing lost | any board is laid out |
| T-3 | One octave on a bench, its twelve keys each built a little differently: bought switches, printed caps, wires bent by hand, a cut plate, a small board | silent switches in three weights with a magnet in the cap, and the magnetic switch beside them (D-109); wires of 1.5 and 1.8 mm, a loose fit and a close one; with and without a soft strip under the ends: press each at its front edge and its back; drum on them; run one ten million times, about 12 days; the owner plays them | both ends within 0.3 mm of level; no rattle at arm's length; pressing one key moves no other key's reading by 0.1 mm; the owner's yes to the feel | any mould is cut |
| T-4 | Lights outdoors: a key, a ring and a length of strip behind the smoked face | a pale cap that glows whole beside one with a line that is black until it lights, with today's light and a stronger one; in open shade and in sun, about 10,000 and 50,000 lux, from playing distance; with aqua beside yellow for the bass (D-041) | bright states read at 10,000 lux; what does not is written down and the brightness raised | the light board is laid out |
| T-5 | The face at full size, printed and with moving keys | the owner plays it: fast on the sharps, one finger on the seams of the eight, thumb on the wheel | no slip off a sharp; one finger presses two of the eight nine times in ten | any mould is cut |
| T-6 | The microphone's stage | 150 ohm source, 48 V on, lights running, 40 dB of gain | input noise at or under -125 dBu, no whine from the lights | the second set of boards |
| T-7 | Power and heat | measure every load; play to empty; charge at 40 C; leave it in the sun | five hours of normal play; no surface over 48 C; it stops charging, and sleeps, at the temperatures under Power | the second set of boards |
| T-8 | Drops | 0.75 m onto wood, on each corner and face, with the battery in | it plays on; the tin is shut; nothing sharp | any mould is cut |
| T-9 | A real session | the owner builds a song with a second section, sings over it, and walks off to play guitar | their yes | the campaign |
| T-10 | The extruder's word on the thin metal | send the body's section to two extruders: a floor 1.6 mm thick, 154 mm wide, 6063-T5. Ask whether they can push it, and how flat they hold it. A makers' guide advises about 2.4 mm for a shape this wide (S-81) | a written yes; if not, a floor of 2 mm, which adds about 42 g (Claude's sums) | a die is paid for |
| T-11 | Which spring, and which landing | the maker's own sample board, 16.99 dollars: 35 of its low switches, silent ones and a magnetic one among them (S-90). The owner presses and taps them, soft, hard and fast | the owner names the one or two their fingers like | the octave of T-3 is built |

### Strength, on the computer

Each part must take at least 2 times its load. Estimates on the 3D model, not tests of a real part.

|  | Part | Takes, times the load | Bends, mm |
|---|---|---|---|
| The heel of a hand hits the back row | back key plate | 2.01 | 0.18 |
| A palm lands on the eight | front key plate | 2.16 | 0.26 |
| Someone leans on the hood | smoked face | 2.61 | 0.45 |
| A cable is yanked | extrusion | 2.54 | 0.09 |

The plates and the back wall pass with little to spare. A palm on the eight goes mostly into the switches' feet, which stand on the mat; the plate is checked with 80 N of a 200 N hit.

## The 3D model

|  |  |
|---|---|
| What | The whole instrument in 3D, to size: model/source, and model/instrument.step.gz for any other program. tools/check.py holds the face above to it. |
| Bodies | 345 |
| Of them, only light or print | 52 |
| Not drawn | glue; grease; resistors, capacitors and other small electronic parts; the wires from the main board to the speakers |
| Guessed | the length of the screen's own ribbon; the small plugs' and chips' exact places on the boards, which the board house sets |

## What it costs

*Decided: D-100. Prices read on 2026-12-25.*

| One instrument, dollars (Claude's sums) | Run of 1,000 | Run of 10,000 |
|---|---|---|
| Keys and the eight | 24.50 | 14.30 |
| Reading the hands | 13.26 | 13.24 |
| Lights | 6.88 | 6.68 |
| Knobs | 9.60 | 5.92 |
| Wheel | 2.45 | 1.61 |
| Screen | 9.11 | 6.85 |
| Processor, memory and storage | 50.76 | 50.71 |
| Power | 19.06 | 14.36 |
| Sound | 3.72 | 3.60 |
| Sockets | 10.30 | 10.16 |
| Boards and cables | 31.57 | 21.42 |
| Body | 14.10 | 10.04 |
| **Parts** | **195.31** | **158.89** |
| Lost in building and testing, 3% | 5.86 | 4.77 |
| Building, testing, box | 15.70 | 10.10 |
| Duty into the United States, 25.4% | 55.08 | 44.13 |
| Sea freight | 3.00 | 0.50 |
| **Landed in the United States** | **274.95** | **218.39** |

Of the parts' cost, 44% at 1,000 and 54% at 10,000 rests on prices read on a shop's page. The rest is Claude's estimate, with no quote behind it. A price counts as read when it is read on the shop's public page on that day, at the break nearest below the number the run needs. Where no lower price was read, 10,000 instruments use the same one. Quotes for the switches, the battery, the body and the memory would move the total most.

**Watch:** working memory is expected to stay scarce all through 2027, and storage to fall by a fifth to a quarter by its end (S-74); so the memory is the price to watch. **Not counted:** the firmware and the work on Sonido, the free plugin, marketing, returns, payment and campaign fees, tax.

### Paid once

|  | Dollars | Basis |
|---|---|---|
| Moulds for the keys, the line of light and the chord key; a die for the plates | 30,000 to 50,000 | (Claude's estimate) a small keyboard's tools |
| Moulds for the small parts: rail, light mask, knob bearing and washer, wheel, its deck and bearing, speaker holder, power key, lead clip | 12,000 to 30,000 | (Claude's estimate) ten small mouldings, several to a tool |
| Tools for the body: one die, machining fixtures, print screens | 2,800 to 9,000 | (Claude's estimate) one extrusion die and simple fixtures |
| Test fixtures for the line | 20,000 to 55,000 | (Claude's estimate) four stations |
| Main board laid out by a design house that knows the processor | 15,000 to 40,000 | (Claude's estimate) one board, two rounds |
| Radio-noise and safety testing for the United States and Europe | 8,000 to 15,000 | (Claude's estimate) no radio in it |
| **All of it** | **87,800 to 199,000** | (Claude's sums) |

### Price, and what is kept

*The owner's: D-106. Proposed: D-101*

|  | Run of 1,000 | Run of 10,000 |
|---|---|---|
| Sold at $799, direct, on its own page, in the United States first | $799 | $799 |
| Landed | $275 | $218 |
| Its share of what is paid once | $88 to $199 | $9 to $20 |
| **Kept from each sale** | **$325 to $436, 41% to 55%** | **$561 to $572, 70% to 72%** |
| For comparison: 2.5 times landed, the usual rule | $687 | $546 |

## Parts

All 88 lines. The same list for a spreadsheet is `spec/parts.csv`. Each price is for one, in dollars, in a run of 1,000 and of 10,000. "Read" is a price read on the shop's page; "estimate" is Claude's. The numbers in the picture are those of the list.

![The 3D model pulled apart, each piece with its number and name in the parts list](../model/apart.png)

### Keys and the eight

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-01 | White key, eight shapes from one mould | ABS, charcoal, satin. Moulded | 19 | 0.12 | 0.05 | estimate: from moulded keycap prices |  |
| P-02 | Line of light, pressed into each white key | Milky polycarbonate. Moulded | 19 | 0.05 | 0.025 | estimate: a small moulding |  |
| P-03 | Pale sharp, glows whole | Milky polycarbonate. Moulded | 13 | 0.12 | 0.05 | estimate: as a key cap |  |
| P-04 | Chord key with its word | Milky polycarbonate. Moulded, word printed | 8 | 0.16 | 0.08 | estimate: a key cap and a print |  |
| P-05 | Low-profile magnetic key switch | Gateron KS-33CF10B030NW-D272 | 40 | 0.35 | 0.22 | estimate: from the retail price of its packs; the maker must quote | any maker's low-profile magnetic switch in the KS-33 footprint |
| P-06 | Leveller under each white key: wire and rail, greased | Spring steel, 1.5 mm; acetal, black. Wire bent and blacked; rail moulded | 19 | 0.07 | 0.04 | estimate: as a keyboard's wire stabiliser |  |
| P-07 | Key plate, front and back | 301 stainless steel, half hard, 1.2 mm. Laser-cut at 1,000, stamped at 10,000; coated black | 2 | 1.10 | 0.75 | estimate: about 0.12 kg of steel each, its cutting and its coat |  |
| P-08 | Silicone strip along each plate's long edges | Silicone, 50 Shore A, black. Extruded, cut | 4 | 0.15 | 0.09 | estimate: extruded strip, cut |  |
| P-09 | Quiet mat under the front row | Silicone, 40 Shore A, 1 mm. Die-cut | 1 | 0.30 | 0.17 | estimate: die-cut sheet, no holes |  |

### Reading the hands

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-10 | Second processor | Raspberry Pi RP2354B; LCSC C39843328 | 1 | 1.34 | 1.34 | read at 1,000 and more; 3,779 in stock | RP2350B (C42415655) with 2 MB of flash beside it |
| P-11 | Magnetic sensor | NOVOSENSE MT9102ET; LCSC C5447698. Turns the height of a magnet into a voltage | 58 | 0.1657 | 0.1657 | read at 6,000 and more; 0 in stock | JSMSEMI JSM602 (C2900635), 0.135 at 6,000 |
| P-12 | Sixteen-way switch | TI CD74HC4067SM96; LCSC C98457. Hands the sensors to the processor in turn | 5 | 0.2515 | 0.2515 | read at 1,000 and more; 6,647 in stock | the same type from Nexperia or HGSEMI |
| P-13 | Power switch for a group of sensors | AOS AO3401A; LCSC C15127. Lets still keys rest, to save the battery | 5 | 0.0445 | 0.0428 | read at 3,000 and more; at 6,000 and more for 10,000 instruments; 1,077,015 in stock | any P-channel transistor in the same case |
| P-14 | Crystal, 12 MHz | YXC Crystal Oscillators X322512MSB4SI; LCSC C9002. The second processor's clock | 1 | 0.0574 | 0.0468 | read at 500 and more; at 6,000 and more for 10,000 instruments; 274,060 in stock |  |
| P-15 | Tapper's driver | TI DRV2605LDGSR; LCSC C527464. One tick a step under the wheel | 1 | 0.7651 | 0.7651 | read at 1,000 and more; 8,529 in stock |  |

### Lights

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-16 | Colour light, 1 × 1 mm: rings, rims, wheel, the eight | XINGLIGHT XL-B1010RGBT-HF; LCSC C22464515 | 192 | 0.004 | 0.004 | read at 100,000 and more; 85,100 in stock | any 1010 colour light with four legs |
| P-17 | Colour light, brighter: under the keys | EVERLIGHT 19-337/R6GHBHC-A01/2T; LCSC C264519 | 32 | 0.0352 | 0.0352 | read at 10,000 and more; 5,010 in stock | any 1.6 mm colour light with six legs |
| P-18 | White light: the strip | XINGLIGHT XL-1608UWC-04; LCSC C965808 | 80 | 0.0029 | 0.0029 | read at 48,000 and more; 5,196,600 in stock | any 0603 white |
| P-19 | Red light beside each white one: the bars a click will keep | XINGLIGHT XL-1608SURC-06; LCSC C965799 | 80 | 0.0022 | 0.0022 | read at 48,000 and more; 5,405,000 in stock | any 0603 red |
| P-20 | Light driver | AWINIC(Shanghai Awinic Tech) AW20216SQNR; LCSC C7385556 | 6 | 0.6612 | 0.6612 | read at 1,000 and more; 280 in stock | Lumissil IS31FL3743B, 198 lights each, seven of them |
| P-21 | Room light sensor | LITEON LTR-303ALS-01; LCSC C364577 | 1 | 0.2606 | 0.2606 | read at 1,000 and more; 7,925 in stock |  |
| P-22 | Light mask: a window for every light | ABS, black, 1.2 mm. Moulded | 1 | 0.35 | 0.15 | estimate: one flat moulding |  |

### Knobs

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-23 | Knob, cap and shaft in one piece | Lead-free brass C69300, about 9 g. Turned, 60 grooves, lacquered | 8 | 0.95 | 0.60 | estimate: a little over turned aluminium |  |
| P-24 | Knob's bearing, whose rim is the thin ring of light | Milky polycarbonate. Moulded | 8 | 0.10 | 0.05 | estimate: a small moulding |  |
| P-25 | Snap washer | Acetal. Moulded | 8 | 0.02 | 0.01 | estimate: a small moulding |  |
| P-26 | Ring magnet, 7 × 4 × 2 mm | Ferrite | 8 | 0.08 | 0.05 | estimate: bought |  |
| P-27 | Click dome, 4 mm | 304 stainless steel | 8 | 0.05 | 0.03 | estimate: bought |  |

### Wheel

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-28 | Clear wheel, gold lines printed under it | Clear acrylic. Moulded, printed | 1 | 0.90 | 0.46 | estimate: a clear moulding and a print |  |
| P-29 | Hub | Lead-free brass C69300. Turned | 1 | 0.35 | 0.20 | estimate: a small turned part |  |
| P-30 | Bearing | Oil-filled acetal. Moulded | 1 | 0.06 | 0.03 | estimate: a small moulding |  |
| P-31 | Wave washer and clip | Spring steel | 1 | 0.08 | 0.05 | estimate: bought |  |
| P-32 | Magnet | Neodymium | 1 | 0.06 | 0.04 | estimate: bought |  |
| P-33 | Smoked deck round the wheel, gold lines printed on it | Smoked acrylic. Moulded, printed | 1 | 0.35 | 0.18 | estimate: a moulding and a print |  |
| P-34 | Tapper, 8 mm, the kind in phones | LEADER LD0832AA-0099F; LCSC C2682305 | 1 | 0.6533 | 0.6533 | read at 1,000 and more; 671 in stock | any 8 × 3.2 mm linear motor for 1.8 V |

### Screen

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-35 | Screen panel | Orient Display AFY240320B0-2.4 | 1 | 8.61 | 6.50 | estimate: a distributor's price at 1,000; a guess at 10,000 | any 2.4-inch panel with a picture of the same size, dimmer |
| P-36 | Coat against reflections, on the face over it |  | 1 | 0.50 | 0.35 | estimate: by area |  |

### Processor, memory and storage

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-37 | Processor | Rockchip RK3566; LCSC C2943786 | 1 | 9.09 | 9.09 | read at 102 and more; 1,260 in stock | none with the same legs; RK3576 is the next chip up |
| P-38 | Memory, 1 GB LPDDR4 | SAMSUNG K4F8E3S4HD-MGCL; LCSC C2920231 | 1 | 27.17 | 27.17 | read at 30 and more; 456 in stock | Micron MT53E256M32D1KS-046, same footprint; a 512 MB chip also fits it |
| P-39 | Storage, 8 GB eMMC | SAMSUNG KLM8G1GETF-B041; LCSC C499918 | 1 | 14.04 | 14.04 | read at 112 and more; 208 in stock | any 153-ball eMMC of 8 GB or more |
| P-40 | Crystal, 24 MHz | YXC Crystal Oscillators X322524MOB4SI; LCSC C70590. The main processor's clock | 1 | 0.0565 | 0.0468 | read at 500 and more; at 6,000 and more for 10,000 instruments; 134,860 in stock | any 24 MHz crystal of the same size and load |
| P-41 | Crystal, 32.768 kHz | EPSON Q13FC13500004; LCSC C32346. Keeps time while asleep | 1 | 0.0812 | 0.0744 | read at 500 and more; at 6,000 and more for 10,000 instruments; 270,985 in stock |  |
| P-42 | Supply for the processor's cores | Silergy SYR827PKC; LCSC C111839 | 1 | 0.2342 | 0.2342 | read at 1,000 and more; 3,237 in stock | TCS TCS4525, driven by the same Linux driver |
| P-43 | Heat pad to the metal floor | Silicone, 0.5 mm | 1 | 0.10 | 0.06 | estimate: die-cut |  |

### Power

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-44 | Power chip | Rockchip RK817-5; LCSC C5179490 | 1 | 1.57 | 1.54 | read at 1,000 and more; at 4,000 and more for 10,000 instruments; 130 in stock | none; it belongs with the processor |
| P-45 | Boost supply | XI'AN Aerosemi Tech MT3608; LCSC C84817 | 4 | 0.0466 | 0.0466 | read at 300 and more; 136,820 in stock | many makers sell the same type |
| P-46 | Quiet plus and minus 5 V for the sound | TI TPS65133DPDR; LCSC C134100 | 1 | 0.6019 | 0.6019 | read at 1,000 and more; 7,142 in stock | two small supplies in its place |
| P-47 | Rest of the 48 V supply: coil, doubler, filter, matched resistors |  | 1 | 0.55 | 0.40 | estimate: by its parts |  |
| P-48 | Battery pack, with its shipping reports | Two cells of size 6240110, lithium polymer, 3.7 V; safety board, heat sensor and plug. Joined and fitted by a pack house | 1 | 15.00 | 11.00 | estimate: a pack house must quote |  |
| P-49 | Battery's steel tin: tray, lid, label, foam, the clip over its lead | 304 stainless steel, 0.4 and 0.3 mm; polyimide film; soft polyurethane foam; acetal, black. Laser-cut and bent, or stamped | 1 | 1.15 | 0.63 | estimate: small sheet-metal parts |  |

### Sound

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-50 | Main sound converter, two in and four out | TI TLV320AIC3204IRHBR; LCSC C24109 | 1 | 1.10 | 1.10 | read at 1,000 and more; 45 in stock | TI TLV320AIC3254, same legs |
| P-51 | Quiet op-amp: microphone and guitar | TI OPA1678IDR; LCSC C192421 | 1 | 0.6453 | 0.6453 | read at 1,000 and more; 140 in stock | TI OPA1642 |
| P-52 | Quiet transistor for the microphone | Nexperia BC807-40,215; LCSC C57316 | 2 | 0.0143 | 0.0117 | read at 600 and more; at 9,000 and more for 10,000 instruments; 102,540 in stock | onsemi BC807-40LT1G (C82369) |
| P-53 | Output driver | TI NE5532DR; LCSC C7426 | 2 | 0.0622 | 0.0568 | read at 500 and more; at 5,000 and more for 10,000 instruments; 83,390 in stock | many makers sell the same type |
| P-54 | Speaker amplifier | DIODES PAM8403DR-H; LCSC C17337 | 1 | 0.2634 | 0.2634 | read at 1,000 and more; 1,341 in stock | many makers sell the same type |
| P-55 | Speaker, 28 mm across, 5.2 mm thick, 8 ohm, 1.5 W | Dragonstate HDK-280852-1C; LCSC C36499313 | 2 | 0.6585 | 0.6585 | read at 1,000 and more; 109 in stock | Same Sky CMS-28528N-L152, the same size, about 2.41 (S-53) |
| P-56 | Speaker's holder and foam seal | ABS, black; closed-cell foam. Holder moulded | 2 | 0.12 | 0.07 | estimate: a small moulding and foam |  |

### Sockets

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-57 | Microphone socket, XLR and 6.35 mm in one, held by a spring | Neutrik NCJ6FA-H-0 | 1 | 1.91 | 1.91 | estimate: as its twin with a latch, read at 1,000 and more (LCSC C368458) | REAN RCJ6FA-H-0 |
| P-58 | 6.35 mm socket, metal nose and nut | Neutrik NMJ6HCD2; LCSC C368502 | 4 | 1.76 | 1.76 | read at 1,000 and more; 726 in stock | REAN's like one |
| P-59 | 3.5 mm socket, lying flat | XKB Connection PJ-325C5-B; LCSC C2884945 | 3 | 0.2063 | 0.1956 | read at 2,500 and more; at 5,000 and more for 10,000 instruments; 780 in stock | the same socket in another colour (C692438), 14,465 in stock |
| P-60 | USB-C socket | Korean Hroparts Elec TYPE-C-31-M-12; LCSC C165948 | 1 | 0.1051 | 0.0975 | read at 1,000 and more; at 5,000 and more for 10,000 instruments; 167,140 in stock | many makers sell the same footprint |
| P-61 | Guard against static on USB | ST USBLC6-2SC6; LCSC C7519 | 1 | 0.0964 | 0.0897 | read at 500 and more; at 6,000 and more for 10,000 instruments; 31,915 in stock | many makers sell the same type |
| P-62 | MIDI input isolator | onsemi H11L1SR2M; LCSC C20082 | 1 | 0.2993 | 0.2993 | read at 1,000 and more; 17,726 in stock | 6N138 class |
| P-63 | 48 V switch | hanxia HX SK12D07VG4; LCSC C5149833 | 1 | 0.0237 | 0.018 | read at 600 and more; at 10,000 and more for 10,000 instruments; 3,600 in stock | many makers sell the SK12D07 |
| P-64 | Switch behind the power key | SHOU HAN TS665ZJ; LCSC C557599 | 1 | 0.0227 | 0.0182 | read at 1,000 and more; at 10,000 and more for 10,000 instruments; 84,040 in stock | many makers sell the same type |
| P-65 | Power key and its light | Milky polycarbonate. Moulded | 1 | 0.20 | 0.12 | estimate: a small moulding and a light |  |

### Boards and cables

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-66 | Main board | 6 layers, 220 × 38 mm and an ear; FR4, black, 1.2 mm. Made by a board house | 1 | 7.50 | 4.90 | estimate: by area |  |
| P-67 | Light board | 4 layers, 251.2 × 45.4 mm; FR4, black, 1.6 mm. Made by a board house | 1 | 3.20 | 2.20 | estimate: by area |  |
| P-68 | Front key board | 4 layers, 251.2 × 46.8 mm; FR4, black, 1.2 mm. Made by a board house | 1 | 3.30 | 2.20 | estimate: by area |  |
| P-69 | Back key board | 4 layers, 251.2 × 39.4 mm; FR4, black, 1.2 mm. Made by a board house | 1 | 2.80 | 1.90 | estimate: by area |  |
| P-70 | Small parts: resistors, capacitors, coils, diodes |  | 1 | 3.00 | 2.00 | estimate: about 400 of them |  |
| P-71 | Soldering the main board and its sockets |  | 1 | 6.60 | 4.40 | estimate: by joints, with X-ray under the processor |  |
| P-72 | Soldering the other three boards, about 1,950 joints |  | 1 | 3.90 | 2.87 | estimate: 0.2 and 0.147 of a cent a joint |  |
| P-73 | Plug for a flat cable | XUNPU FPC-05F-20PH20; LCSC C2856803 | 8 | 0.0562 | 0.0554 | read at 4,000 and more; at 10,000 and more for 10,000 instruments; 65,570 in stock | many makers sell the same type |
| P-74 | Plug for the screen's own ribbon, 24 ways | XUNPU FPC-05F-24PH20; LCSC C2856805 | 1 | 0.0692 | 0.0538 | read at 500 and more; at 4,000 and more for 10,000 instruments; 47,780 in stock | many makers sell the same type |
| P-75 | Flat cable | 20 ways, 36, 36, 42 and 50 mm long; polyester and copper | 4 | 0.15 | 0.09 | estimate: bought, cut to length |  |
| P-76 | Leads to the two speakers |  | 1 | 0.15 | 0.09 | estimate: bought |  |

### Body

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-77 | Body: one extrusion, cut, back wall and floor machined | 6063-T5 aluminium, about 366 g. Extruded, sawn, milled, anodised black | 1 | 8.50 | 6.50 | estimate: metal by weight, and machining only on the back wall and floor |  |
| P-78 | Hood face: gold and black printed on its back | Extruded acrylic, clear, dark tint, 3 mm. Laser-cut, printed | 1 | 3.00 | 1.80 | estimate: about 40 g of sheet |  |
| P-79 | Soft strip under the hood's metal lips | Polyurethane foam, self-adhesive | 2 | 0.05 | 0.03 | estimate: bought |  |
| P-80 | End, left and right | Cast acrylic, fluorescent orange, 5 mm. Laser-cut, drilled, edges rounded | 2 | 0.75 | 0.55 | estimate: by area |  |
| P-81 | Words marked by laser, back wall and front lip |  | 1 | 0.30 | 0.15 | estimate: by time |  |
| P-82 | End screw, M3 × 12, thread-forming | Steel, black | 8 | 0.03 | 0.02 | estimate: bought |  |
| P-83 | Small screw: main board, microphone socket | Steel, black | 5 | 0.02 | 0.012 | estimate: bought |  |
| P-84 | Foot strip, 240 × 6 × 2.5 mm | Silicone, self-adhesive | 3 | 0.12 | 0.07 | estimate: bought |  |

### Building, packing and shipping

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-85 | Putting the key trays together |  | 40 | 0.03 | 0.015 | estimate: by hand, in a jig, for each switch |  |
| P-86 | Final assembly and test |  | 1 | 8.00 | 6.00 | estimate: by hand, about 70 minutes at 1,000 |  |
| P-87 | Printed box, insert, cable, card |  | 1 | 6.50 | 3.50 | estimate: bought |  |
| P-88 | Sea freight to the United States |  | 1 | 3.00 | 0.50 | estimate: by volume |  |

## Plan

*The owner's: D-026*

|  |  |
|---|---|
| Order | a free plugin with the same interface first, then the hardware campaign |

## Decisions

What each one says is under the heading it names. Here is who decided it, why, and what else was weighed. The proposed ones are near the top of this page.

### The owner's

|  | What | The owner's words | Where |
|---|---|---|---|
| D-001 | Two stacked rows of keys | "What about how organs stack keyboards like imagine ... if it had like a full octave and then like the keys are just really shallow but then there was like a stacked a second keyboard on there" | The face. The keys. Chords and notes |
| D-002 | The hands decide who plays what, and one left hand can hold both rows. R-36 is newer and wider: all ten fingers on the keys is the owner's normal state. | "that would be played with the left hand on the left side of the keyboard freeing up a person's right hand to then go and either play a melody ... or like the rest of a voicing on the higher end of the upper keyboard or while they're holding a cord also fiddle with the mini knobs and switches" | How it plays |
| D-003 | A hood like the Orchid's | "the way that the orchid is where it has like ... a little like Hood almost where like the knobs are like display buttons are like pointed at you like that could avoid the whole like oh no the knobs might snag on something" | The body. The face |
| D-005 | Both rows alike | "why not have like no difference in the length of and the sizing of the keys, between the bottom row and the top row? It seems to just overly complicate things to have two different sizes of key and two different mechanisms underneath." | The keys |
| D-006 | Keys 50 mm long | "I think 5 centimeters feels like, yeah, a good length of key" | The keys |
| D-014 | 16 bars is the length a loop starts from | "If 16 bars is the default loop length (I think it should be)" | Tracks, clips and sections |
| D-018 | No volume wheel on the side | "the volume slider on the outside, that just seems like more manufacturing cost than we need. Like, that seems easily cuttable." | How it plays |
| D-026 | A free plugin first, then the hardware campaign. The dictation wrote 'Sonnet' for Sonido, which already builds CLAP and VST3 plugins. | "we can use, like, Sonnet to create a VST or clap plugin that has the exact same, you know, interface on a screen that, like, this thing would have, and the controls of it are just mapped to, like, a keyboard or a mouse click ... Here's the VST, it's free. And if you want to back the actual standalone hardware, then boom, that's the Kickstarter." | Plan |
| D-027 | One canonical spec, and no drift | "that's the kind of drift we can't afford with this kind of product design ... before you just, like, sneak something into being canonical, we need to, you know, actually ask ourselves, what's the logistics of that? How would that piece work? Best for a human and this instrument, and also best for production cost and, like, elegance. All of these things need to be recorded in a document, not just, like, in a picture. You know, there should be a ... canonical data file that holds everything about this, that, like, is easily parsed by LLMs" | The top of this page |
| D-030 | A rectangular screen, 2.4 inches | "is that a screen and if it is then would it not just be cheaper and more powerful to have just like a rectangular screen instead of that circular one that could do more now and or in the future? ... go with the 2.4-inch screen" | The face. The screen |
| D-031 | The circle of fifths has two rings | "notice how in the app screenshots that I sent, there's like the outer ring of the major keys and then the inner ring of the minors. Like, that's the circle of fifths I'm familiar with, and I think we should go with." | The screen |
| D-032 | One view: the circle of fifths is the screen's border | "between the two views of option D that you're showing me, like, can't they essentially be combined into one thing? Where, like, you know, and also ditch the, like, bubble lettering and the bubble cells around it, like the highlighted, like, keys that are bubbles. That's ugly. Like, embrace the, you know, rectangular nature of the thing and have each key split up evenly and aesthetically pleasing in a way around the, you know, to make the border of the display just, like, you know, like with straight lines going from the outside of the ring pointing towards the center of the, like, rectangular screen. So it's like the cells are all, you know, taking up as much space as possible with just like a white line between them or like a black line between them. You see what I'm saying? That way it's like there doesn't have to be two different views." | The screen |
| D-038 | The two rings are equally thick | "the cells on the circle of fifths, or the rectangle of fifths that goes around, I think they should be equally thick. Like the inner ring shouldn't be bigger. There's no need for that. It also frees up a little bit of screen real estate." | The screen |
| D-053 | Eleven things on the back, six of them doing more, and their names on top too. The table of the back and the pictures here still show what each did before. What the six do is in research/2026-12-26-sockets-battery-speakers.md | "Yes that sounds like the move" | Sound in and out. The back, from the left as seen from the front |
| D-054 | A body of metal and smoked glass, with a character. The yes covers the metal, the smoked face and the coloured ends as parts. Each touch of the look waits in D-092. | "sounds like it would look cool as hell" | The body |
| D-060 | Eight tracks that hold anything, under eight knobs | "the 8 hood knobs should be 8 tracks that can be whatever the user wants them to be" | The face. The knobs. Tracks, clips and sections |
| D-061 | Any track is the sound engine or a sampler | "yeah I should be able to have a track either play from the sound engine or be a sampler... Maybe one day I wake up and want to have a session that's all just sampling/looping/creative effecting..." | Tracks, clips and sections |
| D-068 | Patches are made in Sonido's web editor and loaded onto it | "Should be able to create synth/sound/effect patches/rigs in the sonido web editor and load them up into the device." | Sound |
| D-071 | Hold a thing, pick with the eight, turn the wheel | "Sounds good to me" | How it plays |
| D-080 | The face: beside the front row, the wheel, then the eight in two rows of four, and nothing else. Claude's reading of R-42 as a yes: this is the face the owner had just been asked about. | "Bro if I ever see this (wrong placement of controls) ever again I'm going to be so disappointed." | The face. The eight |
| D-089 | A battery from the first run on, flat in a steel tin, and one main board with every socket | "Yes that sounds like the move" | Power |
| D-090 | The debut has no speakers of its own. The sound path, the power, the parts and their prices, the ends and the pictures here still show two small ones | "Yes that sounds like the move" | Sound in and out |
| D-093 | Session View, folded onto eight knobs and eight keys | "Yeah go with both" | Clips. Sections. Keeping what was played |
| D-094 | A strip of 80 even lights along the hood's crest that forms any metre | "Yeah go with both" | The strip |
| D-095 | A section is a copy with parts taken away, and a track plays on unless it is changed | "Yeah that sits right, go with it" | Sections |
| D-104 | Sharps 5 mm above the naturals | "Yes" | The keys |
| D-105 | The whole hood 3.8 mm lower, at the same slope. Every number, picture and shape here still shows it as it was, 47.8 mm high. Drawn, it is 44.0, by the places in research/2026-12-26-space-and-material.md | "Yeah lower the whole hood 3.8 mm throughout the design" | The body |
| D-106 | The first run is sold in the United States only | "Yes that sounds like the move" | Price, and what is kept |

### Decided by Claude, on the owner's order

|  | What | Why | Also weighed | Where |
|---|---|---|---|---|
| D-007 | Sharps 8.5 mm wide | Narrow, so a finger fits between two. | A piano's 9.5 mm: at 21 mm a key the gaps get too tight. | The keys |
| D-008 | White keys 21 mm apart | Between the two reduced sizes adult pianists already play. It is what lets two rows and the wheel fit in 262 mm. | 23.5 mm, a piano's: 290 mm wide, near the Orchid. 18 mm: cramps a big hand. | The keys |
| D-009 | The back row stands 8 mm higher | It clears the front row's sharps by 3 mm, so one hand spans both rows, and the flat battery lies in the step. | Organ manuals, 60 mm apart: two hands' work. | The keys |
| D-052 | A wheel with ticks and no motor | A motor and its drive would cost about 10 dollars (Claude's estimate) and bring a hard problem of their own, to do what a tapper and its driver do for 1.42 dollars. | A small motor inside the wheel. A clicking encoder: it could never be smooth for morphing. | The wheel |
| D-055 | Plain parts where the player never meets them | Lights with no chip in them, magnets in place of worn contacts, two transistors in place of a preamp chip. Each is as good to the hand and ear, and cheaper. | Lights with a chip in each: dearer, and they draw power while dark. | Reading the hands. Lights. Sound in and out |
| D-057 | A processor that sleeps and never switches off | The session is where it was, in two seconds. A bought computer module costs more, stands taller and cannot sleep. | Raspberry Pi's Compute Module 5: from 67.50 dollars, no sleep. RK3576: faster, dearer; the answer if T-1 fails. DDR3L memory in two chips: no cheaper today. | The electronics |
| D-086 | Every key on a bought magnetic switch, and a wire that keeps each white key level | One bought switch under all 40 gives travel, spring, speed and pressure, and its maker rates it for 100 million presses (S-42). The wire lets a finger press anywhere along a white key. | A key on its own steel arms: about twice the cost in key parts, and an unproven hinge. Standard mini keys, bought by the octave: about 13 dollars less an instrument at 1,000 (Claude's estimate), and far fewer pieces to fit. They turn on a hinge, so they are 80 to 88 mm long, and two rows would be at least 60 mm deeper (S-79). A hinged key of our own: at 50 mm it is heavy near the back. Leaf springs, as under Hammond's organ keys: level, and one more mechanism to make and prove. | The keys |
| D-087 | One extrusion, three trays, two ends, eight screws | One die makes the whole shape, and its tools cost less than one mould. | Moulded plastic: 12,000 to 50,000 dollars of tools (Claude's estimate), and the Orchid's weak point. Milled from solid: 70 to 150 dollars each (Claude's estimate). | The body |
| D-088 | Quiet, black steel under the keys | Silicone along both long edges and a mat under the front row: the steel touches no other metal, and a palm on the eight goes into the floor. | Mild steel: cheaper, and it dents. Posts under the eight: not needed once the switches' own feet stand on the mat. | The keys |
| D-091 | Solid brass knobs, in a face made of flat sheets | The knob is what the hand judges. Magnets read it, so there is no contact to wear out. Flat sheets need no mould for the face. | Aluminium knobs: a little cheaper, a third of the weight. Encoders with contacts: worn out at 30,000 turns. | The knobs |
| D-096 | The chips, each one bought, priced and with a second source where one exists | Chosen from chips on sale today, by what the instrument needs: the counts, the speeds and the pins are under The electronics. | Light drivers from Lumissil: twice the price for fewer lights each. A separate charger chip: the power chip already has one. An angle chip under the wheel: the two plain sensors that read its press read its angle too. The smaller RP2354A: 30 pins where 34 are needed. | The screen's panel. The electronics |
| D-097 | Keys at rest let their sensors rest | All 58 sensors at full speed draw 1.15 W, about a quarter of what playing takes. Resting the still ones costs five small transistors. | Sensors that draw a third as much: about 5 dollars more an instrument (Claude's estimate). A bigger battery: no room for one. | Reading the hands. Power |
| D-098 | What each processor does, and how nothing is lost | Reading the hands must never wait for the screen. Clips are saved as they are played, so there is no save button to forget. | One processor for everything: a late screen could make a late note. | Firmware |
| D-099 | The safety rules | A lithium battery, 48 volts and acrylic ends each need one. |  | Safety and rules |
| D-100 | One parts list, inside the spec | A second list went stale within a week. | A spreadsheet beside the spec: one more place to disagree. | The top of this page. What it costs |
| D-103 | One kind of flat cable, and the second processor under the back row | Four straight cables, all at the right-hand end, so the hood's two can be plugged in there before the end goes on. The second processor sits in the middle of them, so no wire crosses two boards to reach it. | Two cables of 40 ways: too wide for the gap beside the battery. The second processor under the front row: its lines would run through two cables, and each would need twice the ways. | The electronics |
| D-108 | A thicker wire in closer holes, and a soft strip under both ends of every white key | Pressed softly at its back edge, a white key as drawn sits 0.37 mm below level there, and its test allows 0.3 (T-3). A 1.8 mm wire with half the play sits at 0.18 (Claude's sums). And pressed at an end the key lands plastic on steel, which is what makes a folding piano rattle (S-87). The 3D model still shows a 1.5 mm wire with 0.1 mm of play in its rail, and bare steel under the ends | Grease alone: it quiets the wire and does not make it stiffer. Hammond's level leaf springs (S-01): the way back if the wire fails its test. | The keys |

### Turned down, and not coming back

| What | By | When | Why | Instead |
|---|---|---|---|---|
| Four hold keys for sound, key, voicing and song | the owner | 2026-12-22 | "Do those REALLY need to be dedicated buttons?" (R-33) | D-071, D-083 |
| A shift bar along the front edge | the owner | 2026-12-22 | R-33 | D-071 |
| Chord keys in two columns of four, with the wheel at the far right | the owner | 2026-12-25 | R-42 | D-080 |
| A capture bar and an undo key | the owner | 2026-12-22 | R-32: wasted face | D-093: a click on the knob keeps; a muted clip is replaced |
| A roller for voicings | Claude | 2026-12-22 | weighed under D-079 | D-079 |
| Seven named tracks and a master knob | the owner | 2026-12-22 | R-24 | D-060 |
| A microphone of its own | the owner | 2026-12-24 | "No need for it's own mic." | the socket |
| A part that carries on by itself when the hands stop | the owner | 2026-12-24 | R-38 | D-093: nothing happens unless a hand asks |
| Anything that guesses, and any AI | the owner | 2026-12-24 | R-38 | the length, tempo and key are set by hand |
| A section made by playing new chords | Claude | 2026-12-25 | artists copy and mute (R-39) | D-095 |
| 64 lights in fixed groups of four | the owner | 2026-12-25 | R-41: it cannot show another metre | D-094 |
| A round screen, and a screen that changes between two views | the owner | 2026-12-17 | D-030, D-032 | one rectangular view |
| A touchscreen, faders, and a volume wheel on the side | the owner | 2026-12-17 | D-018; looking down breaks the flow | D-084 |
| Keys on steel arms, read by coils | Claude, with the engineering | 2026-12-25 | weighed under D-086 | D-086 |
| Spinning weights, latches or magnet drag under the keys | Claude, with the engineering | 2026-12-25 | one switch gives the feel; nothing else is needed until T-3 says so | D-086 |
| A motor in the wheel | Claude, with the engineering | 2026-12-25 | weighed under D-052 | a tapper |
| Two round cells in the hood | Claude, with the engineering | 2026-12-25 | weighed under D-089 | D-089 |
| Sharps 6.5 mm above the naturals | the owner | 2026-12-25 | R-43: taller than the whole travel; 3 mm still stood when one was pressed | D-104 |

## Open questions

|  | Question | It decides |
|---|---|---|
| Q-13 | What is it called? | the name on the back, the plugin and the campaign |
| Q-26 | When you jam with other people, who is there and what are they playing? | whether another player needs a way in: a second pedal, a key colour of their own, or only the clock |
| Q-30 | Shall the debut be drawn now, with the silent switch under every key and the magnet in the key, and with every key and each of the eight showing its light in a thin line that is black until it lights? | what is under the keys and how they land (D-109), how they look (D-107), and when all that is decided and not drawn yet is drawn, in one go: the lower hood (D-105), no speakers (D-090), the back (D-053) and the wire under the keys (D-108) |

## The owner's requirements

In their own words, exactly as dictated. Newer words win over older ones.

|  | When | Their words | What it asks for |
|---|---|---|---|
| R-01 | 2026-12-16 | "Basically want a more powerful and elegant orchid" | A better, more powerful and more elegant Orchid. |
| R-02 | 2026-12-16 | "i want a hard constraint to be that this device must be smaller and even more elegant than the orchid" | Hard constraint: smaller and more elegant than the Orchid (305 × 190 × 50 mm). |
| R-03 | 2026-12-16 | "perform an entire set with it while acting as the ultimate songwriter's device" | One person performs a whole set on it; it is also a songwriter's instrument. |
| R-04 | 2026-12-16 | "actually teaches music theory and the circle of fifths and key signatures" | It teaches music theory, the circle of fifths and key signatures as it is played. |
| R-05 | 2026-12-16 | "it's just a normal keyboard mode and you can just play whatever the f*** I want ... if your left hand is holding the cord type that you want then whatever single note you press on the keyboard is going to play the whole cord that's whatever voicing is selected" | Bare keys play notes; holding a chord type makes one key play a whole chord in the selected voicing. The voicing is now the player's own top note (D-079, proposed), so no control for it is needed. |
| R-06 | 2026-12-16 | "I don't want this to become another like song a ranger where you have to like make a part and then save it ... it's not supposed to be the whole production thing it's not supposed to be a whole MPC live" | Not an arranger that makes you build and save parts, and not a whole MPC Live. Partly overtaken by R-37, which asks for a standalone production tool by name. What stands: nothing asks the player to build a part and then save it. |
| R-07 | 2026-12-16 | "I have two hands on this thing either in a hammock with it in my lap or on stage while a guitar hangs around my neck while I wait to create a moment to take my hands off and rip a guitar solo" | Both hands on it, in a hammock or on stage with a guitar on; hands leave for a guitar solo while it loops, and come back. |
| R-08 | 2026-12-16 | "The temp is set either by a dial or by tap tempo or via midi clock sync with another device" | Tempo from a dial, tap tempo, or MIDI clock from another device. |
| R-09 | 2026-12-16 | "a microphone that is going straight into the device and running a 50/50 wet/dry effected version of my vocal out to the venue mains (device should have stereo out with left only as mono out)" | A microphone straight in, its effected vocal out to the PA (about 50/50 wet and dry); stereo out where the left output alone works as mono. |
| R-10 | 2026-12-16 | "a line in so that you could like run an instrument or like a voice or like other things into it and then it also like acts as an effect module ... maybe I even have the line-in loopable" | A line input for a guitar or other instrument, through the effects; maybe loopable. Loopable: D-061. |
| R-11 | 2026-12-16 | "imagine all surround sonido my library my repo you know which we can extend however we need" | Built around Sonido, which can be extended however the instrument needs. |
| R-12 | 2026-12-16 | "an "auto bass" kinda thing happening that is tied to the current auto-chord/chord voicing/melody as well as being able to play and loop my own bass line if I want" | An automatic bass that follows the chords, as well as playing and looping your own bass line. It starts only when asked, never by itself (R-38). |
| R-13 | 2026-12-16 | "either play a drum beat in or just start a preset drum beat that I've created in the software editor on my laptop or a default beat (at whatever time signature) that comes with the device" | Drums: play a beat in, start a preset beat made in a laptop editor, or a default beat, in any time signature. |
| R-14 | 2026-12-16 | "Should be able to "DJ"/mix all the different parts of a session easily as well" | Mix all the parts of a session easily, like a DJ. |
| R-15 | 2026-12-16 | "I'm not against a "song mode" type thing but I just wanna make sure the idea of being able to actually perform and live flow-state creativity and performance and idea generation and songwriting and learning theory is the first-class design compass" | Live performance and flow state come first. A song mode is not ruled out. |
| R-16 | 2026-12-16 | "the aesthetic should be the best parts about the orchid and the best parts about the road the negative rotation station but all like made into a new thing be ambitious" | The look: the best of the Orchid and of Negative's Rotation Station, made into a new thing. |
| R-17 | 2026-12-16 | "so I guess keys double as input for drum kit as well?" | No separate drum pads: the keys double as the drum kit. |
| R-18 | 2026-12-17 | "Let's go as compact as possible while still balancing playability and good feel and durability and production cost." | As compact as possible while balancing playability, good feel, durability and production cost. |
| R-19 | 2026-12-17 | "cut manufacturing costs but keep this thing sleek and elegant and powerful and tuned into a flow state" | Cut manufacturing cost while staying sleek, elegant, powerful and tuned to flow state. |
| R-20 | 2026-12-17 | "I also brought up the idea of like showing notes on a staff at all times and like you know showing things that way and I've included some images of this app I have that is the circle of fence that also shows like you know the staff" | Show the notes on a staff at all times, the way the owner's circle-of-fifths app does. |
| R-21 | 2026-12-19 | "ridiculously reduce production cost while maintaining a product that feels and looks high-quality and classy" | Cut production cost as far as it will go, while the instrument still feels and looks high-quality and classy. |
| R-22 | 2026-12-19 | "a product that feels and looks high-quality and classy and a little groovy, a little rock-n-roll, and a little psychedelic" | Its character: high-quality and classy, and a little groovy, a little rock-n-roll and a little psychedelic. |
| R-23 | 2026-12-19 | "Round until it sits" | When looping a part, the owner plays it round until it sits, rather than keeping one pass. |
| R-24 | 2026-12-22 | "the 8 hood knobs should be 8 tracks that can be whatever the user wants them to be .. like idk maybe I decide that this session starts with a chord progression so I find a good sonido patch for the chord/harmony sound and then play 16 bars of that (or maybe just 4 bars that could then be easily copied/scaled out to 16 bars) into an arbitrary track slot like idk... Track/knob 3 and then BOOM I decide I want drums next so do the same thing and put that into track/knob 1 and so on and so forth, maybe record guitar over 8 bars into knob/track 4 and while that keeps looping at 8 bars in sync with 16 bars of chords/Harmony and 4 bars of drum track.. you feel me? I think Ableton session view does a good job at this with it's "pie timers" all staying synced up." | The eight hood knobs are eight tracks that can hold whatever the player wants, filled in any order, each loop its own length, all looping in sync, with timers like Ableton's pie timers. |
| R-25 | 2026-12-22 | "yeah I should be able to have a track either play from the sound engine or be a sampler... Maybe one day I wake up and want to have a session that's all just sampling/looping/creative effecting..." | Any track can play from the sound engine or be a sampler; a whole session can be sampling, looping and effects. |
| R-26 | 2026-12-22 | "I want the most comfortably compact and good-play-feel key design possible that maximizes our monetary and build efficiency (cheap for manufacturing and high quality for the user)" | The most comfortable compact key with a good feel that is cheap to make and high quality for the player. The owner half agrees with a view that familiar mini keys are the safe choice. |
| R-27 | 2026-12-22 | "Looking for a patch could be either/or. Should be able to create synth/sound/effect patches/rigs in the sonido web editor and load them up into the device." | A sound is found either way: known in advance, or flipped through. Synth, sound and effect patches and rigs are made in Sonido's web editor and loaded onto the instrument. |
| R-28 | 2026-12-22 | "Any software work should be considered not a problem, I can have Claude Code design/implement/update any functionality/engine that we need. And if Sonido design is warranted it should be aimed to target the best possible user flow state" | Software work is not counted as a problem. Any design work on Sonido aims at the best possible flow state for the player. |
| R-29 | 2026-12-22 | "Remember, this should be equally powerful as an production and songwriting tool as it is a performance tool." | As powerful for production and songwriting as for performance. |
| R-30 | 2026-12-22 | ""Fits beside key and voicing" everything about this instrument must be designed and considered holistically." | Everything about the instrument is designed and considered as a whole, never one control fitted beside another. |
| R-31 | 2026-12-22 | "When an idea's good, it's either or." | A good idea can be finished on the instrument or elsewhere, such as in Ableton. |
| R-32 | 2026-12-22 | "Notice how much free face real estate is wasted now with that control in the top-left of the bottom-right section... Did you forget to explore the possibility space of a shift button and also forget to holistically explore the overall experience-space of using this instrument with two human hands? Also consider the optimal shape and form of the rings around the knobs acting as pie timers..." | The face wastes no room. It is designed from the whole experience of using it with two hands, with the possibilities of a shift button explored, and the rings round the knobs take the best shape and form for pie timers. |
| R-33 | 2026-12-22 | "Sound, key, tempo, volume... Do those REALLY need to be dedicated buttons? A shift button taking up that much space is ..." | Sound, key, tempo and volume do not each earn a dedicated button, and a shift button does not get a large part of the face. The quote stops before its last word, a strong no, because this page is public. |
| R-34 | 2026-12-22 | "Use 3d Builds to create the 3d model and full product spec after determining the parts list and design and UI/UX that enables the ultimate flow state in a user and feels super high quality to a user and also minimizes manufacturing cost and empowers the engine underneath" | A 3D model and a full product spec, once the parts, the design and the way it is played are worked out: the deepest flow state, high quality in the hand, the lowest cost to make, and an engine given room to do its work. The model is in model/. |
| R-35 | 2026-12-16 | "I usually start from the roots and then when it comes to voice leading and melody / progression, that's when I start thinking about the top note and rearranging the voicing/shape of the chord to 1-make for great melody, 2-make for interesting Harmony, and 3-make things easy on my hands" | Writing starts from the roots; the top note comes next, chosen for the melody, the harmony and the ease of the hand. Said on 2026-12-16. |
| R-36 | 2026-12-24 | "Dude... I might put a root on the bass via pinky and then on the upper keyboard maybe play the 3rd and 5th of the chord and then maybe solo or melody with my right hand on the right side of the upper keyboard.. Like.. embrace the true possibility space of what this hardware could enable with all it's potential... Be ambitious." | With the root under the little finger on the front row, the owner may play the third and fifth on the back row, and a solo or melody with the right hand on the right of the back row. The design is to embrace everything this hardware could do. The owner calls the front row the bass and the back row the upper keyboard. |
| R-37 | 2026-12-24 | "Explain to me the possibility space of the UX between jamming with this thing alone or with others, it being the ultimate songwriter's tool, it being the ultimate music teacher, it being the ultimate standalone hardware production tool, it being the coolest and most fun little magical music organ synth / grooveboxv / sampler / writing / performance tool ever! Be ambitious." | The experience is to be explored across five roles: jamming alone or with others; the ultimate songwriter's tool; the ultimate music teacher; the ultimate standalone hardware production tool; and the coolest, most fun little magical organ synth, groovebox, sampler, writing and performance tool. |
| R-38 | 2026-12-24 | "No need for it's own mic. The whole "stop playing a part and it carries on" is bullshit. No surprises, no AI, look at how Ableton handles session view - remember how pie timers are built in to the knob rings? Remember the 64 beat light strip across the top? Is that all really the best way to manage this? B what if somebody wanted a different time signature then 4/4? Explore the possibility space and research other hardware in this realm and how it compares to our specs and let's truly ensure we are pioneering the playability and songwriting and music-theory teaching and production and performance of all hardware like this in the truly ultimate and fun design... And let's remain extremely profitable." | No microphone of its own. A part never carries on by itself when the hands stop. No surprises and no AI. Look at how Ableton's Session View does it, and ask whether the rings as pie timers and the 64-light strip are the best way, and what happens outside 4/4. Research other hardware against this spec, so the design leads in playing, songwriting, teaching theory, production and performance, is fun, and stays very profitable. The reading of other hardware is in research/2026-12-24-sessions-and-metres.md. |
| R-39 | 2026-12-25 | "Idk do a web search to see what artists say about that..." | How a loop grows into a song is to be taken from what artists say, not from the owner's own habit in Session View. The reading is research/2026-12-25-artists-from-loop-to-song.md. |
| R-40 | 2026-12-25 | "Yeah that sits right, go with it" | Sections are made by copying and muting, and a track plays on unless it is changed. |
| R-41 | 2026-12-25 | "Yeah go with both" | The session layout on the knobs and the eight, and the strip of 80 lights, are the owner's. |
| R-42 | 2026-12-25 | "Bro if I ever see this (wrong placement of controls) ever again I'm going to be so disappointed. Consolidate the source of truth for the design/s of this product throughout the repo and make sure this never happens again... Make sure that you've properly specced everything in a professional manner and that the parts and chips and processors are decided upon and that the whole thing is priced and all that. Let's ensure we've no contradictions or redundancies anywhere" | The refused face is never shown again. One source of truth for the design, with checks that keep it so. A professional spec in which every part, chip and processor is decided and the whole is priced, with no contradictions and no repeats. Claude reads it as a yes to the face (D-080), which the owner had just been asked about, and as an order to decide the parts and the engineering. Both readings are told to the owner, who can overturn them. |
| R-43 | 2026-12-25 | "I notice in the model (might just be me) The "black keys" (sharps/flats) seem like they're taller than the whole vertical travel of the "white keys"... How does the ratio compare to what's typically used in piano keys / mini keys and what players would prefer? Also the mechanism under the keys... Should we just stick with standard mini keys? Our own design? I'm looking for the simplicity that still feels great to play and is durable and cheap to manufacturer/assemble... Web search" | The sharps look too tall for their travel. What is under the keys is to be simple, feel great, last, and be cheap to make and to put together. The reading is research/2026-12-25-black-keys-and-mini-keys.md. The sharps are D-104. |
| R-44 | 2026-12-25 | "Yes and audit all the places we can save space/material without losing good-feeling and functional controls/display" | The sharps come down to 5 mm (D-104). Then an audit of every place that can lose size or material, with the feel, the controls and the screen kept: research/2026-12-26-space-and-material.md. What it changes is D-105. |
| R-45 | 2026-12-26 | "Yeah lower the whole hood 3.8 mm throughout the design and also audit the I/O design of the device and let's weigh whether or not we really even need a battery and built-in speakers and the pros and cons... Before actually drawing anything, let's settle the ideal.." | The whole hood comes down 3.8 mm (D-105). Then an audit of every socket, and the case for and against the battery and the speakers: research/2026-12-26-sockets-battery-speakers.md. Nothing is drawn until the ideal is settled. |
| R-46 | 2026-12-26 | "Hmm... What about shipping hassles with the battery? Should we make the debut product with no battery/speakers and then if it takes off so one with? How does Orchid work? Does that have battery/speakers?" | Whether shipping is a reason to leave the battery out, whether the debut should come without battery and speakers and a later one with them, and how the Orchid does it: research/2026-12-26-sockets-battery-speakers.md. The owner decided it with the next words (R-47). |
| R-47 | 2026-12-26 | "Yes that sounds like the move but before the new drawing - what are the hard problems you speak of and why are they hard? Have they secretly already been solved? Here? Elsewhere? Web search if necessary." | Yes to the debut, all five parts of it: the hood 3.8 mm lower (D-105), the battery in (D-089), the speakers out (D-090), six of the things on the back doing more and their names on top too (D-053), and the first run sold in the United States only (D-106). Before it is drawn: what the hard problems are, why, and who has already solved them (research/2026-12-26-hard-problems.md). |
| R-48 | 2026-12-26 | "I say do deep dive on written accounts on what musicians and key players actually say and tailor to the player! Settle the key design and man oh man it would be nice if the best-feeling design could also be cheap and easy to make and test.." | Before anything is drawn: read what musicians and key players write about keys, fit the key to the player, and settle it. The best-feeling key should also be cheap, and easy to make and to test. The reading is research/2026-12-26-what-players-say-about-keys.md. What came of it is D-109 and D-110. The owner said neither yes nor no to the line of light, so D-107 still waits. |

## Sources

|  | What | Where | Note |
|---|---|---|---|
| S-01 | Hammond, US patent 2,253,782 (filed 1940): organ keys on pairs of leaf springs, translating without a pivot | https://patents.google.com/patent/US2253782 |  |
| S-02 | Sound On Sound review of the Orchid: 305 × 190 × 50 mm, 1.8 kg | https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid |  |
| S-04 | MusicRadar review of the MC-707: 'Lots of menu-diving' | https://www.musicradar.com/reviews/roland-mc-707 |  |
| S-06 | Boss RC-505mkII owner's manual: the loop ring shows status, position and level, chosen in a setting | https://www.adorama.com/col/productManuals/BSRC505MK2.pdf |  |
| S-08 | Bourns PEC11R encoder datasheet: 30,000 rotation cycles minimum | https://www.bourns.com/docs/Product-Datasheets/PEC11R.pdf |  |
| S-13 | Hand morphometry of 51 young adults (Anatomy and Cell Biology, 2024): finger length differences, thumb tip about 56 mm behind the index tip | https://synapse.koreamed.org/articles/1516087497 |  |
| S-14 | Chopin's sketch for a piano method, as quoted: 'the long fingers will occupy the high keys, and the short fingers the low keys' | https://spot.colorado.edu/~korevaar/Chopin%20talk.htm |  |
| S-15 | Piano key dimensions: white key 23.5 mm, octave 164 to 165 mm (Wikipedia); black key widths of eight pianos (patent CA2921912, prior-art table); black keys about 12.5 mm high (piano technicians' list) | https://en.wikipedia.org/wiki/Musical_keyboard |  |
| S-20 | Screenshots of the owner's circle-of-fifths phone app (shared 2026-12-17): the wheel's key chords lit as a wedge; in the centre a staff with the chord chosen, under the signature of that chord's own key (in C: C with none, Em with one sharp, F with one flat); Roman numeral buttons below, the minor row in the natural minor (i, ii°, III, iv, v, VI, VII) | not a page | Screenshots, not a web page. |
| S-21 | 2.4-inch 320 × 240 TFT panels: 36.72 × 48.96 mm of picture; glass 42.72 × 58.50 (Orient AFY240320A1), 42.72 × 59.46 (Displaytech DT024DTFT) and 42.72 × 60.26 mm (4D Systems) | https://www.mouser.com/catalog/specsheets/Displaytech_08232016_DT024DTFT.pdf ; https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/AFY240320A1_2D00_2.4INTH_2D00_spec.pdf ; https://www.mouser.com/catalog/specsheets/4D_Systems_LCD-24-240-320-Series_Datasheet_1.pdf | Figures from a web search's summaries of these datasheets (2026-12-17); the datasheets were not read in full. |
| S-22 | The Orchid's operation manual (v4.0.1, November 2026) and reviews: a tap of the Key dial turns Key Mode on or off and a turn picks the key; in Key Mode one finger plays the key's chord on each note, and out-of-key notes snap to a nearby chord in the key; owners call the voicing dial 'a standout feature' and 'wonderful and wonderfully implemented', and MusicRadar praises cycling through inversions 'with a simple flick of the wrist'; it is played while chords are held | https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments ; https://www.musicradar.com/music-tech/digital-synths/telepathic-instruments-orchid-orc-1-review ; https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/ ; https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid ; https://www.elektronauts.com/t/telepathic-instruments-orchid/224087/296 ; https://www.elektronauts.com/t/telepathic-instruments-orchid/224087/364 ; https://www.elektronauts.com/t/telepathic-instruments-orchid/224087/366 | The maker's support site refuses automated reading, so the manual was read from a copy a third party uploaded. |
| S-25 | Reading distance and size: phones are read at about 33 to 37 cm (Boccardo 2021, 233 people, 37 cm; Boccardo 2023, 217 people, 33 cm before presbyopia and 40 after; Chen 2022, 600 people photographed in public, 34 cm); a glance-reading study found capitals of 15 minutes of arc much slower to read than 20 (Dobres 2016); printed staves average 6.9 mm across 63 scores, and keyboard players read at about 0.5 m (Essex, 2014); engravers' staff sizes, 6.3 mm for song books and 7.0 mm standard (LilyPond) | https://pmc.ncbi.nlm.nih.gov/articles/PMC8093538 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9030495 ; https://flore.unifi.it/retrieve/1ccf5197-8c5b-4392-aee1-4d4976eda58b/journal.pone.0282947%20%282%29.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5213401 ; https://repository.essex.ac.uk/12644/1/2014-221.pdf ; https://lilypond.org/doc/v2.24/Documentation/notation/setting-the-staff-size ; https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/App_B_Tech_Ops_Anthropometrics.pdf ; https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf | The 50 to 72 cm seated distance and the 40 to 60 degree view were worked out from surveyed eye heights (FAA) and seat and table heights (HFES 100 draft), not measured. |
| S-28 | Named holds on other instruments: Elektron's Digitakt II stages a tempo turned with FUNC held and applies it when FUNC is let go; Polyend Tracker's wheel sets the tempo while Song is held and the volume while Master is held; Ableton Move's wheel changes job under held keys; and an essay on the Synthstrom Deluge's unmarked combinations that can only be learnt from the manual | https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf ; https://cdn.shopify.com/s/files/1/0527/2557/9960/files/Polyend_Tracker_v.1.6-2.pdf ; https://www.ableton.com/en/move/manual/ ; https://people.cs.gmu.edu/~sean/projects/synth/deluge.html |  |
| S-29 | Motor-made feel: SmartKnob (32 mm motor, 15 mm tall with its magnet; strain gauges sense presses; a 1 kHz loop), its motor at US$45.95 (SparkFun ROB-20441), BMW's 2001 iDrive built on US$2.50 motors, Native Instruments' Traktor S4 MK3 jog wheels, Melbourne Instruments' Roto-Control, Logitech's switchable magnetic ratchet (patent US12032760B2), an electromagnetic-brake knob (DAFx 2021, under 10 euros at scale), and how small a torque ripple people feel (Tan 2008) | https://raw.githubusercontent.com/scottbez1/smartknob/master/README.md ; https://www.sparkfun.com/products/20441 ; https://www.just-auto.com/?p=4655 ; https://www.bonedo.de/artikel/native-instruments-traktor-kontrol-s4-mk3-test/ ; https://www.soundonsound.com/reviews/melbourne-instruments-roto-control ; https://patents.google.com/patent/US12032760B2/en ; https://dafx2020.mdw.ac.at/proceedings/papers/DAFx20in21_paper_6.pdf ; https://engineering.purdue.edu/~hongtan/pubs/PDFfiles/J38_Tan_etal_ToH2008.pdf | Power, heat and the 4.3 degree cogging period are the research's own calculations from datasheets. |
| S-30 | 2.4-inch IPS panels: 80 degrees each way; standard versions about 350 nits, up to 480 (Newhaven NHD-2.4-240320AF-CTXP), bright versions 850 to 1200 (Newhaven NHD-2.4-240320AF-CSXP, US$13.94; Crystalfontz CFAF240320A0-024SN, 850 nits, US$14.20 at 1000); sunlight needs about 800 nits and low reflection; TN panels of the same size reach only 50 to 55 degrees | https://newhavendisplay.com/content/specs/NHD-2.4-240320AF-CSXP.pdf ; https://crystalfontz.com/product/cfaf240320a0024sn ; https://www.crystalfontz.com/blog/sunlight-readable-tft-is-no-longer-a-specialty-spec/ ; https://riverdi.com/blog/sunlight-readable-displays-the-most-important-parameters-of-outdoor-lcd-displays-you-need-to-know ; https://wordpress-courses2527.wolfware.ncsu.edu/ece-460560-fall-2025-emb-sys-arch/wp-content/uploads/sites/27/2020/01/NHD-2.4-240320CF-CTXI-FT.pdf |  |
| S-32 | DS Standard Foundation: DS6.0 (152.4 mm octave) and DS5.5, the 7/8 keyboard (140.7 mm), keeping close to a conventional keyboard's natural-to-sharp ratio | https://dsstandardfoundation.org/the-standards/ |  |
| S-33 | PASK, players' feedback on smaller keyboards: they adapt 'generally within a few hours' and swap back and forth between sizes | https://paskpiano.org/summary-of-feedback/ |  |
| S-34 | AIST Japanese hand dimensions (327 men, 203 women; ISO 7250-1 items): finger breadths at the last joint, 5th, 50th and 95th percentiles | https://www.airc.aist.go.jp/dhrt/hand/data/all.pdf |  |
| S-40 | Telepathic Instruments' Orchid page: chord type buttons over chord modifier buttons; 'Combine chord type buttons to discover them all' | https://telepathicinstruments.com/products/orchid-orc-1 |  |
| S-42 | Keys read by magnets, as gaming keyboards build them: NuPhy's Air75 HE (12.8 mm tall at the front, 18.4 at the back, read 8,000 times a second, plate-mounted stabilisers, US$129.95); Gateron's low-profile Magnetic Jade switch (3.5 mm of travel, 30 g, a firing point anywhere from 0.1 to 3.3 mm, 100 million presses); Keychron on how such keyboards work | https://nuphy.com/collections/vendors/products/nuphy-air75-he-magnetic-switch-gaming-keyboard ; https://www.thockking.com/products/gateron-magnetic-jade-he-low-profile-lp-switches ; https://keychron.com/blogs/news/hall-effect-keyboard | Read for the 2026-12-19 audit; research/2026-12-19-electronics-and-making/keybed-and-making.md and key-feasibility.md. |
| S-43 | Light drivers: Lumissil's IS31FL3741A and IS31FL3743B dim at 29 kHz and draw about 1 to 2 millionths of an amp shut down; lights with a chip in each (SK6805) dim at 1 kHz, or 4 kHz in the smallest, and draw 0.3 to 0.5 mA each while dark | https://www.mouser.com/datasheet/2/198/IS31FL3743B_DS-1949553.pdf ; https://static6.arrow.com/aropdfconversion/e21cec1178a749ffdf4a660493770bb9c510cceb/is31fl3741.pdf ; https://www.lcsc.com/product-detail/C2890035.html ; https://www.mikrocontroller.net/attachment/676735/SK6805-EC10-000_REV.01_EN.pdf | research/2026-12-19-electronics-and-making/ui-parts.md. |
| S-44 | Processors: Raspberry Pi's Compute Module 5 from US$67.50 and its price rises of February 2026; Rockchip's RK817-5 power chip at US$1.54; the RP2350A at US$0.80 on a reel; the RK3326 out of stock | https://raspberrypi.com/products/compute-module-5 ; https://raspberrypi.com/news/more-memory-driven-price-rises ; https://www.lcsc.com/product-detail/C5179490.html ; https://www.raspberrypi.com/news/rp2350-now-available-to-buy/ ; https://www.lcsc.com/product-detail/C5182195.html | research/2026-12-19-electronics-and-making/electronics-core.md. That Raspberry Pi's modules cannot sleep with their memory alive is recalled there, not read. |
| S-46 | Hewlett-Packard Application Note 1015: what makes a lit display readable in sunlight (contrast against the lit background, and dark filters over the light) | https://www.hpmemoryproject.org/an/pdf/an_1015.pdf | The sums for a 1 mm line under smoked plastic are the research's own; research/2026-12-19-electronics-and-making/key-feasibility.md. |
| S-48 | Bodies and finishes: what an aluminium extrusion costs (Gabrian); JLCPCB's price for gold over more than 30 percent of a board; Sound On Sound on Teenage Engineering's Pocket Operators, 'a bare skeleton circuit board' of 'toy-like construction'; Reverb's history of the Vox Continental (reversed keys, orange lid, chrome legs) | https://www.gabrian.com/cost-of-custom-aluminum-extrusions/ ; https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra ; https://www.soundonsound.com/reviews/teenage-engineering-pocket-operators ; https://reverb.com/news/a-history-of-the-vox-continental-combo-organ | research/2026-12-19-electronics-and-making/body-and-finish.md. No page on Negative's Rotation Station was found. |
| S-49 | Loopers and band boxes on sale in December 2026: Boss RC-505mkII (48 volts, 1 megohm instrument inputs, five faders); DigiTech Trio+ manual (worked by foot; bass and drums made from a guitar's chords, one chord a beat); Ableton Move manual and shop page (Capture catches notes, not sound; a microphone or guitar needs an outside preamp; 4 hours); Sound On Sound's review of the Akai MPC Live III; Synthstrom's Deluge (6 hours); Loopy Pro's App Store page (sound captured after the fact) | https://www.boss.info/US/products/rc-505mk2/ ; https://www.juno.co.uk/downloads/manual/599334-01U.pdf/ ; https://www.ableton.com/en/move/manual/ ; https://ableton.com/shop/move/ ; https://www.soundonsound.com/reviews/akai-mpc-live-iii ; https://synthstrom.com/product/deluge/ ; https://apps.apple.com/app/id1492670451 | research/2026-12-19-electronics-and-making/market-loop-bands.md, which says what was read of each. |
| S-50 | Chord instruments on sale in December 2026: Future Music's review of the Orchid (chords kept inside one octave, a bass that follows the chord's root, 20 fixed beats, no clock in, a small output socket); Roland's GO:KEYS 5 (a microphone input with harmony voices, parts that mute); Sound On Sound's review of the OP-XY (16 hours, a built-in microphone, US$2,299) | https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/ ; https://www.roland.com/us/products/gokeys_5/ ; https://www.soundonsound.com/reviews/teenage-engineering-op-xy?amp | research/2026-12-19-electronics-and-making/market-chords.md, which says what was read of each. |
| S-51 | A tapper under a dial: iFixit's teardown of Microsoft's Surface Dial; the DRV2605L tapper driver | https://www.ifixit.com/Teardown/Microsoft+Surface+Dial+Teardown/74808 ; https://www.lcsc.com/product-detail/C425927.html | research/2026-12-19-electronics-and-making/key-feasibility.md and ui-parts.md. |
| S-52 | 301 stainless steel, half hard, for the key plates: McMaster-Carr lists 110,000 psi (758 MPa) at which it starts to bend for good; Online Metals lists 120,000 psi and its stiffness | https://www.mcmaster.com/products/stainless-steel/specifications-met~sae-ams5518 ; https://www.onlinemetals.com/en/product-guide/alloy/301 | Seen in search results on 2026-12-22, not opened. |
| S-53 | A 28 mm speaker, 5.2 mm thick, 2 W, 8 ohm (Same Sky CMS-28528N-L152): about US$2.41 each at 1,000 from TME | https://www.tme.com/ca/en/details/cms-28528n-l152/speakers/same-sky-r/ | Seen in search results on 2026-12-22, not opened. |
| S-54 | The European Union's battery regulation, 2023/1542: from 18 February 2027 (Article 11) a portable battery must be one the user can take out and replace; and the Commission's guidance of 2026 on it | https://eur-lex.europa.eu/eli/reg/2023/1542/2025-07-31/ ; https://eur-lex.europa.eu/eli/C/2026/5531/oj/eng | Seen in search results on 2026-12-22, not opened. Which tools and fasteners pass is in the guidance and was not read. |
| S-55 | Fluorescent acrylic sheet: Perspex recommends it for indoor use only and lists its orange in 3 mm as standard; 3A Composites lists fluorescent sheet from 3 to 15 mm; Simply Plastics sells 3, 5 and 10 mm, within 10% and 0.4 mm of its thickness | https://www.perspex.co.uk/materials/perspex-cast-acrylic/fluorescent/ ; https://www.simplyplastics.com/catalog/sheet/cast-acrylic-sheet/fluorescent-cast-acrylic-sheet/c-24/c-83/p-239 ; https://www.display.3acomposites.com/en/products/details/perspex-registered-brand-fluorescent-1011/ | The first two pages were read on 2026-12-22; the third was seen in search results. No fluorescent polycarbonate sheet, which would not shatter, was found in stock. |
| S-56 | Smoked acrylic sheet: extruded sheet keeps within 5% of its thickness (Perspex, Simply Plastics); listed dark and light smoke pass about 41% and 61% of the light, and some greys 3 to 15% | https://www.perspex.co.uk/products/extruded-acrylic ; https://www.simplyplastics.com/guides/extruded-acrylic-sheet ; https://cutmy.co.uk/plastic/acrylic-perspex-sheets/tinted/dark-tint/3mm ; https://interstateam.com/acrylic_film_mask_sheet_transparent_2074_gray_50535.php ; https://www.usplastic.com/catalog/item.aspx?itemid=36386 | The thickness was read on 2026-12-22; how much light passes was seen in search results. |
| S-57 | Lead-free brass C69300 (Concast: 0.02 to 0.09% lead, 8.3 grams a cubic centimetre, machinability 85); and the end of the European Union's allowance for lead in brass, 30 June 2027 (Directive 2025/2364, as LEMO tells its customers) | https://www.concast.com/c69300.php ; https://eur-lex.europa.eu/eli/dir_del/2025/2364/oj/eng ; https://www.lemo.com/en/lead-free-deadline-under-rohs-2-pushed-june-2027 | Concast's page was read on 2026-12-22; the other two were seen in search results. |
| S-58 | Flat lithium cells: they swell with age, one patent saying 8 to 10% of their thickness over 500 cycles may be typical; one cell's sheet allows charging from 0 to 45 degrees and use from -20 to 60 | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11158897 ; https://frontiersin.org/journals/chemical-engineering/articles/10.3389/fceng.2022.828375/full ; https://datasheetspdf.com/datasheet/LIPO605080.html | Seen in search results on 2026-12-22, not opened. The cells in the model are not a maker's: get the maker's own sheet. |
| S-59 | How acrylic burns: UL 94 HB, the class that burns slowly and does not put itself out (Acrylite, Plaskolite) | https://www.acrylite.co/resources/knowledge-base/article/what-are-the-flammability-ratings-and-test-results-of-acrylite-r ; https://plaskolite.com/docs/default-source/tec/tec103_tuf_ul94_flame_ratings.pdf | Seen in search results on 2026-12-22, not opened. |
| S-61 | Ableton Live 12 manual: a pie chart for each track with the loop's length in beats; clips that start on a global quantisation; Session Record; Capture MIDI, which finds the phrase and the tempo itself; Capture and Insert Scene; a tempo and a time signature for each scene | https://www.ableton.com/en/live-manual/12/session-view/ ; https://www.ableton.com/en/live-manual/12/launching-clips/ ; https://www.ableton.com/en/live-manual/12/recording-new-clips/ | Read on 2026-12-24. |
| S-62 | Ableton Push 3 manual: Scene and Clip Workflow (New, Duplicate); Fixed Length with Phrase Sync, which also loops the last bars of a recording; Double Loop; Capture; the time signature under the held Metronome button; a waiting clip pulses | https://www.ableton.com/en/push/manual/ ; https://www.ableton.com/push/tech-specs | The manual was read on 2026-12-24, the size, weight, battery and price on 2026-12-19. |
| S-63 | Ableton Move manual and release notes: a loop of up to 16 bars shown a line a bar; Double Loop; Capture assumes the first note starts the clip and offers three tempo guesses; a time signature for the whole Set, in a menu, since version 2.1, with clips keeping their length in beats | https://www.ableton.com/en/move/manual/ ; https://www.ableton.com/en/release-notes/move-1/ ; https://www.ableton.com/en/move/all-new-features/ | The manual was read on 2026-12-24; the release notes were seen in search results. |
| S-64 | Loop stations: the Singular Sound Aeros manual (tracks drawn as clocks and waveforms with a line for each beat and bar; six song parts; locked tracks; a tempo and a time signature needed for its quantised mode); Roland's support article on the Boss RC-505mkII (the beat is set for each memory before recording and cannot be changed afterward) | https://singularsound.com/wp-content/uploads/2021/04/Aeros-Loop-Studio-Manual-Firmware-3.4.2-Printer-Friendly.pdf ; https://support.roland.com/hc/en-us/articles/4410018953755-RC-505mkII-How-do-I-set-the-time-signature-for-recording | The Aeros manual was read on 2026-12-24. Roland's article was seen in search results; the page itself gave nothing to a plain reader. |
| S-65 | Time signatures on grooveboxes: Akai MPC 3.9 release notes (for each sequence and each clip); the Deluge (none of its own, by clip length); Novation Circuit Tracks (by pattern length); Elektron (by a track's length and scale); Teenage Engineering EP-133 (a section in its guide) | https://cdn.inmusicbrands.com/Software/15JM26PSBC/MPC%203.9%20Release%20Notes.pdf ; https://forums.synthstrom.com/discussion/comment/22850 ; https://userguides.novationmusic.com/hc/en-gb/articles/25494476280850-Circuit-Tracks-hardware-overview ; https://manualshive.com/en/manual/elektron/syntakt/2386793?page=40 ; https://teenage.engineering/guides/ep-133 | The MPC notes were read on 2026-12-24. The rest were seen in search results; the EP-133 guide gave only its headings. |
| S-66 | Prices on 2026-12-24: the Orchid 649 dollars, sold out (its maker's page); Ableton Move 549, marked down from 648; Novation Circuit Tracks 399.99; Elektron Digitakt II 1,099; PopuPiano 279.99 on offer | https://us.telepathicinstruments.com/products/orchid-orc-1 ; https://www.ableton.com/en/shop/move ; https://musiciansfriend.com/production-groove?N=25101 ; https://www.musiciansfriend.com/elektron/new ; https://www.macworld.com/article/3283163/learning-piano-try-this-smart-midi-keyboard-that-shows-you-exactly-where-you-put-your-fingers-on-sale-for-280.html | The Orchid's page was read. The others were seen in search results, with no date on them. |
| S-67 | What music shops keep: about 30 to 40% of the price, by a shop-software maker and an old trade answer | https://musicshop360.com/blog/gross-margin-by-product ; https://jt30.com/usenet-articles/qanda/what-dealers-pay.html | Seen in search results on 2026-12-24, not opened. Anecdotal: no maker's accounts were found. |
| S-68 | Ableton's book Making Music, by Dennis DeSantis, "Arranging as a Subtractive Process": fill the whole arrangement at once, then take away; and Ableton's note on Danny J Lewis, who turns every clip off and brings them back one by one | https://makingmusic.ableton.com/arranging-as-a-subtractive-process ; https://www.ableton.com/en/blog/subtractive-arranging-novel-production-method-danny-j-lewis/ | Read on 2026-12-25. Lewis's own account is a video, and was not watched. |
| S-69 | MusicRadar: eight producers on breaking out of the loop (Danny Byrd, Eats Everything, Lawrence Hart: copy the loop out into a block, then bring parts in and out); and thirteen artists on Ableton Live (Kayla Painter on blank scenes with the stop buttons taken out and a locked tempo; Blond:ish on scenes) | https://www.musicradar.com/music-tech/8-pro-producers-show-how-to-break-out-of-the-loop-and-turn-basic-ideas-into-finished-tracks ; https://www.musicradar.com/news/13-artists-on-how-they-use-ableton-live | Read on 2026-12-25. |
| S-70 | Boss's interviews with loop-station performers: ARIatHOME (the whole song made on the looper, 32-bar loops built by adding for an hour, hands not a screen in the sun) and Martin Benati (the first loop is already the music; transitions sung between recordings) | https://articles.boss.info/over-and-over-ariathome-and-the-rc-505mkii-loop-station/ ; https://articles.boss.info/over-and-over-beatbox-champion-martin-benati/ | Read on 2026-12-25. Published by the maker of their loop station. |
| S-71 | Loopers who play songs: Johnny A in Guitar Player (a loop for the theme and a loop for the verse, switched between); Premier Guitar's three ways to loop a verse and a chorus; accounts of Ed Sheeran's rig and how he mutes for a verse | https://guitarplayer.com/guitarists/johnny-a-demonstrates-his-live-looping-rig ; https://www.premierguitar.com/state-of-the-stomp-looping-tips-and-techniques ; https://www.musicianwave.com/ed-sheeran-looper-pedals/ | The first two were read on 2026-12-25. The accounts of Ed Sheeran were seen in search results, and disagree about his rig. |
| S-72 | Improvisers on stage: Rachel K Collier in Melodics (eight empty channels, a whole track from scratch, big breakdowns); Beardyman in DJ TechTools (Ableton is built for build-ups and drops, but not from nothing; loops of several lengths that stay in time); Marc Rebillet in Revue; Caribou in Tape Op (what happens if we mute this) | https://melodics.com/blog/rachel-k-colliers-secret-sauce-to-her-live-performances ; https://djtechtools.com/2012/12/12/the-beardytron-5000-mkii-building-beardymans-ultimate-live-production-system ; https://revuewm.com/music/accidental-genius-marc-rebillet-on-life-loops-improv ; https://tapeop.com/interviews/105/caribou ; https://shure.com/en-us/insights/signal-path-podcast-rachel-k-collier | The first three were read on 2026-12-25. Caribou's line and Rachel K Collier's on scenes (Shure) were seen in search results. |
| S-73 | Gateron's own drawing of the low-profile magnetic switch KS-33CF10B030NW-D272: 30 gf rising to 50 gf, 3.5 mm of travel, its foot, its holes and where the sensor goes | https://www.gateron.com/u_file/2603/10/file/GATERONLowProfileMagneticJadeSwitch-KS-33CF10B030NW-D272.pdf | Read on 2026-12-25. |
| S-74 | Memory prices: TrendForce's table for 2 December 2026 has an 8-gigabit DDR4 chip at 27.50 dollars on average; its outlook, as reported, is that working memory stays tight all through 2027 and flash falls 20 to 25% by the end of it | https://www.trendforce.com/price/dram/dram_spot ; https://iconnect007.com/article/152454/nand-flash-prices-to-fall-in-2027-on-chinese-csp-order-cuts/152451/smt | Seen in search results on 2026-12-25. |
| S-75 | LCSC's public product pages: the price at each quantity and the stock of every part whose price is marked "read" under Parts | https://www.lcsc.com | Read on 2026-12-25. Each part's page is the shop number at https://www.lcsc.com/product-detail/ with .html after it. |
| S-76 | Rockchip's datasheets: the RK3566 (four cores, a 32-bit memory bus) and the RK817 (charger to 3.5 A, 3 A from USB, battery gauge, a heat-sensor input, a headphone converter, a boost that stops while it charges) | https://www.armdesigner.com/download/Rockchip_RK817_Datasheet_V2.1-20230320.pdf ; https://datasheet.lcsc.com/datasheet/pdf/63eae3a7d119f0bbfac1102cbba7d07d.pdf?productCode=C2943786 | Read on 2026-12-25. |
| S-77 | Makers' datasheets behind the sensing, the lights and the sound: MT9102 magnetic sensor (6 mA, 1.6 mV a gauss at 3.3 V), RP2354B (48 pins, 8 analogue inputs, 500,000 readings a second), AW20216S light driver (216 lights, 62.5 kHz), TLV320AIC3204 converter | https://datasheet.lcsc.com/datasheet/pdf/3a897f9f66d876d56c2ebb9a52ad15b9.pdf?productCode=C5447698 ; https://datasheet.lcsc.com/datasheet/pdf/c13e6657e7f2e877b2e431a557e4b6e4.pdf?productCode=C39843328 ; https://datasheet.lcsc.com/datasheet/pdf/11f84be1637b505b32bfbf6bd1059627.pdf?productCode=C7385556 ; https://datasheet.lcsc.com/datasheet/pdf/18ad87cb85754408a8db8ef0b15e6a42.pdf?productCode=C24109 | Read on 2026-12-25. |
| S-78 | Small MIDI sockets: type A, with the tip on pin 5 and the ring on pin 4, has been the MIDI standard since 2018 | https://minimidi.world/ ; https://midi.org/updated-how-to-make-your-own-3-5mm-mini-stereo-trs-to-midi-5-pin-din-cables | Read on 2026-12-25. |
| S-79 | Mini keys: a Yamaha Reface's white keys are 88 mm long and Korg's Natural Touch 80; a patent on such keyboards says few parts make them cheap and that their thin hinge may break | http://sandsoftwaresound.net/category/reface/ ; https://patents.google.com/patent/US6156963 | Read on 2026-12-25; research/2026-12-25-black-keys-and-mini-keys.md. |
| S-80 | Kawai's manual for regulating a grand: black keys 12.5 mm above the white, 10.1 mm of travel, and about 2 mm of a black key left above the white when it is pressed down | https://ericjohnsonpianos.com/wp-content/uploads/2016/08/kawaigrandregulation.pdf | Read on 2026-12-25; research/2026-12-25-black-keys-and-mini-keys.md. |
| S-81 | How thin an extrusion can be: the Australian Aluminium Council's manual draws, for a circle of 160 mm, about 2.4 mm for flat shapes and 3 for hollow ones; Machine Design says a wall of 0.062 inch is possible in a shape 3 inches wide and not in one 10 inches wide | https://aluminium.org.au/wp-content/uploads/2024/01/Aluminium-Extrusion-Manual-Dec23.pdf ; https://www.machinedesign.com/archive/article/21833488/smart-ways-to-design-with-aluminum-extrusions | Read on 2026-12-25; research/2026-12-26-space-and-material.md. |
| S-82 | Shipping a lithium battery inside the machine it runs, by the 2026 guides of IATA, the FAA, FedEx, DHL Express and the United States post, and by the US rule: up to 100 Wh, and 20 a cell, one or two boxes need no battery mark and no dangerous-goods papers; more boxes need the mark; a damaged battery may not fly; one by itself flies on cargo planes only | https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf ; https://www.faa.gov/sites/faa.gov/files/Lithium-Battery-Shipping-Guide_508_2026.pdf ; https://www.fedex.com/content/dam/fedex/us-united-states/services/Battery_Overview_2026.pdf ; https://www.dhl.com/discover/content/dam/taiwan/shipping-with-dhl/start-shipping-with-dhl/general/2026_DHL_Express_Lithium_Sodium_Battery_Guidance_v2.1_2026.pdf ; https://pe.usps.com/text/pub52/pub52c3_028.htm ; https://www.law.cornell.edu/cfr/text/49/173.185 | Read on 2026-12-26; research/2026-12-26-sockets-battery-speakers.md. |
| S-83 | How others began. The Orchid was announced with a battery and speakers, and sold 1,000 in December 2024 to buyers in the United States only, then 3,000 more in May 2025, to the rest of the world as well. Polyend's Tracker and 1010music's blackbox had no battery at first, and their second versions have one. Novation's second Circuit has a lithium battery built in, and no speaker | https://musicradar.com/music-tech/synths/we-anticipate-that-the-first-1000-will-sell-out-very-quickly-heres-how-to-get-your-hands-on-orchid-tame-impalas-ultra-hyped-chord-generating-synthesizer ; https://www.jambase.com/article/tame-impala-kevin-parker-orchid-synth ; https://www.musicradar.com/music-tech/the-first-1000-units-sold-out-in-mere-seconds-tame-impalas-ultra-hyped-chord-generating-synth-is-back-for-a-second-drop-and-this-time-its-international ; https://www.soundonsound.com/reviews/polyend-tracker-mini ; https://www.musicradar.com/music-tech/1010music-updates-its-blackbox-sampling-workstation-with-a-better-screen-onboard-battery-and-usb-audio-streaming ; https://www.musictech.com/reviews/hardware-instruments/novation-circuit-tracks-review/ | Read on 2026-12-26; research/2026-12-26-sockets-battery-speakers.md. |
| S-84 | A stronger colour light, XINGLIGHT XL-3528RGBW-HM: red 150 to 200, green 400 to 600, blue 120 to 180 mcd at 20 mA, two to three times today's; 3.5 × 2.8 × 1.9 mm; 0.0207 dollars at 10,000 and more, 314,400 in stock | https://www.lcsc.com/product-detail/C2843813.html | Read on 2026-12-26; research/2026-12-26-hard-problems.md. |
| S-85 | Lit buttons for aircraft: they must be read at 10,000 footcandles, about 107,600 lux, and must not show when dark. A thesis of 2004 measured four makers' LED buttons, and one maker's passed everything | https://digital.library.unt.edu/ark:/67531/metadc4520/m2/1/high_res_d/thesis.pdf | Read on 2026-12-26; research/2026-12-26-hard-problems.md. |
| S-86 | A Pioneer DDJ-400, whose lights were barely visible in strong daylight, given stronger lights in the same places: they stay very well visible in sunlight | https://hackaday.io/project/183348-ddj-400-high-brightness-mod ; https://hackaday.io/project/183348/log/202095-right-deck-mixer | Read on 2026-12-26; research/2026-12-26-hard-problems.md. |
| S-87 | A test of Blackstar's folding piano, December 2025: plastic meets plastic when a key is pressed, with nothing soft between, and it rattles worse than an office keyboard | https://www.galaxus.ch/en/page/works-well-rattles-horribly-folding-piano-disappoints-in-the-test-40969 | Read on 2026-12-26; research/2026-12-26-hard-problems.md. |
| S-88 | The wire under a computer keyboard's long keys: it keeps them level wherever they are pressed, and can make them stiffer and mushier; and a low keyboard with greased ones that keep every rattle away | https://deskthority.net/wiki/Stabiliser ; https://www.tomshardware.com/reviews/nuphy-air75-v2 ; https://www.pcgamer.com/uk/hardware/gaming-keyboards/nuphy-air60-he-review/ | Read on 2026-12-26; research/2026-12-26-hard-problems.md. |
| S-89 | Mechanical keys that read pressure, played as drums: Teenage Engineering's EP-133, clicky and fairly robust; and its OP-XY, whose keys feel like a computer keyboard's and read how fast they are pressed | https://www.musicradar.com/reviews/teenage-engineering-ep-133-ko-ii-review ; https://www.soundonsound.com/reviews/teenage-engineering-op-xy?amp | Read on 2026-12-26; research/2026-12-26-hard-problems.md. |
| S-90 | Gateron's KS-33 Silent 3.0: a low switch with a soft ring on its stem for each end of the travel, sold at 35, 45 and 50 gf; 3.2 mm; 60 million presses; the hole, the foot and the light window of its magnetic one; 14.00 dollars for 35, where the magnetic one is 56.00 for 70. And its sample board of 35 low switches, 16.99 dollars | https://www.gateron.com/products/gateron-ks-33-low-profile-silent-30-mechanical-switch-set ; https://www.gateron.com/u_file/2610/12/file/GATERONKS-33LowProfileSilent30MechanicalRedSwitchKS-33GJH10B045NW-X5B.pdf ; https://www.gateron.com/products/gateron-low-profile-magnetic-jade-switch ; https://www.gateron.com/products/gateron-low-profile-switches-series-tester-with-sample-set | Read on 2026-12-26; research/2026-12-26-what-players-say-about-keys.md. |
| S-91 | What key players write about keys: a sprung keyboard read by magnets that owners love, though its keys travel three times as far as ours; accordions with short travel; one maker's keys, delightful in one case and thunky in another; hard landings that hurt; noise on the way back up; spongy mini keys; and a session player who kept a keyboard once its response was changed | https://forum.pianoworld.com/ubbthreads.php/topics/1441617/re-anyone-take-the-plunge-on-a-vax77-yet.html ; https://www.accordionists.info/threads/piano-accordion-key-travel.10295/ ; https://forum.vintagesynth.com/viewtopic.php?t=78857&start=15 ; https://forum.pianoworld.com/ubbthreads.php/topics/2409406/1.html ; https://forum.pianoworld.com/ubbthreads.php/topics/2621117/re-digital-piano-key-noise-issues.html ; https://forum.vintagesynth.com/viewtopic.php?f=1&t=18372&start=15 ; https://www.synthtopia.com/content/2015/01/15/cme-xkey-intros-37-key-usb-keyboard-with-enhanced-midi-features/ | Read on 2026-12-26; research/2026-12-26-what-players-say-about-keys.md, with the rest of the pages. |
| S-92 | Silent switches in use: a key coming back up is nearly as loud as one landing, and a ring under the cap does nothing for it; Gateron's low silent one is easy to press, with a bit of bounce, and its taps are muted; on the same keyboard the space bar, a long key on a wire, still slaps until something soft lies under it | https://keyboardsimulators.com/learn/silent-switches-explained ; https://www.applevis.com/reviews/nuphy-air75-v3-keyboard-review ; https://semiprotechgear.com/nuphy-air75-v3-review-closer-to-perfection/ ; https://keebpedia.com/articles/nuphy-air75-v3-review | Read on 2026-12-26; research/2026-12-26-what-players-say-about-keys.md. |
