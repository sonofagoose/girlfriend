# The Orchid's key, chord and voicing controls

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of five run together. Each finding gives the claim, the evidence as read, its source and how sure the agent was. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---


## Summary

Source: the official Orchid Operation Manual v4.0.1 (Nov 2026) and v3.1 (May 2025), read from third-party Scribd copies. The maker's support site refuses automated reading (403), so its articles appear here only as search-engine excerpts, marked inferred. Setting the key: a tap on the Key encoder turns Key Mode on or off (an LED lights and the key name shows top-left of the OLED). Turning it picks a key from a list of major and minor keys only. Newer shortcut: long-press Key until "select a key" and a keyboard show on screen, then press the root. For minor, hold the Min chord button while pressing the root. Press-and-turn Key transposes in semitones. Key Mode gives every key a diatonic chord and snaps out-of-key notes (C# in C plays Csus). Extension buttons work without a chord-type button, and holding a chord-type button overrides Key Mode. The Chord Voicing dial is a pushable rotary encoder. Turning up moves the lowest note up an octave and turning down moves the top note down, "one note at a time". The maker says this covers a whole piano's range. Clicks or detents are implied but not stated. A press toggles single notes between Split and Full-octave. It is meant to be spun while playing (a 2025 firmware fixed fast spins). There is no Shift button. The holds are long-presses, press-and-turn, and the Bass Voicing dial held as a modifier (with Loop: hard stop; with BPM: Drum Mode). The screen is a small OLED with no touch, run from the encoders. Reviewers call it too dim, and it has no brightness control.

## Findings

1. **In the current manual (v4.0.1, Nov 2026), a single tap (short press) on the Key encoder turns Key Mode on or off, and turning the Key encoder chooses the key. When Key Mode is on, an LED by the Key knob lights and the key name shows on the screen.** (read; question 1)  
   Evidence: 9.1: "Press the Key Dial to enable or disable Key Mode. • Turn the Key Dial to select your desired key. Note: when Key Mode is enabled, your selected key will display on the screen, and an LED light will show next to the Key Knob." (third-party copy of the official manual, headed 'Version 4.0.1 | November 2026')  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

2. **Quick Key Select gesture (current firmware): long-press the Key encoder until the screen shows 'select a key' and a keyboard, then tap the root note on the 12-key keyboard. That both sets the key and turns Key Mode on (major). For a minor key, hold the Min chord-type button (left-hand top row) while pressing the root note.** (read; question 1)  
   Evidence: 9.2 Quick Key Select: "Long press the Key Dial until “select a key” and keyboard appears on the display. • Press the root note of the desired key on the keyboard to switch on Key Mode in that key. • For a minor key, hold the minor Chord Type button then press the keyboard note."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

3. **The maker's product page lists quick key selection as a new feature of the latest batch. Future Music dates the same batch of features (saved loops, extra chord combinations, voicing-split display) to firmware v3.84 of 20 Feb 2026, so quick select probably arrived then.** (inferred; question 1)  
   Evidence: FAQ 'What’s New for this Crop of Orchids?': "Key Mode. Long press Key dial and then press a keyboard key for quick Key selection." Future Music: "v3.84 on February 20, 2026, which finally introduced loop saving and loading alongside additional chord combinations... and a visual indicator showing where a voicing splits."  
   Source: https://telepathicinstruments.com/products/orchid-orc-1

4. **The maker's Key Mode support article gives the minor example as Min + C after the long-press: Min is held as a modifier together with the root key.** (inferred; question 1)  
   Evidence: Search-engine excerpt (page itself refused automated reading): "Long press the Key Dial, then press Min + C to set the key to C minor"  
   Source: https://support.telepathicinstruments.com/hc/en-us/articles/15280829123087-How-to-Use-Key-Mode-for-Easy-Chord-Progressions

5. **Older gesture (manual v3.1, May 2025): turn Key to browse keys, push once to lock the key in (Key Mode on), push again to turn Key Mode off. There was no quick-select long-press then.** (read; question 1)  
   Evidence: "Turn the Key Dial to browse through available keys, including sharps and flats. • Push the Key Dial once to lock in your selected key. • Push the Key Dial again to turn off Key Mode." (copy of 'Orchid Operation Manual Version 3.1 | May 2025')  
   Source: https://www.scribd.com/document/1014635219/Orchid-manual

