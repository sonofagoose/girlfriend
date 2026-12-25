# Named holds and modifiers on other instruments

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of five run together. Each finding gives the claim, the evidence as read, its source and how sure the agent was. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---


## Summary

Nearly every device pairs one generic modifier (Elektron FUNC, Torso CTRL, Shift elsewhere) with named hold-buttons whose label says what a shared control does while held: Elektron TRK (control all), T-1 TEMP, OP-XY BAR, Push Delete/Quantize/Layout, Move Loop, Tracker Song/Master, Deluge SCALE. Shift + turn usually means fine steps (Push, Move, MPC, Tracker) but larger steps on MC-707; press + turn is coarse on Elektron (4 BPM) but fine on Deluge. Wheels and data dials mostly navigate or edit the focused field. The wheel's turning job changes under named holds on Tracker (Song = tempo, Master = volume), Move (step = note length, Loop = loop length) and Deluge community firmware (SCALE = root), or via a lit TEMPO button on MC-707/101. Key and scale nearly always sit on a page (FUNC+KEYBOARD, Scale button, Brain, Scales View, project settings); only the T-1 has a SCALE knob (CTRL + turn = root). Tempo is a dedicated knob (Deluge, T-1, Push) or a TEMPO page plus the main control. Complaints: undiscoverable combinations, menu diving, two-handed holds, pattern-wiping FUNC slips, accidental tempo bumps, touch-triggered mode jumps, stuck modes. Praise: hold-to-temporarily-change (Control All, TEMP) and hold-to-peek. Key setting by turning around the circle of fifths was found only on a modular card (Music Thing 'Fifths'), DIY builds and a software module; commercial key controls step chromatically, though Push orders key buttons by fifths.

## Findings

1. **Digitakt II: key and scale are set on a KEYBOARD SETUP page opened with FUNC + KEYBOARD. The DATA ENTRY knobs set the scale and root note, and the setting is stored per pattern.** (read; question 1)  
   Evidence: Press [FUNC] + [KEYBOARD] to open the KEYBOARD SETUP menu... you can also set different musical scales, and select the root note of the scale. Use the DATA ENTRY knobs to change the settings... The settings are stored in the active pattern.  
   Source: https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf

2. **Digitakt II: tempo is set on a TEMPO page with DATA ENTRY knob A or LEVEL/DATA. Press-and-turn moves 4 BPM per step, and knob B sets decimals. FUNC + TEMPO is tap tempo. Holding LEFT/RIGHT nudges the tempo 10% until the key is released.** (read; question 1)  
   Evidence: Pressing the knob while turning it changes the tempo four BPM at a time. Use DATA ENTRY knob B to change the tempo in decimal steps... press and hold the [ARROW] keys [LEFT] or [RIGHT] to nudge the tempo 10% up or down temporarily. Release the key to revert  
   Source: https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf

3. **Digitakt II: holding FUNC while turning the tempo knob stages the new tempo. It takes effect only when FUNC is released, and the screen shows PREP. until then (hold to prepare, release to commit).** (read; question 1 and 2)  
   Evidence: holding [FUNC] while turning DATA ENTRY knob A will not change the tempo to the selected value until the [FUNC] key is released. While doing this, 'PREP.' flash in the bottom left corner of the screen.  
   Source: https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf

4. **Elektron FUNC is a generic modifier: hold FUNC, then short-press a second key.** (read; question 2)  
   Evidence: The standard way to use the [FUNC] key in combination with other keys, is to press and hold [FUNC] and then make a short press on the second key in the combination.  
   Source: https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf

5. **Digitakt II: TRK is a named hold-button (control all). While it is held, any parameter change applies to all audio tracks. Pressing NO before release undoes the change.** (read; question 2)  
   Evidence: If you press and hold [TRK] and change a parameter setting, this change will affect this parameter in all the audio tracks in the pattern. Press [NO] before you release [TRK] to revert the parameter changes.  
   Source: https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf

6. **Digitakt II parameter locks: hold a step's TRIG key and turn a knob. The screen inverts the locked parameter and shows its value, so the held step gives on-screen feedback.** (read; question 2)  
   Evidence: Press and hold the [TRIG] key of a previously placed trig... Turn the DATA ENTRY knobs... The graphics become inverted for the locked parameter, and the locked parameter value is displayed.  
   Source: https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf

7. **Digitakt II also uses named-key pairs, for example TEMPO + YES toggles the metronome.** (read; question 2)  
   Evidence: You can also press [TEMPO] + [YES] to toggle the metronome on/off.  
   Source: https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf

8. **Digitakt II turns off two FUNC shortcuts during step recording because they are easy to hit by accident.** (read; question 3)  
   Evidence: In STEP RECORDING mode, to avoid accidental key presses, [FUNC] + [NO] does not reload the pattern. [FUNC] + [YES] does not save the pattern.  
   Source: https://www.elektron.se/media/2026/10/Digitakt-2-User-Manual_ENG_OS1.17_260930.pdf

9. **Syntakt: a short press of FUNC + TRK enters KEYBOARD mode, and a long press opens its setup page. There KB SCALE (per track) and ROOT NOTE are set.** (read; question 1)  
   Evidence: Press [FUNC] + [TRK] (short press) to enter KEYBOARD mode. A long press opens the KEYBOARD mode setup page... KB SCALE sets the track's scale... ROOT NOTE sets the root note for the chosen scale.  
   Source: https://www.elektron.se/media/2026/10/Syntakt-User-Manual_ENG_OS1.42_260930.pdf

