# Modes, holds and reading distance: human factors

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of five run together. Each finding gives the claim, the evidence as read, its source and how sure the agent was. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---


## Summary

Q1: The main controlled evidence is Sellen, Kurtenbach and Buxton (1992). A held foot pedal produced fewer mode errors than keyboard toggling and was faster. A latching pedal was no better than the keyboard, so holding, not the device, matters. Kinesthetic feedback beat a visual cue. Cost: press/release timing errors, about one per person. Springboard (2006) found no significant error difference between held and persistent tool modes, plus an early-release error practice did not remove. Li (2005) traced same-hand mode errors mostly to late presses. Remedies: a short grace window, or keeping the choice for one use after early release. Raskin's definition comes only from secondary sources. Nikon cameras set ISO by hold-button-and-turn-dial, with an optional latch ending on re-press or timeout.
Q2: A thumb button with a finger-turned control matches trackball dragging: errors rose from 3.9% to 17.3% as fingers moved the ball while the thumb pressed or released. The thumb is the steadiest digit, but its force spreads to the fingers. Standards put such a button at the natural thumb position, pressed by flexion, clear of the grip.
Q3: Standards require detents for discrete steps: 15-40 degrees each (30-90 eyes-free), elastic snap, at most 24 positions (12 if unseen). In one study haptic plus visual feedback gave the fewest overshoots; acceleration helps long ranges.
Q4: Minimum text height 16 arcmin (2.3 mm at 50 cm, 2.8 mm at 60 cm); 20-22 arcmin preferred. Knobs need 25 mm between them (50 preferred); button to rotary, 13 mm.

## Findings

1. **Raskin (The Humane Interface, 2000, sec. 3-2), as summarized by Wikipedia: a quasimode is a state kept only while the user makes a constant physical action, so the user cannot forget being in it. The Shift key is his example, and he coined the term in this book. This is a secondary source; the book itself could not be read.** (read; question 1)  
   Evidence: a quasimode is a state in which the user must make some constant physical action ... so that they cannot forget that they are in that mode  
   Source: https://en.wikipedia.org/wiki/The_Humane_Interface

2. **Wikipedia's article on modes gives Raskin's two-part test for modality: the interface's current state is not the user's locus of attention, and the interface executes one of several responses to the same gesture. Quasimodes, also called spring-loaded modes, are modes kept only by a constant user action.** (read; question 1)  
   Evidence: modes that are kept in place only through some constant action on the part of the user  
   Source: https://en.wikipedia.org/wiki/Mode_(user_interface)

3. **Brown University course notes on The Humane Interface (ch. III): quasimodes are kept kinesthetically, so mode errors are few. Transient modes cause fewer errors than non-transient ones. The notes also warn that quasimodes can force awkward hand postures.** (read; question 1)  
   Evidence: due to the constant stimulus of physically maintaining the mode, mode errors are few. Sometimes quasimodes create a game of hand-twister on the keyboard.  
   Source: https://cs.brown.edu/courses/csci0920/2005/bell.raskin.pdf

4. **The Raskin Center pages restate the principle: the physical effort of holding is itself the state indicator, and the Shift key is the canonical quasimode. These are unsigned editorial pages that cite no data.** (read; question 1)  
   Evidence: The physical demand is the state indicator.  
   Source: https://www.raskincenter.org/ideas/modes-are-harmful/

5. **Nielsen (1995) defines a spring-loaded mode as one that lasts only while the user actively keeps it on, and says the risk of forgetting the mode is low. He gives no data.** (read; question 1)  
   Evidence: A spring-loaded mode is one that persists only as long as the user explicitly does something to keep it active  
   Source: https://www.nngroup.com/articles/spring-loaded-modes/

6. **Sellen, Kurtenbach & Buxton (1992, HCI 7(2):141-164) conclude that modes the user holds prevent mode errors better than modes the system keeps. Kinesthetic feedback beat visual feedback on both errors and cognitive load.** (read; question 1)  
   Evidence: we argue that user-maintained mode states prevent mode errors more effectively than system-maintained mode states  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

7. **Sellen et al., Experiment 1: 12 experts and 12 novices used a vi-like editor, switching modes with a held piano sustain pedal or the i/Esc keys, with or without a pink-screen cue. The held pedal cut mode errors (liberal F(1,11)=20.74, p<.001; conservative F(1,11)=13.51). The visual cue also helped (F(1,11)=11.40, p<.003). The switching method explained 11.0-15.6% of variance; visual feedback explained 4.1-4.8%.** (read; question 1)  
   Evidence: approximately three times more variance  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

8. **Sellen et al., Experiment 1: the held pedal was also faster, both in task time (F=25.85, p<.001) and in time to resume after a mode change (F=13.98, p<.001). Visual feedback had no effect on resume time.** (read; question 1)  
   Evidence: kinesthetic was more effective than visual feedback both in terms of reducing errors and in terms of reducing the cognitive load  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