6. **The list reached by turning Key includes minor keys as separate entries (e.g. Bm). Major and minor are the only scales.** (inferred; question 1)  
   Evidence: Search-engine excerpt: "If you select Bm, all the keys on the keyboard will generate chords that are in the key of B minor." Future Music (https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/): "Key Mode offers major and minor and nothing else."  
   Source: https://support.telepathicinstruments.com/hc/en-us/articles/16644887663631-How-to-use-Key-Mode-on-Orchid

7. **Press-and-turn on the Key encoder transposes the whole output by semitones. Transposition resets at power-off and shows in the screen's top-right corner, while the key shows top-left.** (read; question 1)  
   Evidence: "Press and turn the Key Dial to transpose the entire output of Orchid by a semi-tone at a time... Transposition returns to zero when Orchid is switched off." 9.5: "selected key will be displayed in the top-left corner... transposition amount is shown in the top-right corner."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

8. **No source found gives the order of keys on the Key encoder list (e.g. chromatic, or major and minor interleaved).** (inferred; question 1)  
   Evidence: Manual says only "Turn the Key Dial to select your desired key"; v3.1 adds "including sharps and flats".  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

9. **Key Mode makes every key of the one-octave keyboard play a chord in the selected key, so no chord-type button is needed.** (read; question 2)  
   Evidence: "With Key Mode activated, any note you play on the keyboard will automatically generate a chord that fits within that key." FAQ: "Can I play a chord without using the Chord Type buttons? A: Yes, by pressing the Key Knob. When the Key LED is on, single-finger chords play in the selected key."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