10. **Syntakt: tempo is set on the TEMPO page with LEVEL/DATA (press-and-turn = 4 BPM). UP/DOWN steps 0.1 BPM, and FUNC + YES switches between global and pattern tempo. The same FUNC-staged tempo change (PREP.) is available.** (read; question 1)  
   Evidence: Pressing the knob while turning it changes the tempo four BPM at a time. The [ARROW] keys [UP] or [DOWN] change the tempo in increments of 0.1 BPM... Press [FUNC] + [YES] to switch between GLOBAL and PATTERN tempo mode.  
   Source: https://www.elektron.se/media/2026/10/Syntakt-User-Manual_ENG_OS1.42_260930.pdf

11. **Syntakt: holding a FUNC combination for about a second opens a sub-menu, so hold length acts as a third layer.** (read; question 2)  
   Evidence: possible to access a sub-menu by pressing and holding [FUNC] + second key for a second.  
   Source: https://www.elektron.se/media/2026/10/Syntakt-User-Manual_ENG_OS1.42_260930.pdf

12. **The word 'scale' means two things. Syntakt's SCALE menu sets pattern length and timing, while KB SCALE sets pitch. OP-XY's 'track scale' is step duration, while the Brain's scale is pitch. This is likely to confuse users.** (inferred; question 3)  
   Evidence: [FUNC] + [PAGE] opens the pattern/track SCALE menu. / You can set the length and timing of the pattern and tracks in this menu.  
   Source: https://www.elektron.se/media/2026/10/Syntakt-User-Manual_ENG_OS1.42_260930.pdf

13. **OP-XY: a TEMPO button opens the tempo screen from anywhere. Its four colour-coded encoders then set BPM (dark gray), groove type, groove amount and metronome (white; a click toggles it).** (read; question 1)  
   Evidence: in any screen on the device, press tempo to view the tempo screen... rotate the dark gray knob to adjust the tempo of your song... rotate the white knob to adjust the volume of the metronome. click it to enable and disable it.  
   Source: https://teenage.engineering/guides/op-xy/tempo

14. **OP-XY: key and scale live in the Brain (auxiliary track 1). Its encoders choose manual or automatic key detection, then the key, then the scale, and the Brain transposes the tracks routed to it.** (read; question 1)  
   Evidence: rotate the dark gray knob to switch between manual key input or automatic key detection... rotate the mid gray knob to select the key of your song... rotate the light gray knob to select the scale of your song.  
   Source: https://teenage.engineering/guides/op-xy/auxiliary

15. **OP-XY: project settings also offer a global transpose.** (read; question 1)  
   Evidence: the general settings page in project settings allows you to transpose every note in your project  
   Source: https://teenage.engineering/guides/op-xy/project

16. **OP-XY: shift is generic. It opens sub-pages, and holding it shows extra parameters on some screens.** (read; question 2)  
   Evidence: the shift button allows you to access sub pages within the device, try using it in combination with other buttons... in some instances a screen may have extra parameters that can be accessed by holding shift.  
   Source: https://teenage.engineering/guides/op-xy/layout

17. **OP-XY: BAR is a named hold-button. BAR + a key sets track time scale, and BAR + the white knob smooths automation. SHIFT + BAR latches BAR. RECORD held + any knob records automation.** (read; question 1 and 2)  
   Evidence: hold bar and press an accidental key to change the track scale... press shift and bar in combination to keep the bar button held down for you... while holding record, rotate a knob to automate that parameter... to smooth, hold bar and rotate the white knob.  
   Source: https://teenage.engineering/guides/op-xy/sequencer

18. **OP-1 field: shift is generic, and with an encoder it usually gives fine adjustment. On the tempo screen, the blue encoder or tap sets BPM, shifted blue gives 'bpm fine', and the left/right keys nudge tempo.** (read; question 1 and 2)  
   Evidence: use shift with other keys or encoders for secondary functions, such as fine-tuning a parameter and for menu access... turn blue, or tap tempo, to adjust bpm... use the left and right keys to nudge tempo.  
   Source: https://assets.teenage.engineering/_img/69f248938d433104c4dd1846_original.pdf

19. **OP-1 field: the guide shows no global key/scale setting. The only system keyboard settings listed are velocity and detuning.** (inferred; question 1)  
   Evidence: keyboard - velocity and detuning.  
   Source: https://assets.teenage.engineering/_img/69f248938d433104c4dd1846_original.pdf

20. **Push 3: the Scale button opens key and scale. Display buttons pick the key, and encoders or the D-pad pick the scale. An In Key/Chromatic toggle is included, and the setting is saved with the Set.** (read; question 1)  
   Evidence: Use the upper and lower display buttons to select the key. Use the encoders or the Session D-pad to select a scale... Scale options are saved with the Set  
   Source: https://www.ableton.com/en/push/manual/

21. **Push 3: tempo has a dedicated Swing and Tempo encoder. Touch shows which mode is active and pressing switches mode. Turning moves 1 BPM, and Shift + turn moves 0.1 BPM. A Tap Tempo button also exists.** (read; question 1)  
   Evidence: You can tap the encoder to see if it is currently set to Swing or Tempo, then press the encoder to change between Swing and Tempo. When Tempo is selected, turning the encoder adjusts the tempo in increments of one BPM. Hold Shift and turn the encoder to shift the tempo in increments of .1 BPM.  
   Source: https://www.ableton.com/en/push/manual/

22. **Push 3: the jog wheel is defined only for navigation and selection: turn, press, nudge left/right, touch to show scene names. Shift changes what pressing it launches, not what turning it does. No hold that changes its turning job was found.** (read; question 1)  
   Evidence: Use the jog wheel for navigation and selection... Hold Shift and press the jog wheel or center button of the Session D-pad to launch individual clips (Scene Workflow) or scenes (Clip Workflow).  
   Source: https://www.ableton.com/en/push/manual/