9. **Sellen et al., Experiment 2 (15 experts) compared keyboard, latching pedal and held pedal. Mode errors differed (F(2,28)=25.8, p<.0001). The held pedal beat both others (p<.0001). The latching pedal did not differ from the keyboard (p<.33, conservative). The held pedal was also faster than the latching pedal (p<.013) and the keyboard (p<.002).** (read; question 1)  
   Evidence: it was not the use of a foot pedal per se ... but the fact that actively-sustained feedback was available  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

10. **Sellen et al. predict that latching mechanisms such as Caps Lock produce more mode errors than held ones.** (read; question 1)  
   Evidence: will tend to produce more mode errors  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

11. **The held mode has a cost: synchronization errors, where pedal and keystroke timing mismatched by under 200 ms. There were 18 with the held pedal and 2 with the latching pedal.** (read; question 1)  
   Evidence: just over 1 per person (18 sustained vs 2 latching)  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

12. **11 of 15 experts preferred the held pedal. The most common complaint was that the latching pedal was tiring.** (read; question 1)  
   Evidence: The most common complaint was that the latching foot pedal was very tiring.  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

13. **Sellen et al. recommend held modes for interim (A-B-A) tasks that are frequent but brief, because brief holds do not cause fatigue.** (read; question 1)  
   Evidence: tend to be frequent but temporary. Because they are temporary, the fatigue factor does not become an issue.  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

14. **Hinckley et al., Springboard (CHI 2006): quasimodes keep a mode while a button is held. They suit only temporary modes and should be used sparingly.** (read; question 1)  
   Evidence: only suitable for temporary modes, as users cannot hold a key indefinitely  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/Springboard-CHI-2006.pdf

15. **Springboard lets one held button serve many modes: hold it, pick a tool from a marking menu, apply the tool repeatedly, and release to return to the default. The authors read Sellen's latching-pedal result as showing that active muscle tension is what makes a quasimode work.** (read; question 1)  
   Evidence: the user's active maintenance of muscle tension is the crucial quality of a quasimode  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/Springboard-CHI-2006.pdf

16. **In Springboard pilots, users released the button after picking a tool but before applying it, and practice did not stop this. The fix, SpringOnce, keeps the tool for one use if the button is released right after the tool is picked.** (read; question 1)  
   Evidence: We found this error hard to avoid even after lots of practice.  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/Springboard-CHI-2006.pdf

17. **Springboard results: error rates did not differ significantly (Once 9.6%, Persists 10.2%, Springboard 12.2%, SpringOnce 11.2%). On alternating tasks, Springboard had 17.7% errors and SpringOnce 11.5%; on repeated tasks, Springboard had 6.8%. Springboard, SpringOnce and Once were faster than Persists (p<.05). Preference: Friedman chi2(3)=8.1, p<.05; 7 of 8 and 5 of 8 users chose a spring-loaded variant.** (read; question 1)  
   Evidence: Once 9.6%, Persists 10.2%, Springboard 12.2%, SpringOnce 11.2% (n.s.)  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/Springboard-CHI-2006.pdf

18. **Li, Hinckley, Guan & Landay (CHI 2005), pen mode switching times: button under the non-preferred hand 139 ms, pressure 284 ms, pen barrel button (same hand) 286 ms, eraser end 1277 ms, press-and-hold 1513 ms. The non-preferred-hand button also had the fewest errors.** (read; question 1, 2)  
   Evidence: pressing a button with the non-preferred hand offers the fastest performance  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/Mode-Switching-CHI-2005.pdf

19. **With the same-hand barrel button, 93% of errors entering the mode came from pressing the button late and 7% from releasing it early. A 37 ms grace window would have removed half of them.** (read; question 1, 2)  
   Evidence: 93% of Mode-In errors were caused by late button pressing  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/Mode-Switching-CHI-2005.pdf

20. **Li et al. attribute the non-preferred-hand advantage partly to the two subtasks overlapping in time. The barrel button uses one hand for both subtasks.** (read; question 1, 2)  
   Evidence: partly due to temporal overlap of two subtasks  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/Mode-Switching-CHI-2005.pdf

21. **Surale, Matulic & Vogel (CHI 2017, 36 participants, touch mode switching): two-finger 222 ms, non-preferred hand 311 ms, thumb on the same hand 408 ms, knuckle 500 ms, hard press 568 ms, long press 1244 ms. Seated error rates (4.8-7.5%) did not differ significantly. Errors leaving the mode were 2.4% for the non-preferred hand and 3.1% for hard press, against 0.9% for the thumb.** (read; question 1, 2)  
   Evidence: some evidence that nonpref and hardpress both are more difficult to disengage  
   Source: https://fmatulic.github.io/pubs/CHI2017.pdf