10. **Out-of-key keys are snapped to a nearby in-scale chord rather than muted (C# in C major plays Csus). Holding a chord-type button temporarily overrides Key Mode for out-of-key chords.** (read; question 2)  
   Evidence: "If you play an out of key note while in Key Mode, Orchid will intelligently shift the note to the nearest note within the scale... if you press C# while in the key of C, Orchid will play a Csus. • You can override key mode temporarily by playing chords as usual using the Chord Type buttons."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

11. **Chords are diatonic (e.g. D in C major gives D minor). Extension buttons (6, m7, M7, 9) add notes to the automatic Key Mode chords without a chord-type button. Outside Key Mode, extensions need a chord type.** (inferred; question 2)  
   Evidence: Search-engine excerpts: "Chord Extensions will add notes when chords are played – either when you are using the top row of Chord Type buttons, or when you are playing the keyboard in Key mode."; Key Mode article: in C Major "pressing the D key will play a D Minor chord". Manual FAQ: "When Key Mode is OFF, you must press a Chord Type Button... then use extensions".  
   Source: https://support.telepathicinstruments.com/hc/en-us/articles/16576229505167-Chord-Extensions-Explained

12. **The maker's own hover text describes Key as producing diatonic chords from the chosen note.** (read; question 2)  
   Evidence: Feature tooltip 'Key': "Automatically generates diatonic chords in the selected key signature based on your chosen note."  
   Source: https://telepathicinstruments.com/pages/how-to-orchid

13. **Firmware v3.32 (July 2025) changed how m7/M7 extensions behave in Key Mode. The release notes are reposted on the Elektronauts forum.** (read; question 2)  
   Evidence: "In-Key Mode 7th Chord Fix: Improved note selection and chord naming when adding m7 and M7 extensions while in Key Mode."  
   Source: https://www.elektronauts.com/t/telepathic-instruments-orchid/224087/168

14. **What a turn does: turning up moves the chord's lowest note up an octave and turning down moves the highest note down an octave. The result is a running series of inversions ('one note at a time') while the chord keeps its function.** (read; question 3)  
   Evidence: 5.5: "move fluidly up and down the keyboard, one note at a time, causing a continuous cascade of chord voicing inversions... • Turning up moves the lowest note up an octave. • Turning down moves the highest note down an octave."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

15. **Per the support article, inversions are reached in clicks, but the number of clicks between inversions depends on how many notes are in the chord, and the starting voicing is not always root position.** (inferred; question 3)  
   Evidence: Search-engine excerpt: "The Voicing Dial cycles through these inversions. However, the starting point isn't always the root note and the number of "clicks" between each inversion changes depending on how many notes are in the chord."  
   Source: https://support.telepathicinstruments.com/hc/en-us/articles/15292199149839-Voicing-Engine-and-Inversions

16. **My reading: one click moves a one-octave voicing window (equally, the split point on the keyboard) up or down by one semitone or key. The chord re-inverts only when a chord tone crosses the window edge, so not every click changes the chord. Chords always stay inside one octave.** (inferred; question 3)  
   Evidence: Future Music spec list: "Chords auto-inverted to stay within one octave, with no option to widen or disable". Manual 14.2.3: single notes "change octaves exactly where the split in the Voicing Dial is set".  
   Source: https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/

17. **Range: the maker says the voicing encoder spreads chords over a whole piano's range instead of only the 12 keys. No numeric limit is published.** (read; question 3)  
   Evidence: Launch press release (25 Nov 2024): "using a rotary encoder to re-pitch and re-position chords. This process effectively expands the potential of the chords to an entire piano’s key set, not just the 12 keys found on the unit."  
   Source: https://www.musicconnection.com/telepathic-instruments-co-founded-by-kevin-parker-tame-impala-friends-introduces-orchid-a-digital-synthesizer-made-for-chords/

18. **Detents: the voicing dials are endless rotary encoders, and sources speak of 'clicks' and 'stepped' encoders, so they are very likely detented. The manual never says so outright for the voicing dials. Two reviews criticise how the encoders feel.** (inferred; question 3)  
   Evidence: SOS: "every stepped endless rotary encoder can be push‑clicked in order to access another function or change an option." MusicRadar spec: "Voicing Dials: Encoder for instant chord inversions"; MusicRadar: "the encoders feel a little flimsy"; Future Music: "The encoders wobble".  
   Source: https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid

19. **Pressing the Chord Voicing dial switches single-note playing between Split mode, where keys above the voicing split sound an octave up (so spinning lets you play beyond one octave), and Full-octave mode, where the keyboard stays in one octave and the dial jumps it a full octave at a time.** (read; question 3)  
   Evidence: 5.5: "Press the Chord Voicing dial once to switch between Split and Octave mode." 14.2.3: "Split means that the notes on the keyboard change octaves exactly where the split in the Voicing Dial is set... Full octave means... As you turn the Voicing Dial the keyboard moves up and down a full octave at once."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

20. **A reviewer confirms the press function. The v3.1 manual (May 2025) documents no press action on the voicing dial; Split/Full octave was only an Options setting then.** (inferred; question 3)  
   Evidence: SOS (Oct 2026): "Pressing this knob swaps single‑note playing between standard octave and split octaves, allowing you to play outside of a single octave when improvising a melody." v3.1 manual 5.5 lists only turning; 13.6 'Single Note Mode' in Options.  
   Source: https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid

21. **It is designed to be turned while playing. The manual calls for spinning it 'dexterously' during single-note passages, the maker's pages say 'spin', and the support article describes turning it while a chord is held.** (read; question 3)  
   Evidence: 14.2.3: "If you spin the Voicing Dial dexterously enough you can play passages well beyond a single octave." How-to page: "Spin the voicing dial to walk up and down the octave, visiting a lot of expensive feeling chords along the way."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

22. **Fast spinning is an intended use. Firmware v3.32 was mainly a fix for 'jumpy' voicing dials during fast spins.** (read; question 3)  
   Evidence: Reposted release notes: "The main focus of this release was tackling the jumpy, erratic behavior of the voicing dials. We’ve completely improved how the encoders are handled, especially when you spin them fast."  
   Source: https://www.elektronauts.com/t/telepathic-instruments-orchid/224087/168

23. **The screen shows where the voicing split sits (added early 2026). The split point appears on screen.** (read; question 3)  
   Evidence: "GUI updates. There's now a visual display showing exactly where your voicing split sits." Support excerpt: "Split mode places the octave jump at the point displayed on the screen."  
   Source: https://telepathicinstruments.com/products/orchid-orc-1

24. **There are two voicing dials: a larger Chord Voicing dial in the middle and a Bass Voicing dial below it. The bass one shifts the bass note's pitch register. Both are separate from the nine encoders.** (read; question 3)  
   Evidence: 2.1: "Nine endless rotary encoders along the front panel... A Chord Voicing Dial in the middle and a Bass Voicing Dial below it." 10.3: "Moving the voicing down results in lower, deeper bass notes." MusicTech: "The other, larger knob is for chord voicing".  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

25. **There is no dedicated Shift button. Controls are 9 push encoders (Sound, Perform, FX, Key, Bass, Loop, BPM, Options, Volume), 2 voicing dials, 8 chord buttons, 12 keys and power. Every combination is a long-press, a press-and-turn, a voicing dial held as a modifier, or a chord-button chord.** (inferred; question 4)  
   Evidence: Hover hotspots name Sound, Performance, FX, Key, Bass, Loop, BPM, Options, Volume, Chord Voicing, Bass Voicing, Chord Types, Chord Extensions, Keyboard; product page: "nine rotary encoders".  
   Source: https://telepathicinstruments.com/pages/how-to-orchid

26. **The general encoder grammar has four actions: press to toggle, turn to change, press-and-hold to open a menu or lock a setting, and press-and-turn for secondary settings.** (inferred; question 4)  
   Evidence: Search-engine summary of the article: encoders are used by "pressing to toggle something on or off, turning to change a setting, pressing and holding to reveal a menu or lock a setting, and pressing and turning together".  
   Source: https://support.telepathicinstruments.com/hc/en-us/articles/16646118124047-How-to-use-the-encoders-on-Orchid

27. **Key encoder: tap turns Key Mode on or off; turn selects the key; long-press then a key (+ Min held for minor) does Quick Key Select; press-and-turn transposes in semitones.** (read; question 4)  
   Evidence: 9.1–9.4 as quoted: "Long press the Key Dial until “select a key”..."; "Press and turn the Key Dial to transpose".  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

28. **Volume encoder: turn sets master volume (0–99); repeated presses cycle Volume, Treble, Bass, Beat and MIDI/USB volume; long-press opens the volume menu; press-and-turn (hold while turning) sets Bass volume. Its LED also flashes for low battery.** (read; question 4)  
   Evidence: 4.2: "Press the Volume Dial repeatedly to cycle through..."; "Long press the Volume Dial to access the volume menu"; "Press and turn the Volume Dial to quickly adjust Bass volume."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

29. **Options encoder: press opens the Options menu; holding it shows the battery meter. In v3.1 a push on Volume showed battery percentage instead.** (read; question 4)  
   Evidence: 4.2: "Quick Battery Check: Hold the Options Dial to see the battery meter." v3.1: "Quick Battery Check: Push the Volume Dial to see the battery percentage."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

30. **Sound encoder: turn changes the sound; press opens a sound list; long-press opens the Sound Save menu (Save, Save As, Delete user sound). In v3.1, press-and-turn on Sound jumped through sounds quickly.** (read; question 4)  
   Evidence: 5.1/8.4: "Press the Sound Dial to access a list of Sounds"; "Long press the Sound Dial to enter the Sound Save menu." v3.1: "Press and turn the Sound Dial to quickly move to a particular sound without scrolling".  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

31. **Perform and FX encoders: press opens the mode or effect list, turn adjusts; long-press locks the setting so it survives sound changes (an LED lights).** (read; question 4)  
   Evidence: 7.3: "Long-press the Perform Dial to lock the current performance settings. When performance lock is active, an LED beside the Perform Dial will illuminate." 8.3: "Long-press the FX Dial to lock the current FX settings."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

32. **Bass encoder: press toggles the bass engine, turn picks the bass sound, a one-second hold opens the bass-mode menu (With chords only, Unison, Bass single notes, Solo).** (read; question 4)  
   Evidence: 10.1–10.2: "Press the Bass Dial to toggle Bass Mode on/off"; "By holding down the Bass Dial for one second, you can access a menu to adjust the Bass mode behavior."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

33. **BPM encoder: turn sets tempo; press toggles metronome or starts/stops a Beat; press-and-turn sets metronome/Beat volume; long-press opens the Beats menu, including a Metronome submenu for time signature.** (read; question 4)  
   Evidence: 11.2/11.4: "Press and turn the BPM Dial to adjust the metronome volume"; "Long press the BPM Dial then select the Metronome submenu to choose a time signature"; "Long press the BPM Dial to access a menu of Beats."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

34. **Loop encoder: press or turn enters the Loop 'Waiting Room'; turn chooses Free or 1/2/4/8/16 bars; press records; during playback a menu offers Pause/Play, Clear, Overdub, Undo, Stop; long-press opens Save/Load/Delete loops (10 slots). The support site adds that a 2-second hold returns to the Loop menu, where Exit can be chosen.** (read; question 4)  
   Evidence: 12.7: "Long press the Loop Dial to access the Save Loop menu." Support excerpt (How to Exit Loop Mode): "Press and hold the Loop Dial for two seconds. This will take you back to the main Loop Menu, where you can select "Exit"."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

35. **Two-control combination: hold the Bass Voicing dial and press Loop to stop the loop at once and leave Loop Mode (a 'hard cut'; the unsaved loop is lost).** (read; question 4)  
   Evidence: 12.4: "Long press the Bass Voicing Dial and press the Loop Dial to instantly stop your Loop and leave Loop Mode." Product FAQ: "if you're mid-loop on a gig and need to get out fast, you can. A hard cut."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

36. **Two-control combination: hold the Bass Voicing dial and press BPM to turn Drum Mode on or off (chord-type buttons become drum pads). The maker's hover text describes it as pressing both dials together.** (read; question 4)  
   Evidence: 13: "To quickly switch Drum Mode on or off, hold the Bass Voicing Dial down and press the BPM Dial." How-to tooltip: "Enable left hand drums by pressing the bass voicing and bpm dials at the same time".  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

37. **A press on the Chord Voicing dial toggles single-note Split or Octave mode.** (read; question 4)  
   Evidence: "Press the Chord Voicing dial once to switch between Split and Octave mode."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

38. **Chord buttons: hold a chord type (Dim/Min/Maj/Sus) and any number of extensions (6/m7/M7/9) before the key. Extensions alone do nothing outside Key Mode. Three extensions are named 'JAZZ' and four 'WTF'.** (read; question 4)  
   Evidence: 5.2: "Hold a Chord Extension button, along with a Chord Type button, before pressing a note... Example: Hold Maj and M7 buttons, then press C to play a CMaj7 chord." "You can’t play Extensions by themselves."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

39. **Secret Chords (enable in Options; Simple only or all play styles): two chord-type buttons together, sometimes plus an extension. Dim+Sus = C5; Maj+Sus = C+; Min+Sus = Cm(add4); Min+Dim+6th = Cm(b6); Maj+Dim+6th = C(b6); Maj+Min+m7 = C7#9.** (read; question 4)  
   Evidence: 14.2.2 table: "Dim + Sus None C⁵ / Maj + Sus None C+ / Min + Sus None Cmᵃᵈᵈ⁴ / Min + Dim 6th / Maj + Dim 6th / Maj + Min Minor 7th C7#⁹"  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

40. **The Play Style setting changes the button-order rules. Simple: chord type must be held before the key, and the chord sustains while the key is held. Advanced: press a key for a single note, then add a chord type while holding it. Free: like Advanced, but chords can be switched or retriggered after releasing either.** (read; question 4)  
   Evidence: 14.2.1: "Simple – ...press and hold a Chord Type button before you press a key... Advanced – You can press a key to play a single note, and then press a Chord Type button while the key is still held..."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

41. **Power: hold 1 s to turn on; hold 10 s to hard-reboot. The support site also describes a recovery mode: hold Loop + BPM + Options while pressing power, then choose 'Exit to Boot' with the Bass encoder.** (read; question 4)  
   Evidence: "hold the power button for one second"; FAQ "Hold down the Power Button for 10 seconds." Recovery mode from a search-engine summary of https://support.telepathicinstruments.com/hc/en-us/articles/18226392469263-QR-Code-Showing-on-OLED-Display  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

42. **The screen is a small monochrome-style OLED ('high-contrast'). The maker publishes no size or resolution. The manual's chord-name system was designed to fit a very small screen.** (read; question 5)  
   Evidence: 2.1: "An OLED display"; 6.1 goals: "Efficiency: Needs to fit onto a tiny-ass screen." MusicRadar spec: "high-contrast OLED display".  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

43. **The View setting (Options > System > View) chooses what the screen shows while playing: React (oscilloscope), Chord (large chord name), Keyboard (one-octave diagram with held notes), Chord & Keyboard, Notes (name plus note list), Geek Out (keyboard, name and notes).** (read; question 5)  
   Evidence: 14.1.1: "React: Displays an oscilloscope... Chord: Displays only the current chord being played in large text... Geek Out: Displays maximum information, including the keyboard, chord name, and notes."  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

44. **Chord names use superscript extensions; three extensions show as 'JAZZ' and four as 'WTF'.** (read; question 5)  
   Evidence: 6.4: "Extensions are handled as little letters and numbers at the top right... anything that gets too busy (i.e. too many extensions) will turn into a JAZZ chord... Use WTF for four extensions". MusicTech: "complete with an onscreen ‘WTF’".  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

45. **Fixed status areas: key name top-left, transposition top-right, BPM value, 'Rec' while recording, and a Ring Progress Indicator around the screen edge showing loop position.** (read; question 5)  
   Evidence: 9.5 top-left/top-right; 11.1 "The current BPM value is displayed on the screen"; 12.3 "The display shows "Rec""; 12.6 "The Ring Progress Indicator around the edge of the display shows your current position in the loop".  
   Source: https://www.scribd.com/document/1093936077/Orchid-Manual-Telepathic-Instruments

46. **Other screens: the menus for every encoder (sound list, perform modes, FX list, loop menu, Options), the 'select a key' page with a keyboard, the drum being hit in Drum Mode, the voicing split position, battery and volume pages (a battery bar graphic since v3.32), USB prompts, and a QR code in some firmware/update states.** (read; question 5)  
   Evidence: Tooltip 'Display': "Shows menus and chords. Different chord display modes are available in Options." Manual 13: "The screen on your Orchid will show you which drum you are playing." v3.1 13.12: "A QR Code will appear—scan it".  
   Source: https://telepathicinstruments.com/pages/how-to-orchid

47. **The player does not touch the screen. All navigation runs through encoder turns and presses, nothing documents a touch screen, and a reviewer wishes a future model had 'perhaps touch-enabled' a bigger screen.** (inferred; question 5)  
   Evidence: SOS: "In a sequel I’d love to see... a bigger screen, perhaps touch‑enabled". Manual 1.3: "use the Options dial to scroll to and select “Enable USB Data”".  
   Source: https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid

48. **Readability is a common complaint: there is no brightness control and the screen is hard to read in sun or bright rooms. One review also reports visible jitter and squeezed long chord names. Owners ask for heavier fonts and clearer marking of black keys in the keyboard view.** (read; question 5)  
   Evidence: "described the OLED as “too dim to read comfortably in a bright room.”... “longer chord names get squeezed and stretched” to fit the fixed layout". SOS: "I then searched for a screen brightness control, but there isn’t one". Elektronauts post 298: "thickening up the font in the menus… making it really clear which black keys are in a chord".  
   Source: https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/

49. **Positive views of the screen: 'clean and readable but a bit dull'; showing the chord name helps learners; Attack calls the OLED gorgeous.** (read; question 5)  
   Evidence: "The OLED display is clean and readable but a bit dull"; "it’s fantastic to see the chord and key flash on the screen". Attack: "display the chord name on its (admittedly gorgeous OLED display)".  
   Source: https://magneticmag.com/2026/01/telepathic-instruments-orchid-review/

50. **Placement: the maker's hotspot map puts the display in the encoder row between the Key and Bass encoders, directly above the Chord Voicing dial (same horizontal position).** (inferred; question 5)  
   Evidence: Hotspot data in page source: Key x_position 28.5; Display x_position 37 (y 66); Bass x_position 51; Chord Voicing x_position 37 (y 32); Bass Voicing x 38.5 (y 16.5).  
   Source: https://telepathicinstruments.com/pages/how-to-orchid

51. **Attack Magazine treats the voicing dial as a while-playing control and Key lock as the normal way to sketch; it asks for more scales.** (read; question 6)  
   Evidence: "turn the Voicing dial while you play. It’s just that easy." "we lock it to a key and then play notes on the keyboard until we find a progression that moves us." "More scales would be appreciated" (20 Jul 2026)  
   Source: https://www.attackmagazine.com/reviews/gear-software/orchid-who-knew-chords-could-be-this-much-fun/

52. **MusicRadar calls the voicing dial the standout feature, operated with a flick of the wrist, and says picking a major or minor key is easy.** (read; question 6)  
   Evidence: "cycle through inversions and octave spreads with a simple flick of the wrist"; "it’s easy to select a specific major or minor key and allow the Orchid to choose chords for you" (6 May 2026)  
   Source: https://www.musicradar.com/music-tech/digital-synths/telepathic-instruments-orchid-orc-1-review

53. **Sound On Sound uses the voicing knob live, scrolling it to move a melody into another octave over a loop and to fix arpeggio note choices. It calls Key mode 'particularly freeing'.** (read; question 6)  
   Evidence: "you can scroll the main chord voicing up or down and solo in a different octave to write a melody part"; "often playing with this knob helps you find a more musically satisfying choice"; "Key mode is particularly freeing".  
   Source: https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid

54. **Future Music (long-term test) says the thumb plays the dial while a key is held, and that it turns re-voicing into a gesture. It criticises Key Mode for allowing only major and minor and for needing theory to borrow chords.** (read; question 6)  
   Evidence: "Hold a key, thumb the Voicing Dial, and the chord you were vaguely imagining usually resolves into something better"; "turns re-voicing from a menu operation into a gesture"; "deciding to borrow a chord from outside it... still requires knowing that the option exists".  
   Source: https://futuremusic.com/2026/08/telepathic-instruments-orchid-orc-1-review/

55. **A producer review describes Key lock as the default and breaking out of it with held chord buttons as the creative move.** (read; question 6)  
   Evidence: "You can lock it to a key, and any key you press will give you something diatonic to that key. But, you can also break that up—holding down Minor gives you a minor chord, Minor and m7 gives you a minor 7"  
   Source: https://splice.com/blog/telepathic-instruments-orchid-review/

56. **Magnetic describes the two voicing controls as stepping through inversions one note at a time, making voice leading tactile.** (read; question 6)  
   Evidence: "Two dedicated voicing controls for lead and bass let you walk through inversions one note at a time, turning voice leading into something tactile rather than theoretical."  
   Source: https://magneticmag.com/2026/01/telepathic-instruments-orchid-review/

57. **An owner uses the voicing dial live as a performance control while driving external synths.** (read; question 6)  
   Evidence: "Octave and chord voice sliding is jazzing up pretty much everything I throw at it." ... "using it to play chords on plug-in synths ... while surfing on the voice dial."  
   Source: https://www.elektronauts.com/t/telepathic-instruments-orchid/224087/296

58. **An owner finds that Key lock makes the final chord hard to find, so they hunt for it with the voicing wheel. The same owner praises the wheel in both locked and free modes and finds major/minor-only dull.** (read; question 6)  
   Evidence: "when I’m locked to a key a lot I struggle to find that final chord I’m after. It is of course hidden somewhere in the voices wheel to feel out." Post 330: "Whether locked to a key or in free mode, it’s hugely boosting my composing." Post 366: "The locked modes of major and minor only I found a bit dull."  
   Source: https://www.elektronauts.com/t/telepathic-instruments-orchid/224087/351

59. **Owners call the voicing wheel the standout feature. One says a scrolling wheel of inversions shows how a single chord keeps changing.** (read; question 6)  
   Evidence: "The voicing wheel is cool! A scrolling wheel of inversions really does highlight how the same chord is different again and again. It’s a standout feature." Post 364: "the voicing dial is wonderful and wonderfully implemented".  
   Source: https://www.elektronauts.com/t/telepathic-instruments-orchid/224087/366

60. **No text review or forum post found comments on the long-press quick key-select gesture itself. Comments on setting the key describe only turning or pressing the Key knob or 'locking' to a key.** (inferred; question 6)  
   Evidence: SOS: "An even easier mode is found by pressing in the Key knob, and rotating it to select a key."  
   Source: https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid

## Could not read

- https://support.telepathicinstruments.com/hc/en-us/articles/* (all maker support articles, incl. 16644887663631 Key Mode, 15280829123087 Key Mode progressions, 16645387384079 Voicing Dial, 15292199149839 Voicing Engine, 15280847893263 Options Menu, 15655088618127 Orchid Manual, 16646118124047 encoders, 15518062254991 Exit Loop, 18226392469263 QR code, 17701515211663 Drums): HTTP 403 to automated reading; only search-engine excerpts were used, marked inferred
- https://support.telepathicinstruments.com/ and /hc/en-us/sections/*: HTTP 403
- https://help.telepathicinstruments.com/en-US/* (old help centre, incl. user-manual-–-complete-1348749 and the split-keyboard single-note article 1978265): 301 to support.telepathicinstruments.com/en-US/..., which returns 404
- https://telepathicinstruments.com/pages/support: 404
- https://www.patreon.com/telepathicinstruments/posts/orchid-support-123589751: 403
- https://github.com/hraness/dawg/pull/47 (said to quote manual section 14.8): 404
- https://firmware.telepathicinstruments.com/ release notes: the page shows them only after a device is connected; not read
- Scribd manual copies render nothing through the page fetcher (JavaScript), so their text was read from the pages' plain HTML; they are third-party uploads of the official manual, not the maker's own copy
- No published size or resolution for the Orchid's OLED was found in any source
