# Groovebox and performance interfaces, and menu diving

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of six run together. Read pages, manuals, datasheets and patents. Kept as the report was handed back, less local file paths, with its punctuation and a few words tidied on 2026-12-26. Check a figure at its source before relying on it.*

---

REPORT: Groovebox and performance interfaces, and menu diving

Tags: [page] = read on the fetched page or manual. [search] = seen only in a search summary. [mine] = my own inference. [memory] = unverified recall.

## 1. Roland MC-707 / MC-101 (owner's manuals and the 707 Reference Manual, all read as PDF text)
Sources: static.roland.com/assets/media/pdf/MC-707_eng02_W.pdf, MC-101_eng02_W.pdf, MC-707_Reference_eng02_W.pdf

**MC-707 top level [page]**
- Each of the 8 tracks has a strip: a Level fader. FILTER, MOD and FX knobs ("adjust the assigned parameters"). A SEL button. And 4 playback-position LEDs ("One indicator means 25%").
- 16 pads and 16 step buttons.
- PAD MODE buttons: MUTE, CLIP, NOTE, CHORD, SCATTER.
- SCENE 1–4. SHIFT gives scenes 5–8. A long press stores a scene.
- MEASURE < >, with 4 measure LEDs.
- Master FX: REVERB, DELAY and MULTI buttons, plus FX PRM and FX DEPTH knobs.
- Screen, C1–C4 knobs, VALUE dial, cursor keys.
- Size 425 x 263 x 58 mm, 2.1 kg.

**MC-707: what needs SHIFT or a screen [page]**
- Track settings: SHIFT+SEL.
- Clip length: SHIFT+MEASURE opens a screen.
- Looper recording: SHIFT+INPUT to "specify the recording source and recording time", then CLIP mode, REC, and an empty pad.
- Also: SHIFT+SOUND for sound settings, SHIFT+CLIP for clip settings, SHIFT+FUNC to save, SHIFT+KNOB ASSIGN for utility, SHIFT+REVERB/DELAY/MULTI to edit master FX, SHIFT+MUTE for CUE (headphone) mode, SHIFT+ENTER for tap tempo.

**MC-707 MUTE mode [page]**
- Pads 1–8 "reserve play/stop independently for each track… Play and stop occur at the timing of the master clock."
- Pads 9–16: "The track is muted. Press the pad once again to unmute."
- The manual does not say that mute waits for the bar [mine].
- Drum-voice mute: hold SEL of a drum track and press a pad.

**MC-707 clips and loop length [page]**
- 8 tracks of type Tone, Drum or Looper. 16 clips per track.
- STEP LEN is 1–128 and SCALE is 1/8, 1/16, 1/32 or triplets. So at 1/16 a clip tops out at 8 bars, and 16 bars needs 1/8 resolution [mine: 128/16].
- Looper samples run from 1 to 60 seconds [page].

MC-707 Scatter [page]: "exchanging individual steps within the loop playback and also by… changing the playback direction or gate length". Effects are set per pad and played from the pads, or held on the SCATTER button.

**MC-101 [page]**
- 4 tracks, TRACK SEL 1–4, one Level fader per track.
- The four C1–C4 knobs are reassigned by SOUND, FILTER, MOD and FX buttons to "track 1–4". This is a bank switch with no knobs per track.
- Pad modes CLIP, SEQ, NOTE, SCATTER. Size 174 x 133 x 58 mm.

**Verdicts**
- MusicRadar [page], musicradar.com/reviews/roland-mc-707. Pros: "Very well thought-out workflow". Cons: "Lots of menu-diving", "Roland have crammed a lot of under-the-hood parameters into a relatively small display… a fair amount of shift-pressing and scrolling through sub-menus". Looper tracks are "the least developed element".
- Recordcase and Gemtracks reviews [search]: praise clip workflow and direct mixer access. Deep synthesis, sampling and arrangement need the small screen plus button combinations.
- No forum thread naming specific menu-dive tasks was found. The tasks the manual sends to a screen are above [mine].

## 2. Ableton Push 3 and Move (manuals at ableton.com/en/push/manual and /en/move/manual, read in two parts each)

**Push 3: Mix mode [page]**
- "Each press of the Mix button toggles between Global Mix Mode and Track Mix Mode."
- Global: "the encoders adjust track volumes, pans, or send levels for the eight visible tracks".
- Track: volume, pan and sends of the selected track.