22. **The direct evidence that held modes cause fewer mode errors than toggled ones rests on one paper with two experiments (Sellen 1992), using a foot pedal for text editing. Later hand-button studies (Springboard, Li, Surale) find similar error rates across methods and place the errors at press and release timing. No study was found of a held thumb mode on a musical instrument.** (inferred; question 1)  
   Evidence: Exp. 1: 12 experts + 12 novices; Exp. 2: 15 experts  
   Source: https://research.autodesk.com/app/uploads/2023/03/the-prevention-of-mode.pdf_recnGhCKDmVQoUNXq.pdf

23. **Design implications: use the thumb hold for short, frequent excursions. For longer settings, offer a latch like Nikon's that ends on a second press or a timeout. Add SpringOnce-style behaviour (release right after picking applies the choice once). Add a grace window of roughly 40 ms so wheel steps just before the thumb fully presses still count in the held mode.** (inferred; question 1, 2)  
   Evidence: 37 ms grace window -> 50% of Mode-In errors removed  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/Mode-Switching-CHI-2005.pdf

24. **Manufacturer precedent (Nikon Z 6 / Z 7 reference manual): holding a button while turning a dial is the standard way to change a setting. Hold the ISO (S) button and turn the main command dial to set ISO; the value appears in the shooting display and control panel. Holding the same button and turning the sub-command dial switches auto ISO.** (read; question 1, 2)  
   Evidence: Hold the S button and rotate the main command dial to adjust the camera's sensitivity to light  
   Source: https://onlinemanual.nikonimglib.com/z7_z6/en/06_shooting_controls_02.html

25. **Nikon offers a latching alternative, Custom Setting f6 'Release button to use dial'. With it, the dial adjusts the setting after the button is released. The latch ends on a second press, a half-press of the shutter or the standby timer. It covers the exposure compensation, ISO and other held buttons plus assignable roles. The Z 6III keeps it as f7 and adds Fn1/Fn2. Neither page states a default.** (read; question 1, 2)  
   Evidence: This ends when the button is pressed again, the shutter-release button is pressed halfway, or the standby timer expires.  
   Source: https://onlinemanual.nikonimglib.com/z7_z6/en/09_menu_guide_05_f06.html

26. **MacKenzie, Sellen & Buxton (CHI 1991) tested the closest analogue: a trackball with a thumb button and a ball rolled by the fingers. Trackball errors rose from 3.9% when pointing to 17.3% when dragging (mouse 10.8%, tablet 13.6% when dragging). Movement time rose from 1101 to 1284 ms.** (read; question 2)  
   Evidence: The button on the trackball was operated with the thumb while the ball was rolled with the fingers.  
   Source: https://www.yorku.ca/mack/CHI91.html

27. **MacKenzie et al. trace the drag errors to finger movement of the ball while the thumb pressed or released. The mouse and tablet did better because they separate the button action from the motion.** (read; question 2)  
   Evidence: It was particularly difficult to hold the ball stationary with the fingers while executing a state transition with the thumb.  
   Source: https://www.yorku.ca/mack/CHI91.html

28. **Kabbash, MacKenzie & Buxton (1993) found that trackball dragging needs the thumb and fingers to act independently. Right-hand dragging errors averaged 12.6%, against 3.2% for pointing.** (read; question 2)  
   Evidence: finger-thumb independence was a significant requirement for trackball-dragging  
   Source: https://billbuxton.com/LHfitts.html

29. **Häger-Ross & Schieber (2000) measured how still each digit stays while the others move (stationarity): right thumb 0.994, index 0.967, ring 0.908. Independence (individuation): thumb 0.983, index 0.982, ring 0.907. The thumb is the steadiest digit when the other fingers move, and thumb and index are the most independent digits.** (read; question 2)  
   Evidence: the thumb remained most stationary during instructed movements of other fingers  
   Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC6773164

30. **Olafsdottir, Zatsiorsky & Latash (2004) found that thumb force pulls the fingers along (enslaving): 2.1 times more when the thumb opposes the fingers than when it pushes in parallel with them. When thumb and fingers pushed in parallel, they produced less total force (force deficit).** (read; question 2)  
   Evidence: When acting in opposition to the fingers, the thumb enslaved the fingers 2.1-times more than when acting in parallel  
   Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC2827037

31. **MIL-STD-1472H 5.1.3.4.4: on a trackball rolled by the fingers, the primary button goes at the thumb position and is pressed by the thumb.** (read; question 2)  
   Evidence: the primary actuation button shall be placed near the thumb position and permit thumb actuation  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

32. **MIL-STD-1472H 5.1.3.4.3: buttons near a trackball must be placed so the hand working the ball does not press them by accident.** (read; question 2)  
   Evidence: user hand placement while manipulating the trackball shall not accidentally actuate buttons  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

33. **MIL-STD-1472H 5.19.6.4.2 and 5.19.6.5, handheld devices: buttons should be reachable by the thumb, and open-grip controls should not sit near the edge, where the grip can press them.** (read; question 2)  
   Evidence: should not be located near the edge where they might be inadvertently activated by the user's grip  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