23. **Push 3: generic Shift gives extra functions on buttons and finer resolution on encoders.** (read; question 2)  
   Evidence: Press and hold Shift while pressing other buttons to access additional functionality. Hold Shift while turning encoders for finer resolution.  
   Source: https://www.ableton.com/en/push/manual/

24. **Push 3: named momentary holds include Repeat, Accent, Delete, Duplicate, Quantize and Fixed Length. Holding Session or Note flips pad mode, and releasing returns.** (read; question 2)  
   Evidence: If you press and hold Repeat, you can temporarily enable the Repeat Intervals buttons... press and hold the Session button to temporarily toggle Session Pad Mode. Releasing the button will then return Push to Note Mode.  
   Source: https://www.ableton.com/en/push/manual/

25. **Push 2 states the convention outright: a quick press latches and a hold is momentary. Shift + a named hold-button locks its alternate view.** (read; question 2)  
   Evidence: If you press and release Accent quickly, the button will stay on. If you press and hold, the button will turn off when released... Holding the Layout button gives you momentary access to the 16 Velocities layout. You can also lock the alternate layout in place by holding Shift and pressing the Layout button.  
   Source: https://www.ableton.com/en/manual/using-push-2/

26. **Circuit Tracks: the Scales button opens the Scales View. Pads laid out like one piano octave (C to B) pick the key, and 16 pads pick the scale. Changing scale is non-destructive.** (read; question 1)  
   Evidence: Both scale and root note are set using the Scales View, accessed by pressing the Scales button... Changing scale in this way is not destructive: you can revert to the original scale  
   Source: https://www.fullcompass.com/common/files/60911-CIRCUITTRACKSUserManual.pdf

27. **Circuit Tracks: in Tempo/Swing view, Macro 1 sets tempo and Macro 2 sets swing. Shift + tap Tempo/Swing is tap tempo. The first knob touch shows the value without changing it.** (read; question 1)  
   Evidence: Macro control 1 is used to adjust the tempo... Hold down Shift and tap the Tempo/Swing button... a short delay before the knob adjustment takes effect. This is to allow you to check the current Tempo and Swing values without altering them.  
   Source: https://www.fullcompass.com/common/files/60911-CIRCUITTRACKSUserManual.pdf

28. **Circuit Tracks: view buttons latch on a short press and are momentary on a long press. Shift secondary views can also be reached one-handed by pressing a button repeatedly.** (read; question 2)  
   Evidence: Many buttons... have both a momentary (long press) and a latching (short press) mode. A long press will temporarily display that button's view, but only while the button is held down... These views may also be accessed by pressing the corresponding button repeatedly  
   Source: https://www.fullcompass.com/common/files/60911-CIRCUITTRACKSUserManual.pdf

29. **Deluge: a dedicated TEMPO knob works in any view. Turning moves in coarse steps that grow at higher BPM, press + turn moves 1 BPM, and pressing shows the tempo. A TAP TEMPO button also exists.** (read; question 1)  
   Evidence: Turn (TEMPO) control to adjust the BPM. Higher increments of change will occur at higher BPM settings... For 1 BPM increments, press + turn (TEMPO)... Press (TEMPO) to quickly check the current setting.  
   Source: https://cdn.shopify.com/s/files/1/0580/0031/0428/files/syn021_deluge_m.pdf

30. **Deluge: the SCALE button turns scale mode on and auto-detects a best-fit scale and root. SCALE + an audition pad sets the root, and SHIFT + SCALE cycles through 7 scales.** (read; question 1)  
   Evidence: Deluge will evaluate the notes and establish a 'best fit' scale for the selected notes as well as the scale root note... Press [SCALE] + [AUDITION] pad for the desired root note... Press [SHIFT] + [SCALE] to cycle through the seven available scales.  
   Source: https://cdn.shopify.com/s/files/1/0580/0031/0428/files/syn021_deluge_m.pdf

31. **Deluge community firmware: the SELECT encoder changes job while a named button is held. SCALE + turn sets the root note, SCALE + press sets the scale, and KEYBOARD + turn sets the layout.** (read; question 1 and 2)  
   Evidence: Hold [SCALE] + turn (SELECT) to cycle through the notes available... Hold [SCALE] + press (SELECT) to cycle through the scales available... To change the layout, Hold [KEYBOARD] + turn (SELECT).  
   Source: https://seangoodvibes.github.io/DelugeDocs/documentation/ui/views/clip/instrument-clip/melodic-instrument-clip/melodic-instrument-clip-keyboard

32. **Torso T-1: a dedicated per-track SCALE knob; CTRL + turn SCALE sets the root note. Several tracks can be selected at once.** (read; question 1)  
   Evidence: Turn (SCALE) to choose a scale. Hold [CTRL] and turn (SCALE) to choose the root note... You can multi-select Tracks before adjusting Scale  
   Source: https://torsoelectronics.com/manuals/t1-manual.pdf

33. **Torso T-1: a dedicated TEMPO knob, with value buttons that jump to preset tempos. CLEAR + VALUE resets to 120, and tempo is stored per bank.** (read; question 1)  
   Evidence: Turn (TEMPO) to adjust the BPM. Optionally press a [VALUE] button to jump directly to a preset Tempo. Press [CLEAR] + [VALUE] to reset Tempo to 120 BPM... Tempo is stored with the active Bank.  
   Source: https://torsoelectronics.com/manuals/t1-manual.pdf

34. **Torso T-1: CTRL is a generic secondary-function hold. Pressing a knob shows its page for the moment, and a double-tap latches the page. An option lets a double-tap hold CTRL for one-handed use, and Quick View shows values while knobs turn.** (read; question 2)  
   Evidence: Hold [CTRL] and turn a knob to access its secondary function... Press (KNOB) to temporarily show the parameter page / Double-tap (KNOB) to latch the page... double-tapping can hold [CTRL] for single-handed gestures  
   Source: https://torsoelectronics.com/manuals/t1-manual.pdf