**Push 3: Device and Clip [page]**
- Device: parameter tabs come from display buttons, and Racks have banks.
- Clip View: encoder 1 zooms. Loop position and length are set from display buttons.
- "if you see a parameter or option in the display, the encoder above it will affect it."
- Push itself has 8 touch-sensitive encoders plus Volume and Swing/Tempo encoders [memory: counts]. The manual mentions tapping Volume or Swing/Tempo to see their mode [page].

**Push 3: tracks, mute and launching [page]**
- A lower display button selects a track.
- Mute: pressing Mute mutes the selected track. Hold Mute + another track's display button mutes that one. Solo works the same way.
- "Hold the Lock button, then press Stop Clip, Mute, or Solo" latches that action onto the display buttons.
- In Session Pad Mode, arming is by double-tap or Record+display button. MIDI tracks arm on selection in Note mode.
- Capture: "press the Capture button to save the notes you've just played on an armed track."
- Launch quantisation is called "global" in the manual. No detail was found.

Push 3 standalone gripes (Tape Op) [search]: early freezes, no third-party plug-ins, about 2 h battery, and not the full desktop Live.

**Move [page]**
- 32 velocity- and pressure-sensitive pads.
- "9 high-resolution, touch-sensitive encoders".
- "When you touch an encoder, its corresponding parameter is shown on the display."
- A "1.3" white OLED display (128×64)".
- 4 tracks.
- Mute: hold Mute and press a track button. Solo: Shift+Mute+track.
- Track volume: hold the track button and turn the Volume encoder ("shows the track volume in dB").
- Clips launched while running start "at the next bar". Loop length is up to 16 bars, shown on the step buttons.

## 3. Telepathic Orchid
The full manual URL redirected to a 404, and the encoder article returned 403. What follows is from telepathicinstruments.com/pages/how-to-orchid [page] plus search summaries.
- 9 encoders, 8 chord buttons ("4 Chord Types and 4 Extensions"), 12 keys.
- Sound: "cycle through [70 presets] using the first encoder" [page].
- BPM: "Pressing and turning… a variety of beats" [page].
- Bass: "Press the bass encoder to turn it on" [page].
- Voicing: "Spin the voicing dial to walk up and down the octave" [page].
- Key: press to turn on, turn to pick the key, or long-press then a key for quick select [search].
- Loop: push or turn to enter, turn to pick 1, 2, 4, 8 or 16 bars, overdub [search].
- Performance: press, turn to choose arp/strum/etc., turn again for its parameter [search].
- Options dial: a menu [search].
- Encoders work "in four different ways" [search]. The two remaining encoder names were not found.
- Owner wishes:
  - No MIDI clock "as of… v3.21" [search].
  - Help pages conflict on whether loops and sounds can be saved [search].

## 4. Other devices

| Device | Knobs / faders / pads | Screen | Modifier scheme | Source |
|---|---|---|---|---|
| Circuit Tracks | 8 endless macros, each with an RGB LED. 32 velocity pads. Master volume knob | none | Shift + button gives "secondary views" | [page], fullcompass PDF |
| OP-Z | 4 knobs ×4 colour pages | none (app) | track key + knobs | [memory] |
| EP-133 | 3 controls in the guide index (x knob, y knob, fader), 12 pads | segment LCD | shift. Groups A–D | [page index only]. The rest [memory] |
| Deluge | 2 gold knobs, 128 grid pads, 2 clickable encoders | 4-digit numeric, OLED in later units | shift + hotkey grid of 128 labels | [page] critique |
| Digitakt | 8 data knobs + level. 16 trigs | small OLED | parameter pages, hold-trig + turn ("p-lock") | [memory] |
| Model:Samples / Cycles | knob per function, 6 tracks | small OLED | shift | [memory] |
| Polyend Play, M8, SP-404MKII, J-6, E-4, Blackbox, MPC One/Force, Maschine+ | not researched | - | - | - |

Circuit Tracks details [page]:
- Macros: "The rotary controls are 'endless'; the LEDs therefore provide an indication of the parameter value, with the LEDs' brightness indicating the current value".
- Mixer View: "the Macros control volume level of each track… Macro LEDs light in the corresponding track colour, and dim as the track level is reduced."
- Mutes are on pads: "The illuminated pads on Row 1 are Mute buttons for each track… illumination dims to indicate a Mute state."
- Macro names are printed below the knobs, but "the effects of the Macros will vary… with different Patches".