34. **BSR/HFES 100-2026 draft 3.2.7: thumb and finger buttons should be pressed by flexing the digit, not extending it.** (read; question 2)  
   Evidence: be activated with thumb/finger flexion, not extension  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

35. **BSR/HFES 100-2026 draft 3.2.8: buttons on input devices used often need 0.25-1.5 N force and 1.0-6.0 mm travel, and should bear the resting weight of the thumb or finger without triggering.** (read; question 2)  
   Evidence: between 0.25 N and 1.5 N; support the resting weight of the thumb/finger  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

36. **BSR/HFES 100-2026 draft 3.2.10: buttons used for tasks that need long or continuous pressing should have a locking feature.** (read; question 1, 2)  
   Evidence: A locking feature should be provided for buttons on input devices that are used for tasks involving prolonged or continuous button depression  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

37. **MIL-STD-1472H Figure 14, panel push buttons: diameter 19-25 mm bare for the thumb (25 mm gloved) and 10-25 mm for a fingertip. Resistance 2.8-23 N for thumb or palm, 2.8-11 N for a single finger, 1.4-5.6 N for different fingers pressed at the same time. FAA HF-STD-001B gives travel of 3-38 mm for the thumb and 2-6 mm for a fingertip.** (read; question 2)  
   Evidence: thumb bare 19-25 mm; thumb or palm 2.8-23 N  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

38. **MIL-STD-1472H, keypads on portable devices: 5.19.3.6 sets actuating force at 0.3-3.9 N; 5.19.3.8.1 sets centre spacing at 10 mm minimum, 14 mm preferred and 19 mm maximum.** (read; question 2, 4)  
   Evidence: 0.3-3.9 N; 10 / 14 / 19 mm  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

39. **MIL-STD-1472H Figure 23, 5th-percentile male strength: palmar pinch 60 N momentary, 35 N sustained.** (read; question 2)  
   Evidence: palmar pinch 60 N momentary, 35 N sustained  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

40. **FAA flight-deck guidance 6.4.1: knobs are easily turned by accident, especially while another knob is being used. A push or pull action may be combined with a rotary control only if the push or pull does not also turn it (SAE ARP4102). Concentric assemblies should have at most two knobs.** (read; question 2, 3)  
   Evidence: especially susceptible to inadvertent activation, particularly when another knob is being manipulated; provided that axial motion does not cause inadvertent rotary motion  
   Source: https://hfcc.dot.gov/publications/docs/GeneralGuidance/zz_FAA_GeneralGuidanceDoc_Chapter_06_Section_04.html

41. **The planned thumb-holds, fingers-turn scheme has the same geometry as trackball dragging, so expect stray wheel steps just as the thumb presses or releases. Possible mitigations: assign wheel steps near a press or release to the mode that was active when the turn began; require the button to be down a few tens of ms before the held mode takes steps; show the held state on screen.** (inferred; question 2)  
   Evidence: trackball error 3.9% pointing vs 17.3% dragging  
   Source: https://www.yorku.ca/mack/CHI91.html

42. **Button force involves a trade-off. Panel thumb buttons in MIL start at 2.8 N, the HFES range for input-device buttons is 0.25-1.5 N, and the MIL portable keypad range is 0.3-3.9 N. A held thumb button should sit near the low end, with a clear snap, so holding is not tiring but the thumb's resting weight does not press it.** (inferred; question 2)  
   Evidence: between 0.25 N and 1.5 N  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

43. **Placement: put the thumb button where the thumb rests naturally while the fingertips are on the wheel, pressed by flexing the thumb, not at the case edge. Keep at least 13 mm edge to edge from the wheel rim (the FAA/MIL push-button-to-rotary minimum). The standards give no spacing for one hand using both controls at once, so the exact offset needs testing with hand mock-ups.** (inferred; question 2)  
   Evidence: push button to rotary selector: 13 mm (Exhibit 5.4.1.1.3.8)  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

44. **Thumb force spreads to the fingers (enslaving), so if the wheel also has a push switch, pressing the thumb button could press the wheel by accident. Give the wheel's push a higher force, or ignore wheel pushes while the thumb mode is held.** (inferred; question 2)  
   Evidence: enslaved the fingers 2.1-times more  
   Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC2827037

45. **MIL-STD-1472H Table I rates a selector switch, a discrete thumbwheel and a push button 1 (best) for selecting a value in discrete steps. A round knob is rated 1 for continuous setting, coarse adjustment (small diameter) and fine adjustment (large diameter).** (read; question 3)  
   Evidence: Select value in - discrete steps: selector switch 1, discrete thumbwheel 1, push button 1  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

46. **MIL-STD-1472H 5.1.1.1.4 requires controls with detents whenever operation is in discrete steps.** (read; question 3)  
   Evidence: Detent controls shall be selected whenever the operational mode requires control operation in discrete steps.  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