35. **Torso T-1: TEMP is a named hold-button. Changes made while it is held overlay the pattern and vanish on release, and a double-tap latches it.** (read; question 2)  
   Evidence: Hold [TEMP] and turn a parameter control to overlay a temporary change without overwriting the underlying Pattern. Release [TEMP] and the previous values return... Double-tap [TEMP] to keep Temp active without holding it  
   Source: https://torsoelectronics.com/manuals/t1-manual.pdf

36. **Polyend Tracker: the jog wheel changes job while named keys are held. Song + jog sets tempo, Master + jog sets master volume, and the held Tempo screen button + jog also sets tempo. Shift gives 0.1 BPM steps.** (read; question 1 and 2)  
   Evidence: Master key + jog-wheel > Master volume control, Song key + jog-wheel > Song Tempo control... Holding the Tempo screen button + Jog-wheel/Arrow keys... Change the BPM value in decimal values (0.1) with the Shift key pressed.  
   Source: https://cdn.shopify.com/s/files/1/0527/2557/9960/files/Polyend_Tracker_v.1.6-2.pdf

37. **Polyend Tracker: Shift + jog steps faster in Song mode and transposes by octave while a note is being edited.** (read; question 1)  
   Evidence: For faster pattern increment/decrement in Song mode when using the Shift + Jog Wheel... Transpose octaves by using the Jog-wheel + Shift while editing step's Note.  
   Source: https://cdn.shopify.com/s/files/1/0527/2557/9960/files/Polyend_Tracker_v.1.6-2.pdf

38. **Polyend Tracker: scale and root note are menu settings for the pads, in Config.** (read; question 1)  
   Evidence: Pads scale - see appendix for the scale filters list... Pads root note - from C2 to C4... Pads layout - from 1 to 12  
   Source: https://cdn.shopify.com/s/files/1/0527/2557/9960/files/Polyend_Tracker_v.1.6-2.pdf

39. **The Polyend Tracker manual warns that pressing the jog wheel's edges wears it out.** (read; question 3)  
   Evidence: The encoder parts are subject to wear as a result of the high force applied to the knob. To minimize the risk of damage, avoid pressing its edges.  
   Source: https://cdn.shopify.com/s/files/1/0527/2557/9960/files/Polyend_Tracker_v.1.6-2.pdf

40. **MPC One / Key 37: one data dial edits whichever field is selected on screen, so it is focus-driven. Shift + turn gives smaller steps.** (read; question 1)  
   Evidence: Data Dial: Use this dial to scroll through the available menu options or adjust the parameter values of the selected field on the screen... Press and hold Shift while turning the data dial to adjust a value by smaller increments.  
   Source: https://cdn.inmusicbrands.com/akai/MPC3-NI/MPC%20Standalone%20OS%20-%20User%20Guide%20-%20v3.4.pdf

41. **MPC: the Q-Link knobs are touch-sensitive. An option shows their assignments and values in a pop-up when touched.** (read; question 1)  
   Evidence: Show Q-Link Status When Touched: When enabled, touching the Q-Link knobs opens a pop-up showing the current Q-Link assignments and values.  
   Source: https://cdn.inmusicbrands.com/akai/MPC3-NI/MPC%20Standalone%20OS%20-%20User%20Guide%20-%20v3.4.pdf

42. **MPC Key 37: the Keyboard Control button opens the scale filter (As Played / Snap to Scale / Filter to Scale, Root Note, Scale). In Pad Perform, Shift + Note -/+ moves the root a semitone.** (read; question 1)  
   Evidence: Snap to Scale to shift non-scale notes played to the nearest scale degree, or Filter to Scale to disable non-scale notes from playing entirely... Press Shift+Note -/+ to shift the pad assignments down or up by a semitone, essentially raising or lowering the Root Note field by a half-step.  
   Source: https://cdn.inmusicbrands.com/akai/MPC3-NI/MPC%20Standalone%20OS%20-%20User%20Guide%20-%20v3.4.pdf

43. **MPC: tempo is set with the Tap Tempo button or the BPM field (data dial). Shift + Tap sets whether a sequence uses its own tempo.** (read; question 1)  
   Evidence: Tap Tempo / Master: Press this button in time with the desired tempo to enter a new tempo (in BPM)... Press and hold Shift and press this button to set whether the currently selected sequence follows its own tempo  
   Source: https://cdn.inmusicbrands.com/akai/MPC3-NI/MPC%20Standalone%20OS%20-%20User%20Guide%20-%20v3.4.pdf

44. **MPC: Note Repeat and Erase are named hold-buttons used with pads, and Shift + Note Repeat latches it.** (read; question 2)  
   Evidence: Note Repeat/Latch: Press and hold this button, and then press a pad to trigger that pad's sample repeatedly... Press and hold Shift and then press this button to 'latch' the Note Repeat feature.  
   Source: https://cdn.inmusicbrands.com/akai/MPC3-NI/MPC%20Standalone%20OS%20-%20User%20Guide%20-%20v3.4.pdf

45. **MC-707: what the main dial does depends on which mode button is lit. TEMPO lit = BPM, INPUT lit = input level, neither lit = edit the value or scroll whatever the screen shows.** (read; question 1)  
   Evidence: If the [TEMPO] button is lit, the dial changes the BPM value. If the INPUT button is lit, the dial sets the EXT IN jack's input volume. If the [TEMPO] button and [INPUT] button are unlit, use the dial to edit a value or scroll the screen.  
   Source: https://static.roland.com/assets/media/pdf/MC-707_Reference_eng02_W.pdf