Deluge critique [page], people.cs.gmu.edu/~sean/projects/synth/deluge.html:
- "a myriad of crazy, unmarked Konami-Code combinations".
- "128 hotkeys… in a microscopic font".
- "completely different procedures to do nearly the same thing depending on what mode you're in".
- "It's just a four-digit numeric display".
- His principles: "Interfaces should be consistent across modes", "All operations should be possible to do without memorization", "Support for rare tasks must not make common tasks hard to do."
- Owners on forums [search]: "Once I learned the shortcuts on the front panel… there really weren't any menus". One printed the shortcuts onto their unit.

## 5. Patterns and human factors
- Sellen, Kurtenbach & Buxton 1992, HCI 7(2), at billbuxton.com/ModeErrors.html [page]:
  - "user-maintained mode states prevent mode errors more effectively than system-maintained mode states."
  - A sustained (held) pedal gave fewer mode errors than a keyboard or a latching pedal (p<.0001) and was faster.
  - But synchronisation errors were 18 with the sustained pedal against 2 with the latching one.
  - Kinesthetic feedback beat visual feedback.
- Established hold-to-target examples: Push "Hold Mute while pressing…". Move hold track + Volume encoder. MC-707 hold SEL + pad. Push hold Note/Session for a momentary view (see the earlier file).
- Touch-to-name: Move and Push show the parameter name when an encoder is touched [page].
- Fixed macro names across engines: Circuit prints them, but the effect varies by patch [page].

## 6. Faders vs knobs vs strips vs touchscreen
- MC-707 gives real faders plus 3 knobs per track, and reviewers single out mixer access as a strength [page/search]. MC-101 shrinks the same layout to 4 faders and 4 shared knobs [page].
- Circuit and Move do mixing with endless encoders, plus pads or held buttons for mute [page].
- Durability [search only]:
  - EP-133 units "arrived with broken faders… packaging and transport" (Elektronauts).
  - MPC2000XL: "this damn little fader breaks ALL the time".
  - An Octatrack fader replacement thread.
  - Zoom L-12 faders failing after transport.
- No performer-preference evidence comparing cut, fade and sweep by control type was found.

## Not found
- Orchid full manual: 404 after a redirect.
- Orchid encoder article: 403 refused. Not worked around.
- EP-133 fader page: 404.
- No forum threads naming specific MC-707 menu-dive tasks.
- No Push 3 launch-quantisation text, no encoder count from the manual, and no Move dimensions.
- Polyend Play, M8, SP-404MKII, J-6, E-4, Blackbox, MPC One/Force and Maschine+ were not researched (budget).
- No touch strip or touchscreen comparisons and no published fader-vs-knob performance studies.

## Strongest evidence against the working assumption
1. Menu diving on the MC-707 is not in mixing. It already has a fader and three knobs per track. Its menu diving is in sound editing, clip length, looper setup (source and time) and saving [page]. Eight track encoders do not address where the owner's complaint actually comes from [mine].
2. Tap-to-mute on the level knob fuses two actions. Every device read puts mute on a separate pad or button (Circuit row 1, MC-707 pads 9–16) or a held Mute button (Push, Move) [page]. A press on a knob risks nudging the level [mine].
3. Endless encoders show level only through light. Circuit's brightness and the 707's 4-LED position bars show state, but nothing gives a glance or feel of absolute level the way a fader cap does [page/mine]. Faders, though, have shipping-breakage reports [search].
4. "Hold one track knob" fits Sellen's held-mode advantage [page], with a caveat. It needs a free hand while both hands are on the keys, and held modes produced more timing (synchronisation) errors [page].
5. The Deluge shows how small a display can get before it hurts. Its 4-digit numeric display drew harsh criticism, while Move's 128×64 OLED names the touched parameter [page]. A display that only names things depends on the knobs themselves showing values [mine].
6. Next-bar mute is not standard behaviour. In what was read, only clip play/stop and launch are quantised (MC-707 "timing of the master clock", Move "next bar"). Mutes are described as immediate [page].

No memory facts were used.