47. **MIL-STD-1472H rotary selector (Figure 6): 15-40 degrees per detent for good performance, or 30-90 degrees when the position must be found by touch. Resistance 115-680 mN·m. At most 24 positions if always visible, 12 if not.** (read; question 3)  
   Evidence: 15°-40° per detent; 30°-90° tactual; 115-680 mN·m; max 24 positions  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

48. **MIL-STD-1472H 5.1.4.1.1.1.4.3: selector resistance must rise and then fall as each position nears, so the control snaps in and cannot stop between positions. The discrete-thumbwheel clause 5.1.4.1.1.3.11.1 uses the same wording.** (read; question 3)  
   Evidence: Switch resistance shall be elastic, build up, then decrease as each position is approached so that the control snaps into position without stopping between adjacent positions.  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

49. **MIL-STD-1472H discrete thumbwheel (Figure 8): diameter 29-75 mm; trough spacing 11-19 mm; width at least 3 mm; depth 3-6 mm; separation at least 10 mm; resistance 1.7-5.6 N; 10 positions. Clause 5.1.4.1.1.3.1 limits thumbwheels to compact digit entry with a readout.** (read; question 3)  
   Evidence: use of thumbwheels for any other purposes is discouraged  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

50. **MIL-STD-1472H continuous thumbwheel (Figure 12): exposed rim 25-100 mm; width 3-23 mm; at least 25 mm apart side by side and 50 mm end to end; resistance at most 3.3 N; a detent at OFF.** (read; question 3)  
   Evidence: rim exposure 25-100 mm; resistance ≤3.3 N  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

51. **MIL-STD-1472H knobs (Figure 10; same values as FAA Exhibit 5.4.1.5.4.1): fingertip grip height 13-25 mm and diameter 10-100 mm; thumb-and-finger encircling grip diameter 25-75 mm. Maximum torque 32 mN·m up to 25 mm diameter, 42 mN·m above.** (read; question 3)  
   Evidence: knob size is relatively unimportant, provided the resistance is low  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

52. **FAA HF-STD-001B discrete thumbwheel: detents are required (5.4.1.5.3.11), and resistance must rise between detents so the wheel cannot rest between them (5.4.1.5.3.12). The exhibit prints the maximum trough spacing as 1.9 mm (0.75 in), which looks like a typo for 19 mm.** (read; question 3)  
   Evidence: Detents shall be provided  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

53. **FAA flight-deck guidance Table 6.4.1.1, rotary controls: settings at least 15 degrees apart; resistance 1.1-3.3 N.** (read; question 3)  
   Evidence: setting separation 15°; resistance 1.1-3.3 N  
   Source: https://hfcc.dot.gov/publications/docs/GeneralGuidance/zz_FAA_GeneralGuidanceDoc_Chapter_06_Section_04.html

54. **Grane (Luleå thesis, 2012), menu selection on a rotary device with a distinct click between items. Overshoots past the target per 10-selection set, in the last set: haptic feedback alone 4.2, graphics alone 0.7, haptic plus graphics 0.1. Haptic alone was significantly slower (p<.001) because users had to count clicks one by one. Combined feedback gave the best accuracy and the lowest workload.** (read; question 3)  
   Evidence: turn errors 4.2 (haptic) / 0.7 (graphic) / 0.1 (haptic+graphic)  
   Source: https://www.diva-portal.org/smash/get/diva2:990419/FULLTEXT01.pdf

55. **Rydström, Broström & Bengtsson (Applied Ergonomics 2012): in-car interfaces worked with a rotary control did better for continuous adjustment and list scrolling.** (read; question 3)  
   Evidence: the interface manoeuvred by a rotary control was better for continuous adjustments and list scrolling  
   Source: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21924702&rettype=abstract&retmode=text

56. **Hinckley et al. (CHI 2002), mouse wheel with 18 felt notches per turn: users either step slowly line by line or flick fast. Acceleration on top of 1 line per notch performed best, mainly by cutting regrip time. A fixed 1 line per notch was tedious over long distances.** (read; question 3)  
   Evidence: senses 18 positions per revolution, each felt by a tactile 'notch'; effectively enhances the control resolution  
   Source: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/Scrolling_CHI02.pdf

57. **Voelker et al. (ITS 2015): physical knobs were on average 20% faster than on-screen knobs, overshot less than the one-touch on-screen knob, and kept their performance when not being looked at. Targets were continuous angles with no detents.** (read; question 3)  
   Evidence: in average 20% faster; retains performance even if they are not in the locus of attention  
   Source: https://almeida.informatik.rwth-aachen.de/publications/voelker2015c.pdf

58. **Emgin et al. (HapTable, IEEE TVCG 2019), on-screen knob on a touch table with simulated detents and 8, 16 or 32 sectors: the type of feedback did not change overshoot rate, completion time or recovery time. Users still rated the haptic knobs more effective (p=0.007) and felt their selection was more accurate (p=0.023).** (read; question 3)  
   Evidence: Type of sensory feedback did not influence overshoot rate  
   Source: https://arxiv.org/pdf/2103.16510