46. **MC-707 shortcut table: SHIFT + turn gives larger steps, the opposite of Push, Move and MPC. Named holds change the dial's job (NOTE held + VALUE = pad velocity curve). An FX button held + an FX knob assigns that knob. Tap tempo is SHIFT + ENTER pressed 3+ times.** (read; question 1 and 2)  
   Evidence: To change the parameter value more greatly: Hold down the [SHIFT] button and Turn the [C1] [C2] [C3] [C4] knob or the [VALUE] knob. To adjust the pad velocity curve: Hold down the PAD MODE [NOTE] button and Turn the [VALUE] knob.  
   Source: https://static.roland.com/assets/media/pdf/MC-707_Reference_eng02_W.pdf

47. **MC-707 v1.20 added Key (NONE, then C to B chromatic) and Scale (NONE/MAJOR/MINOR) in project settings and per clip. Clips auto-transpose to the project key. A pad SCALE setting is in NOTE mode settings, and NOTE held + OCT pads shifts the octave.** (read; question 1)  
   Evidence: Key: NONE, C, C#, D, D#, E, F, F#, G, G#, A, A#, B - Sets the root note (key) of the song... If you set the Key and Scale in the project settings beforehand, the clip's Transpose value is automatically adjusted... hold down the [NOTE] button and use the [OCT-] [OCT+] pads.  
   Source: https://static.roland.com/assets/media/pdf/MC-707_update_eng09_W.pdf

48. **MC-101: same lit-TEMPO convention with the VALUE dial; SHIFT + EXIT opens the TAP screen.** (read; question 1)  
   Evidence: If you hold down the [SHIFT] button and press the [EXIT] button, the TAP screen appears... If the [TEMPO] button is lit, you can use the display and the [VALUE] dial to change the TEMPO setting.  
   Source: https://static.roland.com/assets/media/pdf/MC-101_eng02_W.pdf

49. **Ableton Move (compact, one wheel, small screen): Shift + Step 5 opens tempo. Turning the wheel sets it, Shift + turn is fine, and pressing the wheel confirms.** (read; question 1)  
   Evidence: hold the Shift button and press Step 5 to access the Tempo setting... You can turn the wheel to adjust the tempo. To change the value in fine increments, hold Shift while turning the wheel. When you are done, press the wheel to confirm.  
   Source: https://www.ableton.com/en/move/manual/

50. **Ableton Move: Shift + Step 9 opens a Keys & Scales menu worked with the wheel. Changing the key remaps only the pads and does not transpose existing notes.** (read; question 1)  
   Evidence: To open the Keys & Scales menu, hold Shift and press Step 9... Note that changing the key or scale will not transpose any existing notes; it will only update the notes available on the pads.  
   Source: https://www.ableton.com/en/move/manual/

51. **Ableton Move: the wheel changes job while a button is held. A step held + wheel sets note length, Loop held + wheel sets loop length (Shift for fine), and Mute held + wheel press deactivates a device.** (read; question 1 and 2)  
   Evidence: The length of a note can be adjusted by holding down the corresponding step button and turning the wheel... adjust the loop length by holding the Loop button and turning the wheel... You can hold the Mute button and press the wheel to deactivate the selected device.  
   Source: https://www.ableton.com/en/move/manual/

52. **Ableton Move: holding a track button peeks at that track without selecting it.** (read; question 2)  
   Evidence: You can temporarily hold the track button for a track that isn't selected to momentarily view it without selecting it.  
   Source: https://www.ableton.com/en/move/manual/

53. **Roland J-6 (extra example): one TEMPO/VALUE knob changes whatever value the display shows, and SHIFT + the other knobs gives secondary parameters.** (read; question 1 and 2)  
   Evidence: [TEMPO/VALUE] knob: Changes the values shown in the display... Adjust the filter resonance by turning the [FILTER] knob while holding down the [SHIFT] button.  
   Source: https://static.roland.com/manuals/J-6_manual_v102/eng/26654326.html

54. **Telepathic Orchid (extra example): pressing and turning its BPM encoder picks beat patterns, so press-and-turn switches the encoder's job.** (read; question 1)  
   Evidence: Pressing and turning the BPM encoder will give you a variety of beats to play to.  
   Source: https://telepathicinstruments.com/pages/how-to-orchid

55. **Cross-device pattern: Shift + a named hold-button latches it (OP-XY SHIFT+BAR, Push 2 Shift+Layout, MPC Shift+Note Repeat). The T-1 latches by double-tap (TEMP, knobs). Users ask Elektron for a double-tap FUNC lock.** (inferred; question 2)  
   Evidence: press shift and bar in combination to keep the bar button held down for you, this will keep the bar page on screen until you press bar again.  
   Source: https://teenage.engineering/guides/op-xy/sequencer

56. **Cross-device pattern: modifier-plus-turn means different things on different devices. Shift + turn is fine on Push, Move, MPC, OP-1 field and Tracker but larger steps on MC-707. Press + turn is coarse on Elektron (4 BPM), fine on Deluge (1 BPM) and a mode switch on the Orchid BPM encoder.** (inferred; question 1 and 2)  
   Evidence: For 1 BPM increments, press + turn (TEMPO) to adjust the BPM.  
   Source: https://cdn.shopify.com/s/files/1/0580/0031/0428/files/syn021_deluge_m.pdf

57. **SOS praises Digitakt II's hold-TRK control-all as a performance tool.** (read; question 3)  
   Evidence: while you hold the Track button, parameter changes are applied to all tracks at once. It's a brilliant tool for creating build-ups and breakdowns with no prep work.  
   Source: https://www.soundonsound.com/reviews/elektron-digitakt-ii

58. **SOS notes that the Elektron workflow takes time to learn.** (read; question 3)  
   Evidence: The Elektron instruments share an architecture and workflow that can take some time to get your head around  
   Source: https://www.soundonsound.com/reviews/elektron-digitakt-ii

