# The instrument: specification

Revision 34, 2026-12-26. It has no name yet (Q-13). Made from `spec/instrument.toml`, so change that file and never this page.

A two-row keyboard instrument, smaller than Telepathic Instruments' Orchid, on which one person builds a looping band live, plays over it, and can walk away to play guitar while it runs. It runs Sonido, the owner's own audio engine in Rust, and shows the harmony as it is played.

![The instrument, from the 3D model](../model/outside.png)

**Where the production power is.** Arrangement, sampling and sound: eight tracks that hold anything, 64 clips in eight sections built and launched live, any track the sound engine or a sampler, and loops that move with new chords.

Who decided each thing, why, what else was weighed, the owner's own words and the sources are in [`RECORD.md`](RECORD.md). A number like D-107, R-38 or S-90 points there. T, Q and HP numbers are on this page.

| Mark | What it means | How many |
|---|---|---|
| The owner's | Decided by the owner, in their own words | 32 |
| Decided | Decided by Claude on the owner's order (R-42), and the owner can overturn it | 15 |
| Proposed | Claude's proposal for how it plays or looks, waiting for the owner's yes | 23 |

"(Claude's sums)" marks arithmetic, and "(Claude's estimate)" a guess with no price or measurement behind it. Sizes in millimetres, weights in grams, money in US dollars.

## At a glance