59. **In Emgin et al., overshoot rose with the sector-size factor (8, 16 or 32 sectors) and with shorter angular distance to the target. Reading this as finer detents causing more overshoot is my interpretation.** (inferred; question 3)  
   Evidence: increased overshoot rate (8/16/32 sectors)  
   Source: https://arxiv.org/pdf/2103.16510

60. **Piao et al. (Actuators 2024, 20 trained musicians, vibrato on a knob with force feedback): detents improved pitch accuracy (W=13.0, p=0.007) and stability (p=0.048) over no force feedback. Some participants found the force too strong.** (read; question 3)  
   Evidence: improved pitch accuracy compared to No-FF  
   Source: https://www.mdpi.com/2076-0825/13/11/462

61. **Bourns PEC11R encoder datasheet: no detents or 12, 18 or 24 per turn. Detent torque 30-90 gf·cm, running torque 10-70 gf·cm, rotational life at least 30,000 cycles, optional push switch.** (read; question 3)  
   Evidence: 30 to 90 gf-cm (0.41 to 1.25 oz.-in.)  
   Source: https://www.bourns.com/docs/Product-Datasheets/PEC11R.pdf

62. **30-90 gf·cm is about 2.9-8.8 mN·m. That is under MIL's maximum for continuous knobs over 25 mm (42 mN·m) and 13 to 230 times below MIL's rotary selector range (115-680 mN·m), which is meant for heavy selector switches, not small encoders.** (inferred; question 3)  
   Evidence: 30 to 90 gf-cm  
   Source: https://www.bourns.com/docs/Product-Datasheets/PEC11R.pdf

63. **Snibbe et al. (UIST 2001) designed haptic detents for media browsing (frames, channels) to support use without looking. It is a design paper with no measurements.** (read; question 3)  
   Evidence: enhance the audio feedback, aid navigation  
   Source: https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/HapticTecniquesforMediaControl.pdf

64. **For a 44 mm wheel (rim 138 mm around): 24 detents give 15 degrees and 5.8 mm of rim per step; 18 give 20 degrees and 7.7 mm; 12 give 30 degrees and 11.5 mm, which is in the range for use without looking. 24 or 18 detents fit MIL's 15-40 degrees if the screen confirms each step; use 12 if the wheel must work blind. Add acceleration for long ranges, and show the selection on screen to reduce overshoot.** (inferred; question 3)  
   Evidence: 15°-40° per detent (30°-90° tactual)  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

65. **FAA HF-STD-001B (2016) 5.6.2.5.6.5-.9: preferred text height 20-22 arcmin; minimum 16 arcmin where legibility matters; at least 10 arcmin when reading is not time-critical; maximum 24 arcmin for readable text; up to 45 arcmin for groups of characters read without context.** (read; question 4)  
   Evidence: should be 20 to 22 minutes of arc; shall be 16 minutes of arc  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

66. **FAA HF-STD-001B 5.3.1.7.10: at least 10 arcmin for non-critical information and 16 arcmin for critical information, measured from the longest expected viewing distance, with 22-24 arcmin preferred. This preferred range differs from the 20-22 arcmin in 5.6.2.5.6.5 of the same standard.** (read; question 4)  
   Evidence: 16 min arc for information critical to the task ... with 22-24 min of arc preferred  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

67. **MIL-STD-1472H 5.2.2.20.5: characters on dot-matrix and segmented displays must subtend at least 4.7 mrad (16 arcmin) from the longest expected viewing distance.** (read; question 4)  
   Evidence: shall subtend not less than 4.7 milliradians (16 minutes) of visual angle  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

68. **MIL-STD-1472H 5.17.18.2, information-system displays: characters at least 2.9 mrad (10 arcmin) and preferably at least 4.5 mrad (15 arcmin). Clause 5.2.2.10.3 applies this to small screens and 5.2.2.11.6 to long viewing distances.** (read; question 4)  
   Evidence: not less than 2.9 milliradians (10 minutes) ... should subtend not less than 4.5 milliradians (15 minutes)  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

69. **MIL-STD-1472H 5.4.7.1, labels: minimum 4.4 mrad (15 arcmin, height = distance x 0.004); preferred 5.8 mrad (20 arcmin, distance x 0.006). Table XVIII: 2.3 mm for viewing under 0.5 m, 4.7 mm for 0.5-1.0 m.** (read; question 4)  
   Evidence: 4.4 mrad minimum; 5.8 mrad preferred; <0.5 m: 2.3 mm  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

70. **MIL-STD-1472H: characters whose colour carries meaning need at least 20 arcmin (5.17.25.14); head-up display characters at least 8.1 mrad (28 arcmin).** (read; question 4)  
   Evidence: at least 20 min (colour-critical); 8.1 mrad (HUD)  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