59. **MusicRadar criticises Digitakt II for menu diving.** (read; question 3)  
   Evidence: notorious for how convoluted their operating systems are and how much menu diving can be involved... Digitakt II does nothing to address this, adding more menu screens / Workflow can still feel convoluted.  
   Source: https://www.musicradar.com/music-tech/samplers/an-all-round-upgrade-to-the-formula-of-the-original-but-its-unlikely-to-convince-any-sceptics-elektron-digitakt-ii-review

60. **SOS on OP-XY: the clicky push-encoders make sound tweaking feel steppy, and the Brain's modal language is confusing.** (read; question 3)  
   Evidence: The encoders are also buttons and have a clicky action, which is great for working with lists but makes synth tweaking inherently steppy... It was slightly confusing figuring this out as The Brain expresses what it's doing in terms of modes.  
   Source: https://www.soundonsound.com/reviews/teenage-engineering-op-xy

61. **SOS on Push 3 praises momentary mode-peeking. It asks for the idle jog wheel to scroll the pads, and calls the firm buttons plodding.** (read; question 3)  
   Evidence: you can momentarily switch pad view by holding another mode, then flip back on release... (My feature request here is that the wheel still scroll the pad grid - it's not doing anything else in this mode)... can make moving around feel a bit plodding  
   Source: https://www.soundonsound.com/reviews/ableton-push-3

62. **SOS on Polyend Play: touch-sensitive encoders cause accidental mode jumps. The reviewer turned off double-tap-for-Shift after triggering it by mistake.** (read; question 3)  
   Evidence: it's easy to accidentally switch modes by the slightest touch of any other encoder. I switched off the mode that lets you double-tap knobs to switch to the Shift layer after I kept doing it unintentionally. / Accidental encoder touches jump modes.  
   Source: https://www.soundonsound.com/reviews/polyend-play

63. **SOS on Polyend Play praises perform effects that are momentary when held and latch on a tap.** (read; question 3)  
   Evidence: effects are momentary when held, or latched with a tap.  
   Source: https://www.soundonsound.com/reviews/polyend-play

64. **SOS on Tracker+ says the original Tracker's jog wheel was a known weak point.** (read; question 3)  
   Evidence: The jog wheel, which caused problems for some users on the original, has also been upgraded and feels much more sturdy.  
   Source: https://www.soundonsound.com/reviews/polyend-tracker-plus

65. **SOS on MPC One praises the focus-driven master encoder and knobs that jump to whatever is touched. It criticises how common live actions need mode switching.** (read; question 3)  
   Evidence: a master data encoder and increment/decrement buttons that will adjust whatever element you tap on the screen... cueing a Sequence change, or muting tracks always require switching to another mode and back  
   Source: https://www.soundonsound.com/reviews/akai-mpc-one

66. **SOS on MC-101/707: several navigation styles to learn. On the MC-101, most editing is line-by-line menus with one clickable encoder.** (read; question 3)  
   Evidence: it takes a while to get used to several different navigation styles... requires a line-by-line menu process performed with the clickable encoder.  
   Source: https://www.soundonsound.com/reviews/roland-mc-101-mc-707

67. **MusicRadar on MC-707 criticises menu diving and shift-pressing.** (read; question 3)  
   Evidence: Lots of menu-diving... it also results in a fair amount of shift-pressing  
   Source: https://www.musicradar.com/reviews/roland-mc-707

68. **SOS on OP-1 field praises the pop-up that names a parameter when it is not obvious.** (read; question 3)  
   Evidence: pop-up graphic that shows encoder parameters and values when they're not obvious.  
   Source: https://www.soundonsound.com/reviews/teenage-engineering-op-1-field

69. **SOS on Circuit Tracks: Shift is used as a timing modifier, making a project recall happen instantly instead of queued.** (read; question 3)  
   Evidence: holding Shift when recalling a Project causes them to take over instantly  
   Source: https://www.soundonsound.com/reviews/novation-circuit-tracks

70. **MusicRadar on T-1 praises the TEMP hold for live use, and notes its name is easily confused with the Tempo knob.** (read; question 3)  
   Evidence: temp button (not to be confused with the Tempo knob) - press and hold this, while moving knobs to make temporary parameter changes, which are then undone once you release the button - very neat for live performance  
   Source: https://www.musicradar.com/reviews/torso-electronics-t-1-algorithmic-sequencer

71. **An essay on the Deluge criticises unmarked button-encoder combinations that can only be found by reading the manual, so users built cheat sheets. It cites note probability hidden behind holding a note and turning the main knob.** (read; question 3)  
   Evidence: unmarked Konami-Code combinations of buttons, encoders, pads... which cannot be discovered except by reading a 320-page manual... the user community eventually developed its own extensive cheatsheet... Would you have guessed that this was holding down the note and then turning the main select knob?  
   Source: https://people.cs.gmu.edu/~sean/projects/synth/deluge.html

72. **The same essay: one task takes different combinations in different modes, which multiplies memorisation.** (read; question 3)  
   Evidence: The Deluge often requires completely different procedures to do nearly the same thing depending on what mode you're in... The number of memorizations is thus multiplied by three or more.  
   Source: https://people.cs.gmu.edu/~sean/projects/synth/deluge.html

73. **A T-1 owner names shortcut memorisation as the biggest drawback.** (read; question 3)  
   Evidence: Biggest con: Lots of shortcuts and key combinations to remember, so you really have to practice it like an instrument.  
   Source: https://www.elektronauts.com/t/115770/717

74. **A T-1 owner loses track of hidden layers on screenless knobs (value and held-Random amount).** (read; question 3)  
   Evidence: you quickly lose track of all the settings you've applied to all the knobs... So there's basically two layers or 'states' for every knob. There's no screen so you don't know until you look at each encoder...twice.  
   Source: https://www.elektronauts.com/t/115770/718

75. **A T-1 owner describes stacked named holds (TEMP + PATTERN + knobs changes all tracks; save while held). They find the shortcuts natural once learned because all buttons sit in one area.** (read; question 2 and 3)  
   Evidence: Press and hold [ TEMP ], in combination with [ PATTERN ], and turn the knobs to make relative parameter changes to all the tracks in the pattern... The shortcuts sound a bit intimidating, but after some time they feel quite natural. As all buttons are in one area of the device  
   Source: https://www.elektronauts.com/t/115770/524

76. **A T-1 user calls it menu-divey without a screen, with lit-button sub-menus to memorise.** (read; question 3)  
   Evidence: it's quite 'menu divey', and because there's no screen for feedback you basically need to memorize what quite a few of the 'visual sub-menus' mean.  
   Source: https://www.elektronauts.com/t/115770/1305

77. **An Elektron Model-series owner, while holding FUNC to toggle tracks, hit Clear and lost a pattern.** (read; question 3)  
   Evidence: holding down the function key to toggle on/off tracks and accidentally pressed the 'clear' button whilst doing so. Lost the entire pattern!  
   Source: https://www.elektronauts.com/t/182604/1

78. **A Digitone user complains that the frequent FUNC + CLEAR combination erases a pattern when pressed in the wrong mode.** (read; question 3)  
   Evidence: just by accidentally pressing a VERY often used func+clear key combination in the wrong mode.  
   Source: https://www.elektronauts.com/t/171209/963

79. **A user lost two hours of work to an accidental FUNC + NO (reload), which has no undo.** (read; question 3)  
   Evidence: I just lost a pattern I'd spent at least 2 hours on because I accidentally pressed FUNC+NO (Reload)  
   Source: https://www.elektronauts.com/t/159380/14

80. **A user asks to latch Elektron's control-all hold because it ties up a finger and blocks two-handed tweaking.** (read; question 3)  
   Evidence: Can you latch the CTRL ALL function?... it would be fun to use two hands to quickly mess with multiple parameters - this is hard if one finger always has to press the MIDI button  
   Source: https://www.elektronauts.com/t/220246/1

81. **An accessibility thread proposes a one-handed mode: a long press latches a modifier and a short press releases it.** (read; question 3)  
   Evidence: A menu option for one-handed operation. If enabled, long press activates the latch, you can program the P-lock or the shift function, short press disables the latch.  
   Source: https://www.elektronauts.com/t/240578/12

82. **An Octatrack user asks for a FUNC lock with a light, set by double-tap, because some functions need two hands.** (read; question 3)  
   Evidence: the all essential FUNC button gets a little light indicator to let u know if it's actually locked or not, always activated/deactivated by a simple quick double klack/tap  
   Source: https://www.elektronauts.com/t/54691/58

83. **Whether a modifier and its target fit one hand is noted as an advantage of one layout over another.** (read; question 3)  
   Evidence: Func + mute with one hand is easy on the AK.  
   Source: https://www.elektronauts.com/t/174317/8

84. **A forum poster, who does not own one, criticises the MPC Live III for mapping tempo to the first row of encoders and expects accidental tempo changes.** (read; question 3)  
   Evidence: things like tempo are blindly mapped to the first row of encoders on the main screen. How often do you need temp on an encoder and how often have users accidentally changed tempo of a sequence without intending to?  
   Source: https://www.elektronauts.com/t/245922/15

85. **Octatrack users note that the always-reachable tempo is risky while recording.** (read; question 3)  
   Evidence: the always reachable tempo also uses up/down, kinda important to not mess up tempo on a recording sampler... One accidental hit and your recording is nuts.  
   Source: https://www.elektronauts.com/t/359/1910

86. **A Tonverk owner's global tempo shifted 1 BPM from an unnoticed knob bump.** (read; question 3)  
   Evidence: the global song tempo that I didn't see that was changed by 1 bpm. I must have accidentally bumped the knob at some point.  
   Source: https://www.elektronauts.com/t/238306/1342

87. **A Digitakt owner was stuck in global mute mode and could not find the way out.** (read; question 3)  
   Evidence: suddenly digitakt is stuck on global mute mode and have been unable to turn it off. i read the manual several times  
   Source: https://www.elektronauts.com/t/181438/1

88. **A Digitone owner got stuck in keyboard mode after holding FUNC during step recording.** (read; question 3)  
   Evidence: ive been stuck in a keyboard mode too but on DN. it happened during step recording mode when i held func, and it got stuck.  
   Source: https://www.elektronauts.com/t/184559/4

89. **A user regrets losing a momentary hold (temporary keyboard mode) in a newer Elektron OS.** (read; question 3)  
   Evidence: You can no longer temporarily switch to keyboard mode while in grid recording  
   Source: https://www.elektronauts.com/t/222203/3216

90. **Music Thing Modular Workshop System 'Fifths' card: the main knob, labelled Circle of Fifths, moves the key centre around the circle of fifths. A major-scale quantizer follows it, and two secondary knob functions work while a switch is held. This is the closest direct match.** (read; question 4)  
   Evidence: The quantizer always uses the major scale but the key-centre is movable around the circle of fifths using the main knob or CV... there are two secondary knob functions available when you hold the switch down.  
   Source: https://tomwhitwell.github.io/Workshop_Computer/programs/55-fifths/Docs/fifths_doc.pdf

91. **Adafruit DIY synth: rotary encoders scroll each voice's triad around the circle of fifths in the order C G D A E B F# C# Ab Eb Bb F. A top encoder picks the function, including BPM.** (read; question 4)  
   Evidence: You can scroll through the circle of fifths on each synth voice to change the triad... chord_names = [Cmaj, Gmaj, Dmaj, Amaj, Emaj, Bmaj, F#ma, C#ma, Abma, Ebma, Bbma, Fmaj]  
   Source: https://learn.adafruit.com/circle-of-fifths-euclidean-synth-with-synthio-and-circuitpython?view=all

92. **Cherry Audio 'Harmony' (software Voltage Modular module) sets the key on a circle-of-fifths control, with major keys on the outer ring and minor on the inner. CV can step the position around the ring.** (read; question 4)  
   Evidence: Use the circle of fifths to set the key of your chord, outer circle is major (IONIAN) by default, inner circle is minor (AEOLIAN) by default... CIRCLE - Change position in the active ring in the circle of fifths.  
   Source: https://store.cherryaudio.com/modules/harmony

93. **Ableton Push 3 (and Push 2) order the key-selection display buttons by fifths, not chromatically. These are buttons, not a turning control. Push 2 screenshot: https://ableton-production.imgix.net/live-manual/12/Push2KeyScaleSelection.png** (read; question 4)  
   Evidence: Screenshot key row labels: upper row C G D A E B; lower row F Bb Eb Ab Db Gb  
   Source: https://ableton-production.imgix.net/push-manual/scale-menu.png

94. **Terraphones Nymira lays out major and minor triads as a ring of buttons around the circle of fifths. Shift turns them into root notes. It uses buttons, not a knob.** (read; question 4)  
   Evidence: It features major and minor triads on the outer ring of the circle... Using the shift button, the chord buttons become root notes  
   Source: https://synthanatomy.com/2026/01/terraphones-nymira-a-hands-on-synthesizer-built-around-the-circle-of-fifths.html

95. **Telepathic Orchid has a dedicated Key knob that you press and turn to pick a key. The order of keys (chromatic or fifths) is not stated in the source read.** (read; question 4)  
   Evidence: An even easier mode is found by pressing in the Key knob, and rotating it to select a key.  
   Source: https://www.soundonsound.com/reviews/telepathic-instruments-orc-1-orchid

96. **Counter-example: Native Instruments Kontrol S MK3 sets the root note with Knob 1, stepping chromatically.** (read; question 4)  
   Evidence: To select a scale, turn Knob 1 (Root Note, by default set to C)... The Root Note setting includes the following values: C, C#, D, D#, E, F, F#, G, G#, A, A#, B  
   Source: https://docs.native-instruments.com/online-guides/kontrol-s-mk3-manual/en/scale

97. **Counter-example: Ableton Move's key list, chosen with the wheel, is chromatic (the screenshot shows D#/Eb, E, F in sequence). The MC-707 key list is also chromatic (NONE, C, C#, D...).** (read; question 4)  
   Evidence: The second menu entry lets you pick a key, which determines the root note of the scale. (Screenshot: D#/Eb, E, F)  
   Source: https://www.ableton.com/en/move/manual/

98. **Counter-example: the Artificial Noise Key Control box has a dedicated Key knob that transposes chromatically, up to 11 semitones.** (read; question 4)  
   Evidence: With a fast and easy 2 knob interface, you can quickly dial in one of a possible 132 possible key and scale combinations... the 'Key' knob will transpose the incoming MIDI notes up to 11 semi-tones.  
   Source: https://www.synthtopia.com/content/2020/12/01/key-control-updated-with-new-features-lower-price/

99. **DIY example: a circle-of-fifths MIDI board uses a separate wooden piece to select the tonic and show its progression. That it rotates around the circle is inferred from the build description (centre hole, selector pins); the page body was mostly script-rendered.** (inferred; question 4)  
   Evidence: the other for a wooden piece that selects the tonic chord and shows the chord progression for that selection  
   Source: https://www.instructables.com/Circle-of-Fifths-MIDI-Device/

## Could not read

- https://userguides.novationmusic.com (Circuit Tracks online guide): 403 Cloudflare challenge; used the Full Compass PDF copy of the user guide instead
- polyend.com manual PDFs (Play+ manual, Play_Plus_Essentials_Rev1.pdf, Tracker+ manual draft): 403 Cloudflare with curl and 404 with the fetch tool; no Play+ or Tracker+ manual was read, only the original Tracker v1.6 manual from Polyend's CDN
- bhphotovideo.com lit_files manual PDFs: 403
- https://www.sweetwater.com/sweetcare/articles/polyend-tracker-quickstart-guide/: 403
- cdn.www.elektron.se: connection unreachable (502); used www.elektron.se/media copies of the manuals
- static.roland.com MC-101_eng03_W.pdf, MC-101_Reference_eng02_W.pdf, MC-101_reference_eng01_W.pdf: 403 (MC-101_eng02_W.pdf was read)
- soundonsound.com review URLs returned not found (410) for the slugs synthstrom-audible-deluge, torso-electronics-t-1, roland-mc-707, elektron-syntakt, roland-mc-101, akai-mpc-key-37, polyend-play-plus
- help.telepathicinstruments.com manual pages: 404; support.telepathicinstruments.com: 403; so the order of keys on the Orchid Key knob is unconfirmed
- https://www.native-instruments.com/ni-tech-manuals/kontrol-s-mk3-manual/en/scales: 404 (the /en/scale page was read)
- https://www.juno.co.uk/junodaily/2024/08/07/suzuki-omnichord-om-108-review: 403; the claim that Omnichord chord buttons run in fifths was not verified
- teenage.engineering/guides/op-xy index renders its content with script; sub-pages were read one by one, but button icons are SVG, so some steps (for example tap tempo) are ambiguous in the text
- instructables.com Circle-of-Fifths-MIDI-Device page body is script-rendered; only the truncated structured-data step summaries were readable