|  |  |
|---|---|
| Size | 262 × 156.5 × 44 mm, 71% of the Orchid's footprint |
| Weight | 1,232 g, where the Orchid is 1,800 g |
| Keys | 32 full-travel keys in two rows, C3 to B3 and C4 to G5, 50 mm long, with speed, release and pressure |
| Controls | 8 knobs, one wheel, 8 chord keys. No other button, fader or touch |
| Tracks | 8, each holding anything, with 8 clips. 8 sections, and any metre |
| Sound | Sonido, on every track: synth engine or sampler |
| Screen | 2.4 inches, 320 × 240 pixels, seen from every side, 1,000 nits |
| In and out | MIC, GUITAR / LINE, PEDAL, OUT L / MONO, OUT R, PHONES, MIDI IN, MIDI OUT, USB-C |
| Processors | Rockchip RK3566 with 1 GB LPDDR4 and 8 GB eMMC, and Raspberry Pi RP2354B |
| Key to sound | 3.4 ms (Claude's sums) |
| Battery | 25 Wh, about 5.6 hours of playing, 2.6 flat out (Claude's sums) |
| Cost, landed in the United States | $268 each from a run of 1,000, and $214 from 10,000 (Claude's sums) |
| Price | $799, sold direct, on its own page, in the United States first. The owner's: D-106. Proposed: D-101 |

![The face from above, to scale](../drawings/face.png)

## Waiting for the owner's yes

How it plays and looks, where the owner has not decided yet. The drawings and the 3D model show these as proposed.

|  | What | Why | What it costs to make | Also weighed |
|---|---|---|---|---|
| D-033 | The screen's picture: two equal rings round the border, and the rest for the chord's name and the staff | The middle is as large as the two rings allow, and the names can be read from 40 cm. Every chord turns the cell of its root white, including suspended and diminished ones. | Nothing: it is software |  |
| D-036 | Each note stands on the staff of its own pitch | A low note played by the right hand is still a low note. Middle C is on the top staff. | Nothing: it is software | Each hand on its own staff: the instrument cannot see hands, and one hand holds both rows (R-36). |
| D-039 | Each of the eight does one thing on every note, and keys pressed together stack | Each one does the same thing on every note, in the key or out of it, so there is only one thing to learn. | Nothing: it is software | A label for every chord: that is a menu. |
| D-041 | One colour for each kind of sound, white for now, and red for what a click will keep | Each colour means the same thing everywhere on the face. Bass's yellow is close to the screen's yellow for the fifth chord (2.6 in CIEDE2000, and under 5 looks the same at a glance). T-4 tries aqua for bass beside it. | Nothing: the lights are already there |  |
| D-047 | A click on an empty knob, with nothing played, starts the sound's own part | A singer or a guitarist who wants to start right away gets a beat with one click. They asked for it, so it is no surprise. | Nothing in parts, but beats and bass lines have to be made for the sounds | A row of drum buttons: it wastes the face. A list of patterns: that is a menu. |
| D-048 | The pedal: its first switch keeps, its second goes to the next section | These are the two things you need while both hands are on a guitar. | Nothing: the socket is there, and any two-switch pedal works |  |
| D-059 | It wakes as it slept, but stopped. The first time, it gives you a chord sound in C | You can play at once, and nothing starts by itself. | Nothing: it is software |  |
| D-062 | Loops move with new chords | Build 16 bars once, and new chords turn them into a verse and a chorus. The owner agreed to the direction ("I totally agree with you"), and has not heard it. | Nothing: it is software |  |
| D-063 | The room: an effect that rings in the chord being played | It makes drums, voice and guitar sound as if they belong to the song. A knob holds it like any other sound. | Nothing: it is software |  |
| D-066 | A recorded sound can be cut up across the keys | A voice or a guitar becomes something you can play. | Nothing: it is software |  |
| D-067 | A muted loop goes on in silence, so it comes back where it would have been | It always comes back in step with the rest. | Nothing: it is software |  |
| D-070 | One patch holds the whole sound | You choose a sound once, and everything that belongs to it comes along. | Nothing in parts, but patches have to be made |  |
| D-074 | Finish a song on it, or open the session in Ableton | A song can be finished without a computer, or carried on with one (R-31). | Nothing in parts, but the export is work on the editor |  |
| D-079 | You play the outside of the chord, and it fills in the inside | The owner starts from the root and then looks for the top note (R-35). If you play an inside note yourself, it gives way to you (R-36). | Nothing: the back row is already there | A roller for voicings: one more control, and it chooses the top note for you. |
| D-081 | A knob turns for level and clicks for mute, and its ring is the whole loop | Level and mute are what you reach for most, and both take one hand without looking. | Nothing: the rings are already there |  |
| D-082 | An empty knob finds the next sound: turn to try, click to keep | The empty knob is already where the part will go. The eight show its clips while it is held (D-093), so the wheel chooses the kind of sound. | Nothing: it is software |  |
| D-083 | KEY is one finger across Maj and Min, TEMPO is one across Sus and Dim, and the wheel sets them | Neither is worth a button of its own (R-33). Both caps have to go down within a fiftieth of a second of each other (Claude's starting value), so sliding from one to the other changes nothing. | Two words marked by laser on the front lip |  |
| D-084 | Push the wheel: volume, stop and start | Volume and stop are always under the thumb. | Nothing: the wheel presses already |  |
| D-092 | The look: orange ends that glow, gold behind the smoke, pale sharps | The owner asked for high-quality and classy, and a little groovy, a little rock-n-roll and a little psychedelic (R-22). | About 3 dollars for the orange ends, the gold print and the smoked deck (Claude's estimate) | Walnut ends. The metal in one deep colour. A strip of amplifier cloth across the back. |
| D-101 | 799 dollars, sold direct | The Orchid has twelve keys and no inputs, and it sells out at 649. A shop would keep 30 to 40% of the price. | None | 699: about 100 dollars less kept on each. 899: getting close to the Digitakt's 1,099, and harder to say yes to. |
| D-102 | A bass, chords and a solo, each on its own keys | The owner wants a root under the little finger, a third and a fifth above it and a solo in the right hand, all at once (R-36). Hold a knob, touch a key, and that sound takes the row from there up. | Nothing: it is software | A split point in a menu. One sound under every key: the bass and the solo would have to share it. |
| D-111 | Each sound says how deep a key speaks | Drums and organs speak at the very top of the press, everything else about 1 mm down. A soft note then comes some 20 ms sooner than it would at the bottom (Claude's sums). | Nothing: it is software | One depth for every sound: too late for a drum, or too easily set off by a resting hand. |
| D-112 | With nothing plugged in, the first key says where the sound comes out | It has no speakers (D-090), so with nothing plugged in it is silent and someone might think it is broken. The screen says where to plug in, and the strip blinks above PHONES. | Nothing: the sockets can already tell whether something is in them | Saying nothing: the first minute would be silent. A leaflet in the box: few people read them. |

### Open questions

|  | Question | It decides |
|---|---|---|
| Q-13 | What is it called? | The name on the back, the plugin and the campaign |
| Q-26 | When you jam with other people, who is there and what are they playing? | Whether another player needs a way in: a second pedal, a key colour of their own, or only the clock |

## How it compares

|  | Price | Size, mm | Weight, g | Battery | Tracks | Played on | 48 V microphone | Guitar | Sections | Metre | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **This** | $799 | 262 × 156.5 × 44 | 1,232 | about 5.6 hours | 8 | 32 keys, 8 chord keys | one | yes | 8, copied live | any, shown in light |  |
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
| Height, table to the top of the ends | 44 mm |
| Sockets stand out behind | 3.8 mm |
| Weight | 1,232 g |
| Metal, width | 252 mm |
| Metal, depth | 154 mm |
| Each end | 5 mm thick |
| Each end reaches in front of the metal, and behind it | 1.5, 1 mm |
| Floor | 1.6 mm |
| Back wall | 2.6 mm |
| Front lip, above the metal's underside | 12.5 mm |
| Feet | 2.5 mm |
| Metal | One extrusion of aluminium: floor, front lip, key step, hood and back wall in one piece (D-054, owner) |
| How it closes | The three trays (front keys, back keys and hood) and the main board are joined up and tested in the open. The metal goes on over the key trays and the board, and the board is pushed back until its sockets meet the wall. The hood slides in from the right and the battery from the left. Two ends and eight screws close it. |
| The main board sits forward while the metal goes on | 6.4 mm |
| Heat | The processor sits on a soft pad on the metal floor, so there is no fan |

### The hood

*The owner's: D-105*

|  |  |
|---|---|
| It lies back | 18.5 degrees |
| Its front edge, from the front of the metal | 104.2 mm |
| Its front edge, up from the metal's underside | 25.4 mm |
| Up its slope, to the crest | 47 mm |
| Its sheets, from the outside in | Smoked face 2.95 mm, black mask 1.2 mm, light board 1.6 mm, each 45.4 mm up the slope |

### What stands on what

Heights above the metal's underside.

|  | mm |
|---|---|
| Front key board, its underside | 5.1 |
| Front key plate, its top | 8.8 |
| Back key board, its underside | 13.1 |
| Back key plate, its top | 16.8 |
| Main board, its underside | 3.35 |
| The battery's tin, its top | 9.75 |
| Front white keys, their tops with the keys up | 16.9 |
| Front sharps, their tops with the keys up | 21.9 |
| Back white keys, their tops with the keys up | 24.9 |
| Back sharps, their tops with the keys up | 29.9 |

Every other size, down to a hook, is in `spec/instrument.toml` with a word on what it is for, and in the 3D model (`model/instrument.step.gz`), which is made from it.

## The look

*The owner's: D-107. Proposed: D-092*

|  |  |
|---|---|
| The metal | Black, anodised, with its words marked by laser |
| The ends | Fluorescent orange acrylic, whose edges gather the light and glow |
| The hood's face | Smoked, so a light shows only when it is lit, with gold rays printed behind it that spread from the screen |
| The keys and the eight | Dark naturals, cream sharps and a cream eight. Each has a line 2 mm wide that is black until it lights: along the top and down the front of a white key, along a sharp, and across each of the eight |
| The wheel and its deck | Clear, with curling gold lines printed under it, in a smoked deck with the same lines |

## The face

*The owner's: D-080, D-001, D-003, D-030, D-060*

|  |  |
|---|---|
| The rule | The wheel sits beside the front row, and to its right are the eight in two rows of four. Nothing else is in that area. The hood holds eight knobs, the screen between knobs 4 and 5, and the strip of lights on its crest. |
| The places | The owner decided what goes where. The exact millimetres are Claude's, worked out on the 3D model. |
| A sharp's switch, behind the white keys' in its row | 22.5 mm |

x is measured from the middle, y from the front of the metal.

| What | x | y |
|---|---|---|
| Front row, C3 to B3: white keys | -115.5, -94.5, -73.5, -52.5, -31.5, -10.5, 10.5 | caps 4.5 to 53.5, switches 19 |
| Front row: sharps | -107.04, -81.96, -45.06, -21, 3.06 | switches 41.5 |
| Back row, C4 to G5: white keys | -115.5, -94.5, -73.5, -52.5, -31.5, -10.5, 10.5, 31.5, 52.5, 73.5, 94.5, 115.5 | caps 54.5 to 103.5, switches 69 |
| Back row: sharps | -107.04, -81.96, -45.06, -21, 3.06, 39.96, 65.04, 101.94 | switches 91.5 |
| Wheel, 40 mm across | 42.5 | 29 |
| Its deck, 42.5 × 49 mm, printed PUSH + TURN VOLUME and PUSH STOP | 42.75 | 29 |
| The eight, each 14.25 × 24 mm, near row: Maj, Min, Sus, Dim | 72.125, 87.375, 102.625, 117.875 | 16.5 |
| The eight, far row: M7, 7, 9, 6 | 72.125, 87.375, 102.625, 117.875 | 41.5 |
| Knobs 1 to 8, 16 mm across | -113.45, -88.35, -63.25, -38.15, 38.15, 63.25, 88.35, 113.45 | 23.7 up the hood |
| Screen's window, 49.4 × 37 mm | 0 | 23.7 up the hood |
| Strip, 80 lights in one even row | -119.475 to 119.475 | 43.4 up the hood |

Marked on the front lip: KEY under the seam of Maj and Min, TEMPO under the seam of Sus and Dim.

## The keys

*The owner's: D-001, D-005, D-006, D-104, D-109, D-110. Decided: D-007, D-008, D-009, D-088, D-108*

|  |  |
|---|---|
| Key length, front to back, with its gap | 50 mm |
| White keys, centre to centre | 21 mm |
| White key's top, without the gaps | 20.3 × 49 mm |
| Sharp | 8.5 × 24.5 mm |
| Sharps stand above the white keys by | 5 mm |
| The back row stands higher by | 8 mm |
| Travel | 3.2 mm |
| Force | About 33 gf at the top rising to about 52 at the bottom, by the switch maker's drawing. This is the middle one of three. The same switch is sold at 35, 45 and 50 gf (S-90), and they all fit the same hole |
| Switch | Gateron's low-profile silent switch, one under every key and each of the eight. A soft ring on its stem meets each end of the travel. Its own contacts aren't used |
| What keeps a key level | A bent steel wire, 1.8 mm thick, in a greased rail beside each white key's switch. It ties the two ends of the cap together, so the key goes down level. A soft strip under both ends keeps plastic from landing on steel |
| Plate | Black stainless steel, floating in silicone along both long edges |
| Under the front row | A plain silicone sheet on the floor. Every switch's foot stands on it, so a palm pushes straight into the floor |
| How it is read | A sensor on the board below each key reads a small magnet in it, and gives speed, release and pressure |
| Learning your touch | When asked, it listens to a minute of soft, normal and hard playing and sets how the keys answer a touch. The web editor can change that or put it back |

## The eight

*The owner's: D-080. Proposed: D-039*

|  |  |
|---|---|
| What they do | The near row is the kind of chord, the far row what is added. Tap to keep a kind on, tap again to let it go, or hold to use it only while held. |
| Acts on | The chord keys and chords in the key act on whichever sound a key plays, except drums |
| One finger | The caps sit so close that one finger on a seam presses two, and one finger where four meet presses all four |
| Near row | Maj, Min, Sus, Dim |
| Far row | M7, 7, 9, 6 |

| Pressed together | Gives |
|---|---|
| Maj + M7 | Major seventh |
| Min + 7 | Minor seventh |
| Sus + 9 | Suspended ninth |
| Dim + 6 | Diminished seventh |
| Maj + 7 | Dominant seventh, with two fingers |
| Min + Sus + 7 + 9 | Minor eleventh, with one finger where the four meet |
| Maj + 7 + 9 + 6 | Thirteenth |

## The knobs

*The owner's: D-060. Decided: D-091*

|  |  |
|---|---|
| What it is | One piece of lead-free brass, finely grooved, in a milky bearing with stiff grease. It turns for ever and clicks 0.3 mm |
| How it is read | Two sensors under the light board read a ring magnet on the knob's foot. The ratio between them gives the angle and their strength gives the click, so there is no contact to wear out |
| Its ring | Sixteen windows in four groups of four, and one thin ring hugging the knob |
| The ring's inner and outer edge, from the knob's centre | 10, 12.3 mm |
| Lights in each | 20 |

## The wheel

*Decided: D-052*

|  |  |
|---|---|
| What it is | Clear acrylic on a brass hub in an oil-filled bearing, with its lights under it. It turns for ever and presses 0.6 mm |
| How it is read | Two sensors under the board read a magnet on its shaft. The ratio between them gives the angle and their strength gives the press |
| Ticks | A small tapper under it gives one tick a step when the wheel changes something in steps. Morphing is smooth and silent |
| Lights | 24 |

## The strip

*The owner's: D-094*

|  |  |
|---|---|
| What it shows | One even row along the hood's crest. Each light is a beat, and a light left dark is the bar line, so the row can show any metre. |
| Now | The beat now is brightest, with a short fading trail |
| If the metre changes | A loop keeps its length in beats |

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
| The picture | There is one view. The circle of fifths, squared off, fills the border in two rings of equal thickness, with the twelve major keys outside and their relative minors inside. The key's six chords are lit in colour, and the chord sounding is white. |
| It only shows | Nobody touches it, and nothing depends on reading it in full sun |

![The screen at rest and while things are held](../drawings/screen.png)

### The screen's panel

*Decided: D-096*

|  |  |
|---|---|
| Panel | 2.4 inches, 320 × 240 pixels, seen from every side, 1,000 nits |
| Picture | 48.96 × 36.72 mm |
| Pixel | 0.153 mm |
| Glass | 60.3 × 42.7 × 2.4 mm |
| Where | Under a window in the light board, behind the smoked face |

### The middle of the screen

*Proposed: D-033, D-036*

|  |  |
|---|---|
| At rest | The chord's name over a double staff with the key signature, its Roman numeral between the staves, and the notes sounding now, each on the staff of its pitch |
| While something is held | That thing instead: a track's eight clips, the eight sections, the key, the tempo or the metre, or a knob's name and value while it turns |
| Naming a chord | A chord is named once no new note has come for about 60 ms (Claude's estimate). Fewer than three notes are named as notes |
| In the rings | The chord sounding turns the cell of its root white, on the inner ring if its third is minor and on the outer ring if not. That way a suspended or a diminished chord has a cell too |

### The picture's sizes

*Proposed: D-033*

|  |  |
|---|---|
| Keys on each side | 3 |
| Clockwise from the top left | F, C, G, D, A, E, B, F♯, D♭, A♭, E♭, B♭ |
| Outer and inner ring, top and bottom | 3.05, 3.05 mm |
| Both rings at the sides, against top and bottom | 1.8 times as thick |
| Line between two keys | 0.35 mm |
| Room round a name | 0.25 mm |
| The m of a minor, against its letter | 0.7 times as tall |
| Between two lines of the staff | 1.53 mm |
| Lettering | major 3, minor 2.4, name 4.2, numeral 3.4, held 4.2, held number 6, small 2 mm |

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
| Staff | `#cfcfd6` |
| Numeral | `#e6e6ee` |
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
| The rule | A light in a key, a ring or the wheel wears the colour of the kind of sound it belongs to. White means now: a key pressed, the chord sounding, the beat, a value the wheel is changing. Red only ever means what a click will keep. Dark means empty, or outside the key. |
| Keys | A dim line in the sound's colour. The notes of the chord playing now are bright, and a key pressed is white |
| The wheel | How far the sound in your hands is morphed, in that sound's colour. While the wheel changes something else, it shows how far along that is, in white |
| A ring while its loop plays | The whole loop, clockwise from the top. What has gone is bright and what is to come is dim |
| A ring that is muted | The thin ring is bright and the windows very dim, so you can tell without the colour |
| A ring that waits | It blinks until the bar line |
| The sound in your hands | The thin ring alone. For a microphone or a guitar the windows show its level, and a full ring is too loud |
| Never colour alone | Each track also has its own knob, and each chord its cell and its name |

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
| Gold | `#e0b85c` |
| Marks | `#d9d7cf` |

## How it plays

*The owner's: D-002, D-018, D-071. Proposed: D-047, D-048, D-066, D-079, D-081, D-082, D-083, D-084, D-102*

|  |  |
|---|---|
| The rule | Hold a thing, pick with the eight, turn the wheel (D-071, owner). It never guesses and never plays by itself, and what you ask for lands on the next bar line (R-38, owner). |
| Click or hold | A press is a click when it is shorter than a third of a second, turns less than ten degrees and nothing else is touched during it. Any other press is a hold, so a hold can never mute or stop anything (Claude's starting values) |

### Chords and notes

| Do this | It gives |  |
|---|---|---|
| Front row, with a kind of chord on | The root | Proposed: D-079 |
| Back row, same hand | The top note. The instrument fills in the notes between, close under the top so they hardly move, and lights them | Proposed: D-079 |
| Play the third, the fifth or a tune yourself | Exactly what you play. Every note held on the chord's keys goes into the chord | Proposed: D-079 |
| Hold a knob and touch a key | That sound takes the row from that key up, so a bass, chords and a solo each have keys of their own | Proposed: D-102 |
| No kind of chord on | Both rows are a plain keyboard (R-05, owner) | The owner's: D-001 |

![Both hands on the face, and what each thing does](../drawings/how-it-plays.png)

### The controls

|  | Turn | Push in and turn | Click | Hold |  |
|---|---|---|---|---|---|
| **An empty knob** | Try the sounds of that kind | The length to keep | Keep the last full round of that length. With nothing played, start the sound's own part: a kit's beat, or a bass that follows the chords (D-047) | Its eight clips are on the eight, and the wheel rolls through the kinds of sound. Touch a key and this sound starts there (D-102) | Proposed: D-082 |
| **A knob with a loop** | Level | Filter | Mute, or bring back. If a pass is waiting (red), keep it | Its eight clips are on the eight, and the other seven knobs shape its sound: Tone, Shape, Attack, Release, Space, Echo, Drive. The wheel changes its patch. Touch a key and this sound starts there, and a recorded sound is cut up across the keys from there. Double click: hear it alone, until the next | Proposed: D-081, D-066 |
| **The wheel** | Morph the sound in your hands | Output volume | Stop on the next downbeat. Push again before it to play on, or push when stopped to start from the top | The eight sections on the eight | Proposed: D-084 |
| **Maj and Min together, one finger (KEY)** | Roll the wheel: the key walks round the circle of fifths, a tick a step | Push the wheel: major or minor | Chords in the key, on or off | The screen shows the circle with the new key | Proposed: D-083 |
| **Sus and Dim together, one finger (TEMPO)** | Roll the wheel: beats a minute | Push the wheel and roll: the metre (D-094, owner) | Tap four times: the tempo | The other six are the feel: straight, swung, and the click | Proposed: D-083 |
| **The pedal** |  |  | The first switch keeps what was just played, and the second goes to the next section |  | Proposed: D-048 |

## Tracks, clips and sections

*The owner's: D-060, D-061, D-014*

|  |  |
|---|---|
| Tracks | 8 |
| What a track is | One under each knob. A track holds anything: the sound engine, a sampler, a voice or a guitar. Each loop keeps its own length, and they all go round on one clock. |
| A loop's length | 1, 2, 4, 8, 16 bars |
| It starts from | 16 bars |

![Clips under a knob, sections under the wheel, and the strip in five metres](../drawings/sections-and-metres.png)

### Clips

*The owner's: D-093*

|  |  |
|---|---|
| Each track | 8 |
| How to reach them | Hold the knob: the eight are its clips, read like a page, far row first |
| A lit key | It holds a loop, and the bright one is playing. Press it and it takes over on the next bar |
| A dark key | It is empty. Press it and the next loop you keep on that knob goes there |
| The bright key again | The last layer comes off. Press once more and it is back |
| On the screen | The same two rows of four, with each loop's length in bars |

### A new clip's length

*Proposed: D-082*

|  |  |
|---|---|
| How it is set | With the knob and a dark key held, roll the wheel. That way you can set the length on a knob that already holds loops |

### Sections

*The owner's: D-093, D-095*

|  |  |
|---|---|
| How many | 8 |
| How to reach them | Push the wheel in and hold: the eight are eight sections |
| A lit key | Press it and every track goes there on the next bar |
| A dark key | Press it and everything playing is copied there with its mutes, and you hear no change |
| Made by | Copying what is playing, then muting parts or playing one part again |
| On a change | A track with nothing of its own in the new section plays on |
| Remembers | Its mutes |
| On the screen | The same two rows of four, with the tracks each section holds |

### Keeping what was played

*The owner's: D-093*

|  |  |
|---|---|
| A click | Keeps the last whole phrase of the length chosen, counted from the top of the clock. It may come at any time in the round after the good one |
| Shown first | Those bars glow red on the strip before the click |
| On a clip that sounds | The pass goes on top |
| On a clip that is muted | The pass takes its place, so a bad take needs no undo |
| When | It lands on the next bar line, and the ring blinks until it does |
| No guessing | The length is the one you chose, the tempo is tapped, rolled or clocked, and the key is set by hand |

### What else a loop can do

*Proposed: D-062, D-067, D-074, D-059*

|  |  |
|---|---|
| New chords | A loop remembers its place in the chord, so new chords in the left hand move the bass and the melody with them (the owner agreed to the direction) |
| A muted loop | Keeps going round silently, so it comes back where it would have been |
| Finishing a song | Play the sections through and that is the song, kept as a stereo take and its parts. Or open the session in Ableton, with its tracks, clips and scenes |
| What is kept | Every clip, section, sound and setting is written to storage as it is made. It is still there after sleep, a flat battery or a night |
| A new tempo | Recorded sound stretches to follow, at the same pitch |
| On waking | As it slept, but stopped, and with the headphones turned low. The first time, you have a chord sound in your hands, in C, and nothing loops |
| In a minor key | The chord on the fifth is minor, as in the owner's own app |

## Sound

*The owner's: D-068*

|  |  |
|---|---|
| The engine | Sonido has synth engines, 36 effects, rigs that morph between two settings, and a theory crate that knows keys, chords and the smallest moves between them |
| Patches | Synth, sound and effect patches and rigs are made in Sonido's web editor and loaded over USB |
| No menus | Anything that would need a menu, a name or typing is in the editor on a laptop |

### What a sound holds

*Proposed: D-063, D-070, D-111*

|  |  |
|---|---|
| One patch | One patch holds the whole sound: the synth or sample, its effects, its morph and, for drums, a beat |
| How deep a key speaks | Each sound says how deep a key speaks: drums and organs at the very top, the rest about 1 mm down |
| The room | An effect that a knob holds like any other sound. Whatever is sent to it rings in the chord being played |
| Gain | For a microphone or a guitar, Drive is the input's gain, set by hand |

## The electronics

*Decided: D-057, D-096, D-103*

|  |  |
|---|---|
| What | Two processors on four boards, with a little extra board for the microphone's socket. The main one runs Sonido, the loops and the screen. The second reads the keys, the knobs and the wheel and drives the lights, so a key is read on time however busy the main one is. |
| Made from | Chips their makers sell today. Each one's shop number, its price and the stock on the day it was read are under Parts. No shop's shelf holds enough for 1,000 instruments of every part, so a run is ordered ahead |
| The cables between the boards | Flat, 0.5 mm apart, straight, at the right-hand end |
| Ways in each cable | 20 |

| What is inside | Chip | On | Does |
|---|---|---|---|
| Main processor | Rockchip RK3566 | Main board | Sonido, the loops, the screen |
| Memory | 1 GB LPDDR4 | Main board | The loops being played |
| Storage | 8 GB eMMC | Main board | Sounds, clips, sessions |
| Power chip | Rockchip RK817-5 | Main board | Supplies, charger, gauge, the headphones' own converter |
| Sound converter | TI TLV320AIC3204 | Main board | Two in, four out |
| Back sockets | Mic, guitar, L, R, phones | Main board | Preamp, output and headphone drivers |
| USB-C and MIDI | Onsemi FUSB302B, USB 2, MIDI in and out | Main board | Charging, computer, stick, keyboard, clock |
| Second processor | Raspberry Pi RP2354B | Back key board | Reads the hands, drives the lights |
| Back row | 20 sensors, 20 lights | Back key board | A pair under every key |
| Front row, wheel, the eight | 22 sensors, 44 lights | Front key board | Under the keys and the wheel, and the tapper |
| Knobs, rings, strip | 16 sensors, 320 lights | Light board | Under the knobs and along the crest |
| Screen | 2.4 inches, 320 × 240 | Light board | The circle and the staff |
| Battery | Two flat lithium cells | Under the back row | In a steel tin, and comes out |

|  | From | To | By | Carries |
|---|---|---|---|---|
| 1 | Second processor | Main processor | SPI | Keys, knobs, wheel, and what to light |
| 2 | Main processor | Screen | SPI | The picture |
| 3 | Main processor | Sound converter | I2S | Sound in and out |
| 4 | Sound converter | Back sockets | Analogue | Microphone, guitar or line, left, right |
| 5 | Main processor | Power chip | I2S, I2C | Headphone mix, battery state |
| 6 | Power chip | Back sockets | Analogue | Headphones |
| 7 | Main processor | Memory | LPDDR4, 32 bits | Everything running |
| 8 | Main processor | Storage | EMMC, 8 bits | Everything kept |
| 9 | Main processor | USB-C and MIDI | USB 2, serial | Patches, sessions, every track's sound, MIDI |
| 10 | USB-C and MIDI | Power chip | 5 V, 3 A | Charging, or 5 V out to a stick |
| 11 | Battery | Power chip | 3.7 V | Power |
| 12 | Back row | Second processor | Analogue, SPI | Key heights in, lights out |
| 13 | Front row, wheel, the eight | Second processor | Analogue, SPI, I2C | Key heights in, lights and ticks out |
| 14 | Knobs, rings, strip | Second processor | Analogue, SPI, I2C | Knob angles in, lights out |

The same numbers stand on the lines of the picture.

![Every chip and board, and what passes between them](../drawings/system.png)

### Main processor

*Decided: D-057, D-096*

|  |  |
|---|---|
| Chip | Rockchip RK3566, four Cortex-A55 cores at up to 1.8 GHz |
| Memory | 1 GB LPDDR4, one chip, 32 bits wide |
| Storage | 8 GB eMMC |
| Runs | Linux with a real-time kernel, and Sonido, the looper and the screen, all in Rust |
| Why this one | It is the cheapest chip found that is likely to run eight tracks of Sonido with effects, and it is sold with its own power chip |
| Proved by | T-1 proves it on a bought board before any board is laid out |
| If it fails | The next chip up, Rockchip's RK3576, on the same plan, and never a bought module |

### Second processor

*Decided: D-057, D-096, D-103*

|  |  |
|---|---|
| Chip | Raspberry Pi RP2354B, two Cortex-M33 cores at 150 MHz, 2 MB of flash inside |
| Runs | Rust, with no operating system: keys, knobs, wheel, tapper, power key and every light |
| After the power key | The keys light within a twentieth of a second, while the main processor wakes |
| Pins it has | 48 |

| Pins used for | How many |
|---|---|
| Analogue inputs, one for each sixteen-way switch | 5 |
| Address of the sixteen-way switches | 4 |
| Power to the five groups of sensors | 5 |
| Light drivers: clock, data, six selects, enable | 9 |
| Link to the main processor: four wires and an attention line | 5 |
| I2C to the tapper's driver and the room light sensor | 2 |
| Power key and its light | 2 |
| Wake and asleep, to and from the main processor | 2 |
| **Used** | **34** |

### Boards

|  | Size, mm | Layers | Where | Carries |
|---|---|---|---|---|
| Main board | 220 × 38, with an ear 15.4 × 8.3 | 6 | Back of the floor, processor underneath against a soft pad on the metal | Processor, memory, storage, power chip, sound converter, preamp, drivers, every socket but the microphone's |
| Light board | 251.2 × 45.4 | 4 | In the hood, behind the black mask and the smoked face | The strip's lights, the rings' and the rims', their drivers, the knobs' sensors, the room light sensor, the plug for the screen |
| Front key board | 251.2 × 46.8 | 4 | Under the front row, the wheel and the eight | The sensors and lights of the front row, the wheel and the eight, their drivers, the tapper and its driver |
| Back key board | 251.2 × 39.4 | 4 | Under the back row | The second processor, the back row's sensors and lights, their driver |

### Cables

|  | Length, mm | Carries (ways) |
|---|---|---|
| Front key board to back key board | 36 | Ground (3), 3.3 V (1), 5 V for lights (1), sensor readings (2), switch address (4), sensor power (2), light drivers (5), I2C to the tapper's driver (2) |
| Back key board to main board | 42 | Ground (4), 3.3 V (2), 5 V for lights (3), link to the main processor (5), power key and its light (2), wake and asleep (2), loading the second processor (2) |
| Back key board to light board | 50 | Ground (3), 3.3 V (1), 5 V for lights (2), knob readings (1), switch address (4), sensor power (1), light drivers (6), I2C to the room light sensor (2) |
| Light board to main board, for the screen | 36 | Ground, one beside each fast line (11), 3.3 V (1), backlight (2), clock, data, select, data or command, reset, start of a picture (6) |

### Reading the hands

*Decided: D-055, D-097*

|  |  |
|---|---|
| Sensor | MT9102ET, a plain magnetic sensor, 1.6 mV a gauss at 3.3 V |
| A reading takes | 2 microseconds |
| Passes a second | 8,000 |
| Knob sensors read on each pass | 2 |
| Groups, powered one by one | The front keys, the eight and the wheel, the left back keys, the right back keys, the knobs |
| Each draws | 6 mA |
| Resting | A group whose keys are still is powered for 80 microseconds, a thousand times a second, and goes to full speed within a millisecond of the first movement (Claude's sums) |
| Levels | Each key's own top and bottom are measured in the factory and again as it is played, so no key drifts. The magnet of a pressed neighbour also pulls at a sensor, as if its own key stood up to 0.3 mm higher (Claude's sums). That pull is known for every key, and is taken away |
| Sensors | 58: 1 under each of 40 keys, 2 under each of 8 knobs, 2 under the wheel. That is 22 on the front key board, 20 on the back key board, 16 on the light board |
| All of them on | 348 mA |
| Sixteen-way switches | 5: 2 on the front key board, 2 on the back key board, 1 on the light board |
| Read on every pass | 42 sensors, and 2 of the knobs', in 88 of the 125 microseconds a pass has (Claude's sums) |

### Lights

*Decided: D-055, D-096*

|  |  |
|---|---|
| Kinds | Small colour lights in the rings, the rims and under the wheel, a strong one in the window of every switch, and a white and a red side by side at each place on the strip |
| Lights a driver can hold | 216 |
| Why two under the front row | A driver lights its rows in turn, so the fewer lights it holds, the brighter each can be. The front keys have one to themselves, and the wheel and the eight share the other |
| Dimming | 62,500 dimming cycles a second and at least 4,600 refreshes, so a phone's camera sees no flicker (Claude's sums from the driver's datasheet, S-77) |
| Daylight | A sensor behind the smoked face sets the brightness for sun, stage or a dark room |
| Lights | 384: 184 small colour, 40 brighter colour, 80 white, 80 red. That is 44 on the front key board, 20 on the back key board, 320 on the light board |
| Drivers | 6: 3 on the light board, 2 on the front key board, 1 on the back key board |

## Sound in and out

*The owner's: D-053, D-090. Decided: D-055. Proposed: D-112*

|  |  |
|---|---|
| Rate | 48,000 samples a second, 24 bits |
| Microphone | 48 V through two matched 6.81 kilohm resistors, then two quiet transistors and an op-amp, then the converter's left input. The converter's own 0 to 47.5 dB of gain replaces a gain knob |
| Guitar or line | A guitar goes through a buffer of 1 megohm to the converter's right input. A stereo line has a second buffer and takes both inputs, so the microphone rests meanwhile. You choose which in a setting |
| Outputs | Left and right, balanced, at line level, and a plain cable works as well. With nothing in the right socket, the left carries both (R-09, owner). A setting sends the band left and the voice right. Both are meant to stand the 48 V that a mixer can send back up the cable (T-6) |
| Headphones | From the power chip's own converter and a driver on the quiet plus and minus 5 V: 58 to 78 mW a side, by the headphones (Claude's sums). Only the headphones can carry the click, or play the next clip before the room hears it |
| With nothing plugged in | The first key makes the screen say where the sound comes out, and the strip blinks above PHONES |
| A microphone of its own | None (R-38, owner) |

## The back, from the left as seen from the front

*The owner's: D-053*

x is measured from the middle, and up from the metal's underside.

| Label | x, mm | Up, mm | Hole, mm | Socket | Does |
|---|---|---|---|---|---|
| MIC | -93 | 14.45 | 22.4 | Takes XLR or 6.35 mm, held by a spring | A microphone, with 48 V when switched on |
| 48 V | -74 | 7.1 | 4.6 × 2.6 | Slide switch | Power for a condenser microphone |
| GUITAR / LINE | -58 | 12.69 | 11.4 | 6.35 mm | A guitar, a bass, or a stereo line from a synth, a phone or a laptop. It goes through the effects and can be looped |
| PEDAL | -37 | 12.69 | 11.4 | 6.35 mm | Two foot switches, a sustain pedal, or an expression pedal, so a foot can morph. Nothing needs it |
| OUT L / MONO | -16 | 12.69 | 11.4 | 6.35 mm | Left, or everything in mono, balanced |
| OUT R | 3 | 12.69 | 11.4 | 6.35 mm | Right, or the voice alone, balanced |
| PHONES | 22 | 11.55 | 6.4 | 3.5 mm | Headphones, with the click if wanted, or with the next clip before the room hears it |
| MIDI IN | 37 | 11.55 | 6.4 | 3.5 mm | Clock and notes in, wired the standard way, type A (S-78) |
| MIDI OUT | 52 | 11.55 | 6.4 | 3.5 mm | Clock and notes out, wired the same way |
| USB-C | 70 | 6.23 | 9.5 × 3.8 | USB-C | Charging. Also a computer, with every track on its own channel, MIDI, patches and sessions. Or, on its own power, a memory stick, a keyboard, earphones or a speaker. Through a hub it does both at once |
| POWER | 90 | 8.55 | 8.4 | Lit key | Sleep and wake |

Every socket's name stands on the back wall, and again on the metal band along the crest, to be read from the front.

## Power

*The owner's: D-089. Decided: D-097*

|  |  |
|---|---|
| Battery | Two flat lithium cells side by side in wiring, end to end in place, 110.5 × 40 × 6.2 mm each, with a safety board and a heat sensor |
| Energy | 25 Wh |
| Share that can be used | 92% |
| Where it sits | A closed steel tin under the back row. Four screws take the left end off, and an orange ribbon pulls it out |
| Power chip | RK817-5. It holds the charger, the battery gauge, the clock, the headphones' converter and every supply the processor needs but its cores' |
| Charging | USB-C at 5 V and 3 A from any charger, with no fast-charge chip. About 2.5 hours asleep, 4 while playing (Claude's sums) |
| Sleep | The power key puts it to sleep and never switches it off, so the session is where it was. Asleep, it lasts about three weeks (Claude's sums) |
| Heat and cold | Charging runs only while the cells are between 0 and 45 C. At 60 C it warns, keeps everything and sleeps |
| Other supplies | Three small boosts: 5 V for the lights and for whatever hangs on the USB-C socket, 48 V for the microphone, and about 6 V for the screen's own light. There is one supply for the processor's cores, and two quiet 5 V supplies, plus and minus, for the sound |
| Lost in the supplies | 12% |
| Measured | Every load below is Claude's estimate from datasheets, and T-7 measures them |

| Load, watts | Playing | Flat out |
|---|---|---|
| Processor, memory and storage | 2.00 | 2.50 |
| Lights | 0.50 | 2.00 |
| Screen | 0.25 | 0.70 |
| Key, knob and wheel sensors | 0.35 | 1.15 |
| Second processor | 0.10 | 0.10 |
| Sound: converters, preamp, output and headphone drivers | 0.40 | 1.00 |
| Microphone's 48 V | 0.00 | 0.40 |
| **From the battery, with what the supplies lose** | **4.1** | **8.9** |
| **Hours** | **5.6** | **2.6** |

## Firmware

*Decided: D-098*

|  |  |
|---|---|
| Who does what | The second processor turns magnets into notes with a speed and a time, and lights what it is told to. The main one turns notes into sound, keeps the loops and draws the screen |
| Clock | One sample clock, the converter's. Every loop, light and MIDI tick is counted from it, so nothing drifts apart. When another machine's clock comes in, the tempo follows it (R-08, owner) |
| Saving | A clip is written to storage while it is being played, and the session's state on every change. If you pull the battery, you lose at most the last second |
| Updates | From the web editor over USB. Two copies of the system are kept, so a failed update starts the old one |
| Rescue | Hold the power key for ten seconds to restart. Hold it with C and B on the front row to start the old copy |
| Radio | None: no Wi-Fi and no Bluetooth |
| Room in memory | Eight tracks of 16 bars at 40 beats a minute, in stereo, take about 295 MB, and the system and Sonido about 200 (Claude's estimate). 1 GB leaves room. T-1 measures whether 512 MB would do |
| Room in storage | A session with all 64 clips full of recorded sound, 16 bars at 90 beats a minute, takes about 0.8 GB, so about eight fit beside the sounds. Clips of notes take almost nothing (Claude's sums) |

| From key to sound | ms |
|---|---|
| Key read | 0.13 |
| Decided, and sent to the main processor | 0.2 |
| Two buffers of 64 samples | 2.67 |
| Converter | 0.4 |
| **All of it** | **3.4** |

## Safety and rules

*Decided: D-099*

|  |  |
|---|---|
| Checked by | Claude, on the 3D model and on paper. Nobody qualified has checked it yet, and somebody must before anything is built or sold. |
| Last checked | 2026-12-26 |

- The cells have 1 mm to swell in their tin, and the pack is bought with its own shipping test reports. The tin is bare steel inside, so the pack maker first wraps the cells' edges and their safety board in film.
- A steel wall stands between the battery's plug and the acrylic end, and a clip closes the notch its lead comes through.
- The acrylic ends burn slowly and can splinter, so nothing hot touches them and their edges are rounded.
- Charging stops when the cells are hot or freezing, and if they get hotter still the instrument sleeps (the temperatures are under Power).
- Nothing outside is live above 5 V except the microphone socket, whose 48 V is limited to 14 mA.
- Both outputs should stand the 48 V that a mixer can send back up the cable (T-6).
- The headphones can reach about 118 dB, loud enough to harm (Claude's sums), so their level starts low after every sleep.
- Each key's magnet is closed into a cup, so it should stay there even when a cap breaks (T-8). It matters, because each is about twice as strong as the United States allows for a loose one (S-94, Claude's sums).
- Edges a hand can reach are broken by at least 0.3 mm, and no gap between keys can trap a finger.
- Many lights flashing together can set off seizures, so together they never flash more than three times a second (S-95).
- The manual warns about a hot car, swallowed magnets, pacemakers (keep it 15 cm away, S-95), loud headphones, flashing lights and children under three.

| Where | What it must pass |
|---|---|
| United States | FCC Part 15 B, for radio noise |
| European Union | CE: electromagnetic compatibility, RoHS, and the battery regulation 2023/1542. From 18 February 2027 that asks for a battery the owner can take out (S-54), and this one can be |
| Everywhere it is shipped | UN 38.3 for the battery, IEC 62133-2 for the cells, IEC 62368-1 for the whole |

## Hard problems and tests

Each is something in the metal and plastic that no page, sum or drawing can settle. It has to be built and touched.

|  | Problem | Solved already | Left | Settled by |
|---|---|---|---|---|
| HP-1 | **The key's motion.** The key has to stay level and quiet through years of drumming. Our white key is 49 mm long and stands on one switch, so it wants to tip when it is pressed near an end. The wire that stops it has to be a little loose, so it can rattle. | Every computer keyboard levels its long keys with such a wire, and one that uses our switch's family is praised for being quiet (S-88). Our switch lands softly both ways (S-90), our wire is thicker than theirs, and a soft strip lies under both ends of every white key (D-108). | Nobody has shown it on a key this long that is drummed on for years. On a keyboard with silent switches the space bar, a long key on such a wire, still slaps (S-92). | T-3 |
| HP-2 | **The key's feel.** It has to feel like an instrument to a keyboard player and still drum well. A piano key throws a weight and ours pushes a spring, so it could feel like typing. | A magnet reads the whole press. People already drum on mechanical keys that read pressure, and like them (S-89). Key players do love a light sprung key when it is quiet, soft at both ends and answers a light touch (S-91). | Nobody knows yet whether this spring, on this key, feels like an instrument. Only the owner's hands can say, and the first touch costs 17 dollars (T-11). The spring can be changed without a new mould. | T-3 |
| HP-3 | **Lights in daylight.** They have to be readable under the hands. Daylight lights up the plastic itself, so a lit key has to look brighter than the sun already makes it. | Cockpit buttons are made to be read in full sun. They are black until lit, with a small lit area, a dark filter and a strong light (S-85). Every key and each of the eight is now drawn that way (D-107). A hobbyist cured a DJ controller with stronger lights (S-86). | On paper, in open shade, a lit key looks 6 to 10 times as bright as an unlit one in white, and about 3 times in the weakest colour. In full sun it is about 2 times and 1.4 (Claude's sums). Nobody has measured it. | T-4 |

|  | Test | How | Passes when | Before |
|---|---|---|---|---|
| T-1 | Sonido on a bought RK3566 board | Eight tracks with effects on each, a morph and the screen running, in buffers of 64 samples, for an hour. Then again with a charger, a memory stick and a keyboard on its USB-C socket through a hub | No dropouts, two of the four cores left mostly free, and the memory it used written down. It charges while the stick and the keyboard work | Any board is laid out |
| T-2 | Sleep and wake | Wake it a thousand times with sound, screen and USB in use | Keys lit in 0.05 s, sound in 2 s, and nothing lost | Any board is laid out |
| T-3 | One octave on a bench, its twelve keys each built a little differently: bought switches, printed caps, wires bent by hand, a cut plate, a small board | The silent switch in its three weights with a magnet in the cap (D-109), on wires of 1.5 and 1.8 mm, fitted loose and close, with and without the soft strip. Press each key at its front edge and at its back, and drum on them. Run one ten million times, about 12 days. The owner plays them | Both ends within 0.3 mm of level, and no rattle at arm's length. With its known pull taken away, pressing one key moves no other key's reading by 0.1 mm. No magnet comes loose. The owner says yes to the feel | Any mould is cut |
| T-4 | Lights outdoors: a key, a ring and a length of strip behind the smoked face | A white key, a sharp and one of the eight, each with its line that is black until it lights. Look at them at several brightnesses from playing distance, in open shade and in sun, about 10,000 and 50,000 lux. Try aqua beside yellow for the bass (D-041) | The bright states can be read at 10,000 lux. Anything that can't is written down and made brighter | The light board is laid out |
| T-5 | The face at full size, printed and with moving keys | The owner plays it, fast on the sharps, with one finger on the seams of the eight and a thumb on the wheel | No finger slips off a sharp, and one finger presses two of the eight nine times in ten | Any mould is cut |
| T-6 | The sound in and out | The microphone: a 150 ohm source, 48 V on, lights running, 40 dB of gain. The headphones and a PA: listen while it charges, from three chargers and from a laptop. Both outputs: send 48 V back up the cable | Input noise at or under -125 dBu, no whine or hum from the lights or a charger, and both outputs unharmed | The second set of boards |
| T-7 | Power and heat | Outdoors, where a burning battery harms nothing: measure every load, play until it is empty, charge it at 40 C, try to charge it in a freezer, leave it in the sun, play with the battery out, and pull the cable while it plays. Watch the cells, and stop at 60 C | Five hours of normal play. It plays on from the battery or the cable alone, no surface gets over 48 C, and it stops charging and sleeps at the temperatures under Power | The second set of boards |
| T-8 | Drops | Outdoors: 0.75 m onto wood, on each corner and face, with the battery in. Then pull on every cap with 67 newtons, as toys are tested (S-94). Never charge that battery again | It plays on, the tin stays shut, no magnet is loose and nothing is sharp | Any mould is cut |
| T-9 | A real session | The owner builds a song with a second section, sings over it, and walks off to play guitar | Their yes | The campaign |
| T-10 | The extruder's word on the thin metal | Send the body's section to two extruders, with a floor 1.6 mm thick and 154 mm wide, in 6063-T5. Ask whether they can push it and how flat they can hold it. A makers' guide advises about 2.4 mm for a shape this wide (S-81) | A written yes. If not, the floor becomes 2 mm, which adds about 42 g (Claude's sums) | A die is paid for |
| T-11 | Which spring, and which landing | The maker's own sample board, 16.99 dollars, with 35 of its low switches and the silent ones among them (S-90). The owner presses and taps them softly, hard and fast | The owner names the one or two their fingers like | The octave of T-3 is built |

### Strength, on the computer

Each part must take at least 2 times its load. These are estimates on the 3D model. No real part has been tested.

|  | Part | Takes, times the load | Bends, mm |
|---|---|---|---|
| Hit hard. The heel of a hand hits the back row | Back plate | 2.03 | 0.19 |
| Hit the eight. A palm lands on the eight | Front plate | 2.14 | 0.27 |
| Lean on the hood. Someone leans on the hood | Hood face | 2.61 | 0.45 |
| Cable yank. A cable is yanked | Body | 2.22 | 0.09 |

The plates and the back wall pass with little to spare. A palm on the eight goes mostly into the switches' feet, which stand on the mat, so the plate is tested with 80 N of a 200 N hit.

## The 3D model

|  |  |
|---|---|
| What | The whole instrument in 3D, to size, made from the same file as this page. model/instrument.step.gz opens in any other 3D program. |
| Bodies | 425 |
| Of them, only light or print | 72 |
| Not drawn | Glue, grease, resistors, capacitors and other small electronic parts |
| Guessed | The length of the screen's own ribbon, the small plugs' and chips' exact places on the boards, which the board house sets |

## What it costs

*The owner's: D-100. Decided: D-096. Prices read on 2026-12-26, in US dollars.*

| One instrument, dollars (Claude's sums) | Run of 1,000 | Run of 10,000 |
|---|---|---|
| Keys and the eight | 20.03 | 11.39 |
| Reading the hands | 13.26 | 13.24 |
| Lights | 6.76 | 6.56 |
| Knobs | 9.60 | 5.92 |
| Wheel | 2.45 | 1.61 |
| Screen | 9.11 | 6.85 |
| Processor, memory and storage | 50.76 | 50.71 |
| Power | 19.01 | 14.31 |
| Sound | 2.15 | 2.10 |
| Sockets | 10.69 | 10.55 |
| Boards and cables | 31.78 | 21.57 |
| Body | 14.15 | 10.07 |
| **Parts** | **189.75** | **154.87** |
| Lost in building and testing, 3% | 5.69 | 4.65 |
| Building, testing, box | 16.10 | 10.38 |
| Duty into the United States, 25.4% | 53.73 | 43.15 |
| Sea freight | 3.00 | 0.50 |
| **Landed in the United States** | **268.28** | **213.55** |

Of the parts' cost, 45% at 1,000 and 54% at 10,000 rests on prices read on a shop's page. The rest is Claude's estimate, with no quote behind it. A price counts as read when it is read on the shop's public page on that day or the day before, at the break nearest below the number the run needs. Where no lower price was read, 10,000 instruments use the same one. Quotes for the switches, the battery, the body and the memory would move the total most.

**Watch:** working memory is expected to stay scarce all through 2027, and storage to fall by a fifth to a quarter by its end (S-74). Memory is the price to watch. **Not counted:** the firmware and the work on Sonido, the free plugin, marketing, returns, payment and campaign fees, tax.

### Paid once

|  | Dollars | Basis |
|---|---|---|
| Moulds for the keys, their lines of light and the chord key, and a die for the plates | 30,000 to 50,000 | (Claude's estimate) a small keyboard's tools |
| Moulds for the small parts: rail, light mask, knob bearing and washer, wheel, its deck and bearing, power key, lead clip | 12,000 to 30,000 | (Claude's estimate) nine small mouldings, several to a tool |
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
| Landed | $268 | $214 |
| Its share of what is paid once | $88 to $199 | $9 to $20 |
| **Kept from each sale** | **$332 to $443, 42% to 55%** | **$566 to $577, 71% to 72%** |
| For comparison: 2.5 times landed, a makers' rule of thumb | $671 | $534 |

### Plan

*The owner's: D-026*

|  |  |
|---|---|
| Order | A free plugin with the same interface first, then the hardware campaign |

## Parts

All 91 lines. The same list for a spreadsheet is `spec/parts.csv`. Each price is for one, in dollars, in a run of 1,000 and of 10,000. "Read" is a price read on the shop's page, and "estimate" is Claude's. The numbers in the picture are those of the list.

![The 3D model pulled apart, each piece with its number and name in the parts list](../model/apart.png)

### Keys and the eight

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-01 | White key, eight shapes from one mould | ABS, charcoal, satin. Moulded. | 19 | 0.12 | 0.05 | estimate: from moulded keycap prices |  |
| P-02 | Line of light, pressed into each white key | Clear polycarbonate, lightly smoked. Moulded. | 19 | 0.05 | 0.025 | estimate: a small moulding |  |
| P-03 | Pale sharp | ABS, cream, satin. Moulded. | 13 | 0.12 | 0.05 | estimate: as a key cap |  |
| P-04 | Chord key with its word | ABS, cream, satin. Moulded, word printed. | 8 | 0.16 | 0.08 | estimate: a key cap and a print |  |
| P-05 | Line of light for the sharps and the eight | Dark smoked polycarbonate. Moulded, two shapes. Black until it lights. | 21 | 0.05 | 0.025 | estimate: a small moulding |  |
| P-06 | Magnet pressed into each key, 3 × 2 mm | Neodymium, nickel plated. Tells the sensor below it how far down the key is. | 40 | 0.03 | 0.02 | estimate: bought by the ten thousand |  |
| P-07 | Low-profile silent key switch | Gateron KS-33GJH10B045NW-X5B. The spring and the soft landings. Its contacts aren't used. | 40 | 0.175 | 0.11 | estimate: from the retail price of its packs, 14 dollars for 35 (S-90). The maker must quote | any low-profile switch in the KS-33 footprint, 3.2 mm of travel |
| P-08 | Leveller under each white key: wire and rail, greased | Spring steel, 1.8 mm. Acetal, black. Wire bent and blackened, rail moulded. | 19 | 0.07 | 0.04 | estimate: as a keyboard's wire stabiliser |  |
| P-09 | Soft strip on the steel, under the ends of the white keys | Soft polyurethane foam, self-adhesive, 0.6 mm. Die-cut. | 4 | 0.07 | 0.04 | estimate: die-cut strip, self-adhesive |  |
| P-10 | Key plate, front and back | 301 stainless steel, half hard, 1.2 mm. Laser-cut at 1,000, stamped at 10,000, then coated black. | 2 | 1.10 | 0.75 | estimate: about 0.12 kg of steel each, its cutting and its coat |  |
| P-11 | Silicone strip along each plate's long edges | Silicone, 50 Shore A, black. Extruded, cut. | 4 | 0.15 | 0.09 | estimate: extruded strip, cut |  |
| P-12 | Quiet mat under the front row | Silicone, 40 Shore A, 1 mm. Die-cut. | 1 | 0.30 | 0.17 | estimate: die-cut sheet, no holes |  |

### Reading the hands

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-13 | Second processor | Raspberry Pi RP2354B, LCSC C39843328. | 1 | 1.34 | 1.34 | read at 1,000 and more, 3,779 in stock | RP2350B (C42415655) with 2 MB of flash beside it |
| P-14 | Magnetic sensor | NOVOSENSE MT9102ET, LCSC C5447698. Turns the height of a magnet into a voltage. | 58 | 0.1657 | 0.1657 | read at 6,000 and more, 0 in stock | JSMSEMI JSM602 (C2900635), 0.135 at 6,000 |
| P-15 | Sixteen-way switch | TI CD74HC4067SM96, LCSC C98457. Hands the sensors to the processor in turn. | 5 | 0.2515 | 0.2515 | read at 1,000 and more, 6,647 in stock | the same type from Nexperia or HGSEMI |
| P-16 | Power switch for a group of sensors | AOS AO3401A, LCSC C15127. Lets still keys rest, to save the battery. | 5 | 0.0445 | 0.0428 | read at 3,000 and more, at 6,000 and more for 10,000 instruments, 1,077,015 in stock | any P-channel transistor in the same case |
| P-17 | Crystal, 12 MHz | YXC Crystal Oscillators X322512MSB4SI, LCSC C9002. The second processor's clock. | 1 | 0.0574 | 0.0468 | read at 500 and more, at 6,000 and more for 10,000 instruments, 274,060 in stock |  |
| P-18 | Tapper's driver | TI DRV2605LDGSR, LCSC C527464. One tick a step under the wheel. | 1 | 0.7651 | 0.7651 | read at 1,000 and more, 8,529 in stock |  |

### Lights

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-19 | Colour light, 1 × 1 mm: rings, rims, wheel | XINGLIGHT XL-B1010RGBT-HF, LCSC C22464515. | 184 | 0.004 | 0.004 | read at 100,000 and more, 85,100 in stock | any 1010 colour light with four legs |
| P-20 | Strong colour light: under every key and each of the eight | NATIONSTAR FM-Z1921RGBA-SH, LCSC C2874120. | 40 | 0.026 | 0.026 | read at 10,500 and more, 273,110 in stock | any four-legged colour light no larger than 2.15 × 2.05 × 1.9 mm |
| P-21 | White light: the strip | XINGLIGHT XL-1608UWC-04, LCSC C965808. | 80 | 0.0029 | 0.0029 | read at 48,000 and more, 5,196,600 in stock | any 0603 white |
| P-22 | Red light beside each white one: the bars a click will keep | XINGLIGHT XL-1608SURC-06, LCSC C965799. | 80 | 0.0022 | 0.0022 | read at 48,000 and more, 5,405,000 in stock | any 0603 red |
| P-23 | Light driver | AWINIC(Shanghai Awinic Tech) AW20216SQNR, LCSC C7385556. | 6 | 0.6612 | 0.6612 | read at 1,000 and more, 280 in stock | Lumissil IS31FL3743B, 198 lights each, seven of them |
| P-24 | Room light sensor | LITEON LTR-303ALS-01, LCSC C364577. | 1 | 0.2606 | 0.2606 | read at 1,000 and more, 7,925 in stock |  |
| P-25 | Light mask: a window for every light | ABS, black, 1.2 mm. Moulded. | 1 | 0.35 | 0.15 | estimate: one flat moulding |  |

### Knobs

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-26 | Knob, cap and shaft in one piece | Lead-free brass C69300, about 9 g. Turned, 60 grooves, lacquered. | 8 | 0.95 | 0.60 | estimate: a little over turned aluminium |  |
| P-27 | Knob's bearing, whose rim is the thin ring of light | Milky polycarbonate. Moulded. | 8 | 0.10 | 0.05 | estimate: a small moulding |  |
| P-28 | Snap washer | Acetal. Moulded. | 8 | 0.02 | 0.01 | estimate: a small moulding |  |
| P-29 | Ring magnet, 7 × 4 × 2 mm | Ferrite. | 8 | 0.08 | 0.05 | estimate: bought |  |
| P-30 | Click dome, 4 mm | 304 stainless steel. | 8 | 0.05 | 0.03 | estimate: bought |  |

### Wheel

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-31 | Clear wheel, gold lines printed under it | Clear acrylic. Moulded, printed. | 1 | 0.90 | 0.46 | estimate: a clear moulding and a print |  |
| P-32 | Hub | Lead-free brass C69300. Turned. | 1 | 0.35 | 0.20 | estimate: a small turned part |  |
| P-33 | Bearing | Oil-filled acetal. Moulded. | 1 | 0.06 | 0.03 | estimate: a small moulding |  |
| P-34 | Wave washer and clip | Spring steel. | 1 | 0.08 | 0.05 | estimate: bought |  |
| P-35 | Magnet | Neodymium. | 1 | 0.06 | 0.04 | estimate: bought |  |
| P-36 | Smoked deck round the wheel, gold lines printed on it | Smoked acrylic. Moulded, printed. | 1 | 0.35 | 0.18 | estimate: a moulding and a print |  |
| P-37 | Tapper, 8 mm, the kind in phones | LEADER LD0832AA-0099F, LCSC C2682305. | 1 | 0.6533 | 0.6533 | read at 1,000 and more, 671 in stock | any 8 × 3.2 mm linear motor for 1.8 V |

### Screen

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-38 | Screen panel | Orient Display AFY240320B0-2.4. | 1 | 8.61 | 6.50 | estimate: a distributor's price at 1,000, and a guess at 10,000 | any 2.4-inch panel with a picture of the same size, dimmer |
| P-39 | Coat against reflections, on the face over it |  | 1 | 0.50 | 0.35 | estimate: by area |  |

### Processor, memory and storage

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-40 | Processor | Rockchip RK3566, LCSC C2943786. | 1 | 9.09 | 9.09 | read at 102 and more, 1,260 in stock | none with the same legs. RK3576 is the next chip up |
| P-41 | Memory, 1 GB LPDDR4 | SAMSUNG K4F8E3S4HD-MGCL, LCSC C2920231. | 1 | 27.17 | 27.17 | read at 30 and more, 456 in stock | Micron MT53E256M32D1KS-046, same footprint. A 512 MB chip also fits it |
| P-42 | Storage, 8 GB eMMC | SAMSUNG KLM8G1GETF-B041, LCSC C499918. | 1 | 14.04 | 14.04 | read at 112 and more, 208 in stock | any 153-ball eMMC of 8 GB or more |
| P-43 | Crystal, 24 MHz | YXC Crystal Oscillators X322524MOB4SI, LCSC C70590. The main processor's clock. | 1 | 0.0565 | 0.0468 | read at 500 and more, at 6,000 and more for 10,000 instruments, 134,860 in stock | any 24 MHz crystal of the same size and load |
| P-44 | Crystal, 32.768 kHz | EPSON Q13FC13500004, LCSC C32346. Keeps time while asleep. | 1 | 0.0812 | 0.0744 | read at 500 and more, at 6,000 and more for 10,000 instruments, 270,985 in stock |  |
| P-45 | Supply for the processor's cores | Silergy SYR827PKC, LCSC C111839. | 1 | 0.2342 | 0.2342 | read at 1,000 and more, 3,237 in stock | TCS TCS4525, driven by the same Linux driver |
| P-46 | Heat pad to the metal floor | Silicone, 0.5 mm. | 1 | 0.10 | 0.06 | estimate: die-cut |  |

### Power

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-47 | Power chip | Rockchip RK817-5, LCSC C5179490. | 1 | 1.57 | 1.54 | read at 1,000 and more, at 4,000 and more for 10,000 instruments, 130 in stock | none, because it belongs with the processor |
| P-48 | Boost supply | XI'AN Aerosemi Tech MT3608, LCSC C84817. | 3 | 0.0466 | 0.0466 | read at 300 and more, 136,820 in stock | many makers sell the same type |
| P-49 | Quiet plus and minus 5 V for the sound | TI TPS65133DPDR, LCSC C134100. | 1 | 0.6019 | 0.6019 | read at 1,000 and more, 7,142 in stock | two small supplies in its place |
| P-50 | Rest of the 48 V supply: coil, doubler, filter, matched resistors |  | 1 | 0.55 | 0.40 | estimate: by its parts |  |
| P-51 | Battery pack, with its shipping reports | Two cells of size 6240110, lithium polymer, 3.7 V. Safety board, heat sensor and plug. Film round the cells' edges and the board. Joined and fitted by a pack house. | 1 | 15.00 | 11.00 | estimate: a pack house must quote |  |
| P-52 | Battery's steel tin: tray, lid, label, foam, the clip over its lead | 304 stainless steel, 0.4 and 0.3 mm. Polyimide film. Soft polyurethane foam. Acetal, black. Laser-cut and bent, or stamped. | 1 | 1.15 | 0.63 | estimate: small sheet-metal parts |  |

### Sound

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-53 | Main sound converter, two in and four out | TI TLV320AIC3204IRHBR, LCSC C24109. | 1 | 1.10 | 1.10 | read at 1,000 and more, 45 in stock | TI TLV320AIC3254, same legs |
| P-54 | Quiet op-amp: microphone and guitar | TI OPA1678IDR, LCSC C192421. | 1 | 0.6453 | 0.6453 | read at 1,000 and more, 140 in stock | TI OPA1642 |
| P-55 | Quiet transistor for the microphone | Nexperia BC807-40,215, LCSC C57316. | 2 | 0.0143 | 0.0117 | read at 600 and more, at 9,000 and more for 10,000 instruments, 102,540 in stock | onsemi BC807-40LT1G (C82369) |
| P-56 | Output driver: left and right, balanced | TI NE5532DR, LCSC C7426. | 2 | 0.0622 | 0.0568 | read at 500 and more, at 5,000 and more for 10,000 instruments, 83,390 in stock | many makers sell the same type |
| P-57 | Headphone driver | Nisshinbo NJM4556AM-TE1, LCSC C3018893. Nearly twice as loud as the power chip alone. | 1 | 0.1527 | 0.1324 | read at 500 and more, at 4,000 and more for 10,000 instruments, 3,145 in stock | any op-amp of the same type that gives 70 mA |
| P-58 | Buffer for the second channel of a stereo line | ST TL072CDT, LCSC C6961. | 1 | 0.0981 | 0.083 | read at 500 and more, at 5,000 and more for 10,000 instruments, 281,220 in stock | many makers sell the same type |

### Sockets

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-59 | Microphone socket, XLR and 6.35 mm in one, held by a spring | Neutrik NCJ6FA-V-0. | 1 | 1.91 | 1.91 | estimate: as its lying twin with a latch, read at 1,000 and more (LCSC C368458) | REAN RCJ6FA-V-0 |
| P-60 | 6.35 mm socket, metal nose and nut | Neutrik NMJ6HCD2, LCSC C368502. | 4 | 1.76 | 1.76 | read at 1,000 and more, 726 in stock | REAN's like one |
| P-61 | 3.5 mm socket, lying flat | XKB Connection PJ-325C5-B, LCSC C2884945. | 3 | 0.2063 | 0.1956 | read at 2,500 and more, at 5,000 and more for 10,000 instruments, 780 in stock | the same socket in another colour (C692438), 14,465 in stock |
| P-62 | USB-C socket | Korean Hroparts Elec TYPE-C-31-M-12, LCSC C165948. | 1 | 0.1051 | 0.0975 | read at 1,000 and more, at 5,000 and more for 10,000 instruments, 167,140 in stock | many makers sell the same footprint |
| P-63 | USB-C chip: settles who feeds whom | Onsemi FUSB302BMPX, LCSC C132291. Lets it charge and feed a stick or a keyboard at once, through a hub. | 1 | 0.3878 | 0.3878 | read at 1,000 and more, 42,338 in stock | WUSB3801Q (C2931342), plainer: it can only charge or feed, one at a time |
| P-64 | Guard against static on USB | ST USBLC6-2SC6, LCSC C7519. | 1 | 0.0964 | 0.0897 | read at 500 and more, at 6,000 and more for 10,000 instruments, 31,915 in stock | many makers sell the same type |
| P-65 | MIDI input isolator | Onsemi H11L1SR2M, LCSC C20082. | 1 | 0.2993 | 0.2993 | read at 1,000 and more, 17,726 in stock | 6N138 class |
| P-66 | 48 V switch | Hanxia HX SK12D07VG4, LCSC C5149833. | 1 | 0.0237 | 0.018 | read at 600 and more, at 10,000 and more for 10,000 instruments, 3,600 in stock | many makers sell the SK12D07 |
| P-67 | Switch behind the power key | SHOU HAN TS665ZJ, LCSC C557599. | 1 | 0.0227 | 0.0182 | read at 1,000 and more, at 10,000 and more for 10,000 instruments, 84,040 in stock | many makers sell the same type |
| P-68 | Power key and its light | Milky polycarbonate. Moulded. | 1 | 0.20 | 0.12 | estimate: a small moulding and a light |  |

### Boards and cables

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-69 | Main board | 6 layers, 220 × 38 mm and an ear. FR4, black, 1.2 mm. Made by a board house. | 1 | 7.50 | 4.90 | estimate: by area |  |
| P-70 | Light board | 4 layers, 251.2 × 45.4 mm. FR4, black, 1.6 mm. Made by a board house. | 1 | 3.20 | 2.20 | estimate: by area |  |
| P-71 | Front key board | 4 layers, 251.2 × 46.8 mm. FR4, black, 1.2 mm. Made by a board house. | 1 | 3.30 | 2.20 | estimate: by area |  |
| P-72 | Back key board | 4 layers, 251.2 × 39.4 mm. FR4, black, 1.2 mm. Made by a board house. | 1 | 2.80 | 1.90 | estimate: by area |  |
| P-73 | Microphone socket's own little board, with its pins | FR4, black, 1.2 mm. Made by a board house, in one panel with the main board. | 1 | 0.40 | 0.25 | estimate: a corner of the main board's panel, and a row of pins |  |
| P-74 | Small parts: resistors, capacitors, coils, diodes |  | 1 | 3.08 | 2.08 | estimate: about 410 of them |  |
| P-75 | Soldering the main board and the sockets |  | 1 | 6.60 | 4.40 | estimate: by joints, with X-ray under the processor |  |
| P-76 | Soldering the boards of keys and lights, about 1,890 joints |  | 1 | 3.78 | 2.78 | estimate: 0.2 and 0.147 of a cent a joint |  |
| P-77 | Plug for a flat cable | XUNPU FPC-05F-20PH20, LCSC C2856803. | 8 | 0.0562 | 0.0554 | read at 4,000 and more, at 10,000 and more for 10,000 instruments, 65,570 in stock | many makers sell the same type |
| P-78 | Plug for the screen's own ribbon, 24 ways | XUNPU FPC-05F-24PH20, LCSC C2856805. | 1 | 0.0692 | 0.0538 | read at 500 and more, at 4,000 and more for 10,000 instruments, 47,780 in stock | many makers sell the same type |
| P-79 | Flat cable | 20 ways, 36, 36, 42 and 50 mm long. Polyester and copper. | 4 | 0.15 | 0.09 | estimate: bought, cut to length |  |

### Body

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-80 | Body: one extrusion, cut, back wall and floor machined | 6063-T5 aluminium, about 350 g. Extruded, sawn, milled, anodised black. | 1 | 8.50 | 6.50 | estimate: metal by weight, and machining only on the back wall and floor |  |
| P-81 | Hood face: gold and black printed on its back | Extruded acrylic, clear, dark tint, 3 mm. Laser-cut, printed. | 1 | 3.00 | 1.80 | estimate: about 40 g of sheet |  |
| P-82 | Soft strip under the hood's metal lips | Polyurethane foam, self-adhesive. | 2 | 0.05 | 0.03 | estimate: bought |  |
| P-83 | End, left and right | Cast acrylic, fluorescent orange, 5 mm. Laser-cut, drilled, edges rounded. | 2 | 0.75 | 0.55 | estimate: by area |  |
| P-84 | Words marked by laser: back wall, top edge and front lip |  | 1 | 0.35 | 0.18 | estimate: by time |  |
| P-85 | End screw, M3 × 12, thread-forming | Steel, black. | 8 | 0.03 | 0.02 | estimate: bought |  |
| P-86 | Small screw: main board, microphone socket | Steel, black. | 5 | 0.02 | 0.012 | estimate: bought |  |
| P-87 | Foot strip, 240 × 6 × 2.5 mm | Silicone, self-adhesive. | 3 | 0.12 | 0.07 | estimate: bought |  |

### Building, packing and shipping

|  | Part | What exactly | No. | At 1,000 | At 10,000 | Price | If it runs out |
|---|---|---|---|---|---|---|---|
| P-88 | Putting the key trays together |  | 40 | 0.04 | 0.022 | estimate: by hand, in a jig. Each key gets its switch, its magnet and its line of light |  |
| P-89 | Final assembly and test |  | 1 | 8.00 | 6.00 | estimate: by hand, about 70 minutes at 1,000 |  |
| P-90 | Printed box, insert, cable, card |  | 1 | 6.50 | 3.50 | estimate: bought |  |
| P-91 | Sea freight to the United States |  | 1 | 3.00 | 0.50 | estimate: by volume |  |