71. **MIL-STD-1472H 5.2.2.11.4: display viewing distance at least 33 cm, preferably at least 50 cm. Clause 5.19.4 defines portable-device displays as under 12.7 cm diagonal.** (read; question 4)  
   Evidence: not less than 33 cm (13 in) and preferably not less than 50 cm (20 in)  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

72. **ISO 9241-3:1992 clause 5.4: preferred character height 20-22 arcmin; minimum 16 arcmin.** (read; question 4)  
   Evidence: Character heights subtending from 20' to 22' are preferred for most tasks. The minimum character height shall be 16'.  
   Source: https://cdn.standards.iteh.ai/samples/16875/4e1bf8a0a2d34083a45e301f1e30884c/ISO-9241-3-1992.pdf

73. **ISO 9241-3:1992 measures character height as cap height (clause 2.8). Design viewing distance is at least 400 mm, or 300 mm in some cases such as soft-key labels on touch screens (clause 5.1).** (read; question 4)  
   Evidence: distance between the top and bottom edges of a non-accented capital letter; shall be no less than 400 mm  
   Source: https://cdn.standards.iteh.ai/samples/16875/4e1bf8a0a2d34083a45e301f1e30884c/ISO-9241-3-1992.pdf

74. **BSR/HFES 100-2026 draft 4.9.1 sets x-height, not cap height: at least 16 arcmin for body text; at least 22 for comfortable reading; below 30; at least 30 when contrast is under 3:1; footnotes down to 12. Note 2 gives 2.3 mm at 500 mm for 16 arcmin. For key legends, 16-18 arcmin gives 2.6 mm at 560 mm.** (read; question 4)  
   Evidence: The minimal x height in body text should be 16 arc minutes; Comfortable, efficient reading requires minimally 22 arc minutes  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

75. **Converted with h = 2d·tan(θ/2): 16 arcmin is 2.33 mm at 500 mm and 2.79 mm at 600 mm (4.65 mrad).** (inferred; question 4)  
   Evidence: The minimum character height shall be 16'.  
   Source: https://cdn.standards.iteh.ai/samples/16875/4e1bf8a0a2d34083a45e301f1e30884c/ISO-9241-3-1992.pdf

76. **Preferred heights converted: 20 arcmin is 2.91 mm at 500 mm and 3.49 mm at 600 mm; 22 arcmin is 3.20 / 3.84 mm; 24 arcmin (FAA maximum and upper preferred) is 3.49 / 4.19 mm.** (inferred; question 4)  
   Evidence: should be 20 to 22 minutes of arc  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

77. **Lower limits converted: 10 arcmin is 1.45 mm at 500 mm and 1.75 mm at 600 mm; 12 arcmin is 1.75 / 2.09 mm; 15 arcmin is 2.18 / 2.62 mm.** (inferred; question 4)  
   Evidence: not less than 2.9 milliradians (10 minutes)  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

78. **Larger heights converted: 28 arcmin is 4.07 mm at 500 mm and 4.89 mm at 600 mm; 30 arcmin is 4.36 / 5.24 mm; 45 arcmin is 6.55 / 7.85 mm.** (inferred; question 4)  
   Evidence: 45 arcmin maximum (non-contextual groups)  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

79. **MIL label rules converted: distance x 0.004 gives 2.0 mm at 500 mm and 2.4 mm at 600 mm; distance x 0.006 gives 3.0 mm and 3.6 mm.** (inferred; question 4)  
   Evidence: 4.4 mrad minimum; 5.8 mrad preferred  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

80. **In pixels, assuming a 2.4-inch 320x240 panel (166.7 ppi, 0.152 mm pitch), cap height: 16 arcmin is 15.3 px at 50 cm and 18.3 px at 60 cm; 20 arcmin is 19.1 / 22.9 px; 22 arcmin is 21.0 / 25.2 px. Results change in proportion to the actual pixel pitch.** (inferred; question 4)  
   Evidence: 20' to 22' are preferred; minimum 16'  
   Source: https://cdn.standards.iteh.ai/samples/16875/4e1bf8a0a2d34083a45e301f1e30884c/ISO-9241-3-1992.pdf

81. **Because the HFES draft sets x-height, its 16 arcmin minimum is stricter than the ISO/FAA cap-height minimum. Assuming x-height is about 0.7 of cap height, as in typical sans-serif fonts (not from a source read here), it equals about 23 arcmin of cap height: about 3.3 mm at 500 mm.** (inferred; question 4)  
   Evidence: The minimal x height in body text should be 16 arc minutes  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

82. **FAA HF-STD-001B Exhibit 5.4.1.1.3.8 (the same as MIL-STD-1472H Table III), minimum edge-to-edge spacing between different controls, one bare hand: push button to rotary selector 13 mm; push button to continuous or discrete thumbwheel 13 mm; toggle to rotary selector 19 mm; continuous to discrete thumbwheel 19 mm; rotary selector to continuous thumbwheel 25 mm.** (read; question 4)  
   Evidence: push button - rotary selector: 13 mm; rotary selector - continuous thumbwheel: 25 mm  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

83. **FAA HF-STD-001B Exhibit 5.4.1.5.4.1 (the same as MIL-STD-1472H Figure 10), knob separation: one hand, one knob at a time, 25 mm minimum and 50 mm optimum; two hands at once, 50 mm minimum and 125 mm optimum.** (read; question 4)  
   Evidence: one hand individually 25 mm min, 50 mm optimum  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

84. **FAA HF-STD-001B Exhibit 5.4.1.5.1.5, rotary selector separation: one hand in random order, 25 mm minimum and 50 mm preferred; two hands, 75 mm minimum and 125 mm preferred.** (read; question 4)  
   Evidence: one hand random 25 mm / 50 mm  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

85. **FAA flight-deck guidance Table 6.4.1.1, rotary controls: centre-to-centre spacing 25 mm minimum, 51 mm preferred.** (read; question 4)  
   Evidence: 25 mm minimum, 51 mm preferred  
   Source: https://hfcc.dot.gov/publications/docs/GeneralGuidance/zz_FAA_GeneralGuidanceDoc_Chapter_06_Section_04.html

86. **FAA HF-STD-001B Exhibit 5.4.1.5.8.1, push-button separation: single finger 13 mm minimum and 50 mm preferred; single finger in sequence 6 mm and 13 mm; different fingers 6 mm and 13 mm; thumb or palm 25 mm and 150 mm. Diameter: fingertip 9.5-25 mm, thumb or palm at least 19 mm.** (read; question 4)  
   Evidence: single finger 13 / 50 mm; thumb or palm 25 / 150 mm  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

87. **MIL-STD-1472H Figure 14 repeats these push-button separations (bare single finger 13 mm minimum, 50 mm preferred; 25 mm gloved; sequential and different fingers 6/13 mm; thumb or palm 25/150 mm). Its resistance range for different fingers, 1.4-5.6 N, is footnoted 'actuated at same time'.** (read; question 4)  
   Evidence: single finger bare 13 mm min, 50 mm preferred; thumb/palm 25 / 150 mm  
   Source: https://everyspec.com/MIL-STD/MIL-STD-1400-1499/download.php?spec=MIL-STD-1472H.057041.pdf

88. **FAA HF-STD-001B thumbwheel spacing: discrete thumbwheels at least 10 mm apart; continuous thumbwheels at least 25 mm side by side and 50 mm end to end (add 25 mm with gloves). MIL-STD-1472H Figure 19: slide switches worked at the same time by different fingers, 16 mm minimum and 19 mm optimum.** (read; question 4)  
   Evidence: discrete thumbwheel separation ≥10 mm; continuous A ≥25 mm, B ≥50 mm  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

89. **Applied to this instrument: a push button next to the 44 mm wheel should have its edge at least 13 mm from the wheel rim. Two buttons pressed by the thumb should be at least 25 mm apart; buttons pressed in sequence by one finger, or by different fingers, at least 6 mm (13 mm preferred). A portable-keypad pattern allows 10 mm centre spacing (14 mm preferred). None of these standards covers one hand holding one control while turning another.** (inferred; question 4)  
   Evidence: push button - rotary selector 13 mm; thumb or palm 25 mm  
   Source: https://rosap.ntl.bts.gov/view/dot/71693/dot_71693_DS1.pdf

## Could not read

- https://www.oreilly.com/library/view/humane-interface-the/0201379376/0201379376_ch03.html - HTTP 403. Raskin's own chapter 3 text on quasimodes was not read; his definition comes from secondary sources.
- https://ubiquity.acm.org/article.cfm?id=342022 - HTTP 403 (Raskin article in ACM Ubiquity)
- https://wiki.mozilla.org/UsabilityDesignPatterns/Quasimode - bot check returned Access Denied
- Google Books API (The Humane Interface) - HTTP 429, quota exceeded
- https://archive.org/details/humaneinterfacen0000rask - restricted lending item; search inside not available; no workaround attempted
- https://webstore.ansi.org/preview-pages/ISO/preview_ISO+9241-303-2011.pdf - Cloudflare challenge page
- https://cdn.standards.iteh.ai/samples/36378/82cabc0e035c4e208123729e50ae4820/SIST-EN-ISO-9241-303-2012.pdf - sample ends before clause 5.5.4, so the ISO 9241-303:2011 character-height requirement was not read (full standard is paywalled)
- https://onlinelibrary.wiley.com/doi/10.1155/2012/787469 - HTTP 403 (Grane & Bengtsson 2012 article; the author's thesis was used instead)
- https://link.springer.com/10.1111/opo.13170 - redirected to a login page
- https://www.frederickerber.de/publications/osi_interaction2016.pdf - HTTP 503 / connection failure
- https://billbuxton.com/chunking.html - HTTP 404
- Øvergård et al. 2007, 'Knobology in use', Ergonomics 50(5) - not retrieved
