# Motor-made feel for the wheel

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of five run together. Each finding gives the claim, the evidence as read, its source and how sure the agent was. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---


## Summary

Motor-made detents are proven in shipped products. The hard parts are small motors with very little cogging, tuning the feel, and power. Shipped examples: the BMW/Immersion iDrive knob (2001, built by Alps, used '$2.50 motors' with a skewed rotor; its haptics were dropped in March 2007 and no reason was published); Native Instruments' S4 MK3 haptic jog wheels (2018, $899); Melbourne Instruments' Roto-Control (2025, 8 motor knobs, needs a 5 V 15 W supply, cannot run on USB power alone). RAFI and Alps market programmable rotary haptics but publish no specs.

SmartKnob uses a 32 mm hollow-shaft gimbal motor (OT-EM3215, 15 mm tall with magnet, 7 pole pairs, about 8 Ω), a TMC6300 driver, an MT6701 14-bit sensor (10 mA, no sleep mode) and an ESP32, with a voltage-mode loop of about 1 kHz. A detent is a spring pulling toward the nearest detent centre, with a snap threshold; an end stop is a stiffer spring. Demo settings run from 1° detents (360 per turn) to 60°. No power figures are published.

For a 44 mm wheel, a 32 mm motor 13–16 mm tall gives 25–40 mN·m continuous. Mechanical encoder detents are about 3–9 mN·m. My estimate: 0.25–0.6 W while clicking at 10 mN·m, near zero at rest, and watts while a hand pushes against an end stop. People can feel about 0.13 mN·m of ripple at a 2.8° period, so a truly smooth mode needs a motor with almost no cogging.

Evidence on how people like it: knobs rendered by a motor matched real ones acceptably, but the detented ones matched less well. Detents improved accuracy in music tasks, and reviews are positive. I found no blind side-by-side test against mechanical detents.

## Findings

1. **How SmartKnob works: a brushless gimbal motor plus a magnetic encoder give closed-loop torque control. The feel of detents and end stops is made entirely in software and can be changed while it runs.** (read; question 1)  
   Evidence: 'closed-loop torque feedback control, making it possible to dynamically create and adjust the feel of detents and endstops'  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/README.md

2. **The motor is the Wanzhida/Oncetop OT-EM3215D2450Y1R, sold by SparkFun as ROB-20441. It has a 32 mm rotor and a 5.9 mm hollow shaft, and stands 15 mm tall with the sensor magnet (12.75 mm without it); the rotor itself is 9 mm tall. The README calls it the lowest-cogging off-the-shelf motor they have found.** (read; question 1)  
   Evidence: '15mm overall height (including magnet), 12.75mm height w/o magnet, 9mm rotor height'; 'low/zero cogging'  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/README.md

3. **The project wiki gives the target motor's electrical spec: 32 mm outside diameter, 5.9 mm bore, 14 poles (7 pole pairs), 12 slots, about 8 Ω between U and V, 273 KV (not tested). It calls near-zero cogging 'very rare'. A German retailer lists the same SparkFun part as having 8 magnet poles and weighing 39 g, which conflicts with the wiki's 14 poles.** (read; question 1)  
   Evidence: '14 poles (7 pole-pairs), 12 slots, U-V coil resistance around 8 ohms ... 273KV (untested)'; 'essentially zero cogging torque (this is a very rare attribute...)'  
   Source: https://github-wiki-see.page/m/scottbez1/smartknob/wiki/Motor-Status

4. **SparkFun's ratings for ROB-20441: 7.4 V rated (6–8 V), start torque 320 g·cm (about 31 mN·m) at a 0.8 A starting current, 0.11 A no-load current, price $45.95.** (read; question 1)  
   Evidence: Start torque 320 g·cm; starting current 0.8 A; no-load 0.11 A; $45.95  
   Source: https://www.sparkfun.com/products/20441

5. **The motor driver is the TMC6300: 2–11 V supply, up to 1.2 A RMS, 3×3 mm QFN package. SparkFun's board documentation gives 7 mA operating current, 30 nA standby and a 2 A maximum load.** (read; question 1)  
   Evidence: 'VIN: 2.0V to 11.0V'; operating current 7 mA; standby current 30 nA; README: 'Up to 1.2A RMS', 'Tiny (3x3mm QFN)'  
   Source: https://docs.sparkfun.com/SparkFun_Three_Phase_Motor_Driver-TMC6300/hardware_overview

6. **The angle sensor is the MT6701, a Hall-effect sensor with 14-bit resolution. It draws 10 mA, has ±0.5° integral nonlinearity, 0.01° rms transition noise and a 1 µs propagation delay, needs the magnet within 2 mm, and has no sleep mode. The README warns that this may not suit battery-powered devices.** (read; question 1)  
   Evidence: Idd 10.0 mA typ; INL ±0.5°; TN 0.01 °rms; TDelay 1 µs; air gap max 2.0 mm. README: 'No power-down or low-power options - may not be ideal for battery-powered devices'  
   Source: https://voltiq.ru/datasheets/MT6701.pdf

7. **Cheaper sensors failed in SmartKnob. The TLV493D is noisy, and its analogue-to-digital converter locks up: half of the units tested did so. The AS5600 is noisier still.** (read; question 1, 3)  
   Evidence: '2 of them (50%) regularly exhibit this lockup behavior within a minute or two of use'  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/README.md

8. **Other hardware: an ESP32-PICO-V3-02 microcontroller; a round 240×240 GC9A01 screen under a 39.5 mm watch glass that turns with the rotor; presses sensed by surface-mount resistors used as strain gauges on a flexing circuit board; 8 side-firing RGB LEDs; power and data over USB-C at 5 V.** (read; question 1)  
   Evidence: 'PCB flexure and SMD resistors used as strain gauges for press detection'; 'USB-C (2.0) connector for 5V power'  
   Source: https://github.com/scottbez1/smartknob

9. **How detents are made: a PID controller on the angle error from the current detent centre. Once the angle passes width × snap_point, the centre moves on by one detent. A dead zone of min(20% of width, 1°) is ignored, and the D term is scaled with detent width. End stops use the same law with a separate, stiffer gain whenever the knob is at its minimum or maximum and pushing outward. Return-to-centre is a range with min = max = 0.** (read; question 1)  
   Evidence: 'motor.PID_velocity.P = out_of_bounds ? config.endstop_strength_unit * 4 : config.detent_strength_unit * 4;'  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/firmware/src/motor_task.cpp

10. **Control loop: each pass runs motor.loopFOC() and then delay(1), so the loop runs at about 1 kHz at most. It is voltage-mode with no current sensing, a 5 V supply and a 5 V voltage cap for this motor (P = 4, D = 0.04). Torque is cut above 60 rad/s. The button-press 'click' is the motor kicking forward then back for 3 loop passes each way.** (read; question 1)  
   Evidence: '#define FOC_VOLTAGE_LIMIT 5', 'FOC_PID_P 4', 'FOC_PID_D 0.04'; motor_task.cpp: 'delay(1);', 'driver.voltage_power_supply = 5;', 'if (fabsf(motor.shaft_velocity) > 60)'  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/firmware/src/motors/wanzhida_once_top.h

11. **Detents per turn in the demo settings: 'Fine values / With detents' uses 1° steps (360 per turn, range 0–255); 'Coarse values / Strong detents' uses 32 positions of 8.23°; 'On/off' uses 60°; 'Magnetic detents' puts detents only at chosen positions. The firmware sets no hard limit, and the 14-bit sensor gives about 45 counts per 1° detent.** (read; question 1)  
   Evidence: 'Fine values\nWith detents': width 1°, 0–255; 'Coarse values\nStrong detents': 0–31, 8.225806452°  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/firmware/src/interface_task.cpp

12. **How crisp it is: the designer says fine detents give a click but little restoring torque, and that raising the gain for fine detents causes instability from sensor noise. Cogging also spoils the free-spinning mode and very fine or weak detents.** (read; question 1, 3)  
   Evidence: 'you at least still get a haptic click as you pass each detent'; 'not much restorative torque or spring action'; 'strange or even unstable behavior due to sensor noise/error'. README: 'you won't be able to get completely smooth rotation when virtual detents are turned off'  
   Source: https://hackaday.com/2022/03/13/haptic-smart-knob-does-several-jobs

13. **Noise: no acoustic figure is published. The documented noise problem is sensor noise amplified by the D term, which you can hear and feel as a hum or buzz.** (read; question 1)  
   Evidence: 'audible (and tactile) humming/buzzing'  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/README.md

14. **Cost and status: the author guesses under $200 in parts and does not recommend it for general use. Makerfabs sells an assembled, battery-powered version for $69, which adds a battery charger and back-EMF protection and notes that finding a suitable motor is hard.** (read; question 1)  
   Evidence: '$69.00 (SKU: MTKNOB1)'; 'Sourcing proper BLDC motor, which is somewhat difficult.'; 'battery charger/counter electromotive force protection'. README: 'Probably less than $200 in parts?'; 'Not recommended for general use'  
   Source: https://www.makerfabs.com/matouch-smartknob-assembled.html

15. **Motor supply is a recurring problem: the project's issue 'Motor out of stock' has hundreds of comments.** (read; question 1, 3)  
   Evidence: '#16: Motor out of stock' (priority: high), listing shows 447 comments  
   Source: https://github.com/scottbez1/smartknob/issues?q=is%3Aissue+noise

16. **A simplified 2026 SmartKnob variant moves the display off the knob, so the motor no longer needs a hollow shaft and many more motors fit. My inference: the instrument's separate 2.4-inch screen means its wheel motor does not need a hollow shaft either.** (read; question 1, 3)  
   Evidence: 'greatly broadens the range of compatible motors, since they no longer need a hollow shaft'  
   Source: https://hackaday.com/2026/01/10/simplifying-the-smartknob

17. **Power draw (my estimate; nothing is published). Using SparkFun's start figures (31 mN·m at 7.4 V × 0.8 A ≈ 5.9 W, with power rising as torque squared): a 10 mN·m detent peak costs about 0.6 W and 20 mN·m about 2.4 W. Resting on a detent centre needs almost no motor power, plus about 17 mA for sensor and driver.** (inferred; question 1)  
   Evidence: 320 g·cm start torque at 0.8 A, 7.4 V  
   Source: https://www.sparkfun.com/products/20441

18. **BMW iDrive (2001, 7 Series): Immersion designed the haptic 'profiles' (detents, hard stops, 'hills'), sent per screen over CAN to the knob unit. A belt drove the knob from the motor, and ALPS made the knob cap and shell.** (read; question 2)  
   Evidence: 'Haptic profiles contain instructions for detents, hard stops, 'hills,' and other touch-sensitive responses.'; 'the belt wraps around the drive spindle, which is directly mounted to the motor shaft.'  
   Source: https://www.electronicdesign.com/technologies/industrial/boards/article/21760094/can-bmws-idrive-pass-its-road-test-now

19. **iDrive cost and build: Immersion aimed at a cheap, robust system using $2.50 motors, with a skewed rotor to remove cogging (detent torque). Alps did mass production, and the Motorola processor was the most expensive part.** (read; question 2, 3)  
   Evidence: '$2.50 motors'; skewed rotor removes detent torque; 'Mass production is being handled by Alps Electric.'  
   Source: https://www.just-auto.com/?p=4655

20. **BMW removed the haptic feedback from the iDrive controller with the March 2007 update (CCC Update 1). No official reason was given.** (read; question 2, 4)  
   Evidence: 'it removes the haptic feedback from the iDrive controller'  
   Source: https://en.wikipedia.org/wiki/IDrive

21. **Alps Alpine says its rotary tactile device was the world's first in cars. At CES 2026 it showed cockpit controls with motorised haptics, including knobs with variable resistance. No specs or prices are given.** (read; question 2)  
   Evidence: (translated) 'The switches and controls from Alps Alpine provide motorized haptic feedback.'; 'Rotary knobs can react with varying degrees of ease or resistance.' Alps site: 'Rotary type tactile device delivered the world's first tactile sensation device for automobiles.'  
   Source: https://heise.de/-11132159

22. **RAFI Smart Encoder (industrial, medical, agricultural, construction): clicks, torque, end stops and return-to-centre are all set in software. It publishes no actuator type, torque, size, power or price.** (read; question 2)  
   Evidence: 'Clicks, torque, end stops, and return to center can be flexibly configured and programmed via software.'  
   Source: https://www.rafi-group.com/fileadmin/user_upload/Bilder/2_HMI/Agritechnica/Flex_Knob/260211-One-Pager-Smart-Encoder-EN-WEB.pdf

23. **Grayhill's 'haptic' encoders offer up to 32 positions and a 1-million-turn rating with a custom feel. The page says nothing about a motor, so they appear to be fixed mechanical feel, not programmable.** (inferred; question 2)  
   Evidence: 'up to 32 detent and non-detent positions'; 'a minimum rating of 1 million turns'  
   Source: https://grayhill.com/featured-products-premium-haptic-encoders/

24. **Car supplier patent (GHSP): a vehicle selector dial whose stepper motor makes 'magnetic detents' that change with the selected menu category.** (read; question 2)  
   Evidence: 'a magnetic detent 140 that is perceived in a tactile sense by the user'  
   Source: https://patents.google.com/patent/US10705616

25. **Native Instruments Traktor Kontrol S4 MK3 (2018, $899): motorised 'Haptic Drive' jog wheels about 12 cm across. Hot cues are felt as a slight dent, and motor strength is set on the controller. Reviewers loved them.** (read; question 2, 4)  
   Evidence: 'die Hotcue-Marker erzeugen auf den Fingern das Gefühl einer leichten Delle'; 'Die Haptic Drives funktionieren großartig'. CDM: 'USD/EUR 899', 'these wheels feel great'  
   Source: https://www.bonedo.de/artikel/native-instruments-traktor-kontrol-s4-mk3-test/

26. **S4 MK3 feedback paths (pre-release description): vibration through the top plate and adjustable torque at the rim.** (read; question 2)  
   Evidence: 'Vibratory feedback is transmitted through the top plate'; 'adjustable torque feedback through the sides of the jogwheel'  
   Source: https://djtechtools.com/2018/10/01/kontrol-s4-mk3s-haptic-drive-jog-wheels-what-we-know-so-far/

27. **The S4 MK3 must have its power supply; the earlier MK1/MK2 could run from USB alone. Mixxx calls its own Haptic Drive support beta, with unknown long-term effects on the controller.** (read; question 2, 3)  
   Evidence: 'Traktor Kontrol S4 MK3': 'Required'; MK1/MK2: 'Optional'. Mixxx: 'there is no guarantee on the long term effect to the controller'  
   Source: https://support.native-instruments.com/support/solutions/articles/69000879997-which-ni-hardware-devices-require-a-power-supply-

28. **Melbourne Instruments Roto-Control: 8 motorised, touch-sensitive knobs using 'brushless drone motors' with contactless optical sensors, rated for over 50 million cycles. Settings include end stops with a centre notch, stepped positions from a few to dozens, and adjustable haptic strength. Reviewers call it practically silent. It runs from a 5 V 15 W USB-C supply, not USB bus power. Price £359–389 / $399–449.** (read; question 2)  
   Evidence: 'the motorised encoders cannot be powered from USB alone'; 'practically silent'; '£389 including VAT'. Adorama: 'Lifetime rating in excess of 50 million cycles'; 'USB-C 5V (15W)'. MagneticMag: 'anywhere from a handful of positions to dozens'  
   Source: https://www.soundonsound.com/reviews/melbourne-instruments-roto-control

29. **DJ motorised platters: these emulate turntables rather than render detents. The Rane Twelve uses a 5.0 kgf·cm (about 490 mN·m) direct-drive motor with a torque switch. The Denon SC6000M has an 8.5-inch platter on a brushless DC motor with light/heavy torque and runs from mains power. The Pioneer DDJ-REV7 has a 7-inch motorised jog wheel with low/high torque.** (read; question 2)  
   Evidence: 'High Torque Direct Drive Platter: A 5.0 kgf-cm motor turns this aluminum platter'; Denon: 'brushless DC electric motor', 'light/heavy torque range adjustment'  
   Source: https://cdn.inmusicbrands.com/rane/twelve/Twelve-UserGuide-v1.2.pdf

30. **Logitech MagSpeed wheel (a battery mouse): an electromagnetic wheel that switches between ratchet clicks and free spin, with click force adjustable in software. Logitech's patent uses electro-permanent magnets, which need power only to switch, and also claims a programmable number of clicks per turn.** (read; question 2, 3)  
   Evidence: 'the power through the coil 116 can be shut off and the EPM 114 maintains its newly established magnetic field intensity'; 'provide and/or adjust a number of ratchets ... per turn'. Logitech: 'precise enough to stop on a pixel and quick enough to scroll 1,000 lines per second'  
   Source: https://patents.google.com/patent/US12032760B2/en

31. **Clicks made by vibration rather than torque: Apple Watch's Digital Crown uses its Taptic Engine to fake clicks. The Surface Dial vibrates every 10° by default, and Microsoft advises turning vibration off below 5° steps because it gets uncomfortable. Neither can make true resistance or end stops.** (read; question 2, 3)  
   Evidence: 'we recommend disabling haptic feedback when the rotation resolution is set to less than 5 degrees'; 'the user experience can get uncomfortable'. Apple: 'offering a more mechanical and responsive feel'  
   Source: https://learn.microsoft.com/en-us/windows/apps/design/input/windows-wheel-interactions

32. **TorqueTuner, a musical research module (NIME 2020): a NEMA 17 stepper (45 N·cm holding torque, 2 A) with a 3600 PPR magnetic encoder and an ESP32 running a 1 kHz haptic loop, powered by a LiPo boosted to 12 V. A fresh battery lasted 15 minutes in the turntable mode. The authors suggest switching the motor off when touch sensing shows no hand on it.** (read; question 2, 3)  
   Evidence: 'holding torque of 45 Ncm and a rated current draw of 2A'; 'A haptic update procedure running a 1 kHz'; 'a fresh battery was discharged in 15 minutes'  
   Source: https://zenodo.org/records/4813359/files/nime2020_paper52.pdf?download=1

33. **A brake instead of a motor (DAFx 2021 audio-effects knob): an electromagnetic clutch can make detents and end points but cannot push back actively. Parts cost under €40, under €10 at scale; it uses less power than a DC motor; its PWM runs at 62.7 kHz to avoid audible noise.** (read; question 2, 3)  
   Evidence: 'hardly exceeds 40 Euros ... within 10 Euros'; 'Power consumption is also reduced compared to DC motors'; 'The main shortcoming of our system is the lack of active force feedback'  
   Source: https://dafx2020.mdw.ac.at/proceedings/papers/DAFx20in21_paper_6.pdf

34. **Brake versus motor, from Interval Research's media-control haptics work: brakes are always stable, cheaper and use less power, but cannot correct position errors. The authors call power the greatest challenge for portable haptic devices.** (read; question 2, 3)  
   Evidence: 'Since brakes can only remove energy from a system, stability is guaranteed'; 'power requirements are the greatest challenge, particularly for portable displays'  
   Source: https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/HapticTecniquesforMediaControl.pdf

35. **Motor option, industrial: maxon EC 32 flat 15 W. Ø32 mm, about 13.8–15.9 mm long by the drawing, 57 g, 4 pole pairs. Continuous torque 24.5–25.5 mN·m, stall 68–85 mN·m, torque constant 22.4–92.8 mN·m/A, rotor inertia 35 g·cm². Thermal resistance 10.8 K/W (housing to air) + 4.99 K/W (winding to housing). Cogging is not stated.** (read; question 3)  
   Evidence: 'EC 32 flat ∅32 mm, brushless, 15 watt'; nominal torque 24.5–25.5 mNm; rotor inertia 35 gcm²; 10.8 K/W, 4.99 K/W  
   Source: https://www.maxongroup.com/medias/sys_master/root/8882562662430/EN-21-292.pdf

36. **Motor option, industrial: Faulhaber 3216 BXT R, a flat outer-rotor motor. Ø32 mm, drawing lengths 12.4 and 16 mm (18.3 mm max), 57.9 g, 7 pole pairs. Continuous torque 39.5–41 mN·m, torque constant 13.8–35.8 mN·m/A, resistance 0.55–3.26 Ω, rotor inertia 18.3 g·cm². Cogging is not stated.** (read; question 3)  
   Evidence: 'Nenndrehmoment 39,5 40 41 mNm'; 'Drehmomentkonstante 13,8 18 35,8 mNm/A'; 'Rotorträgheitsmoment 18,3 gcm²'; 'Polpaarzahl 7'  
   Source: https://docs.rs-online.com/8fa8/0900766b816d30df.pdf

37. **Torque benchmark: a common 12 mm mechanical encoder (Bourns PEC11R) has 30–90 gf·cm of detent torque (about 2.9–8.8 mN·m), is rated for 30,000 cycles, and is specified to 60 RPM. A university rig that convincingly rendered real knobs offered detent strengths from 0 to 15 mN·m.** (read; question 3)  
   Evidence: 'Detent ..30 to 90 gf-cm (0.41 to 1.25 oz.-in.)'; 'Rotational Life....30,000 cycles min.'  
   Source: https://www.bourns.com/docs/Product-Datasheets/PEC11R.pdf

38. **Reference lab rig (Swindells et al.): a Maxon RE40 motor, 181 mN·m continuous at a 5,000 Hz update rate, 640,000-count encoder, 70 mm knob caps. It rendered up to 32 detents per turn with 'low perceived instability', against real knobs that included a 12-click receiver selector and a 30-click car radio volume knob.** (read; question 3, 4)  
   Evidence: 'The haptic knob delivers 181 mNm of continuous torque at a 5,000 Hz update rate'; 'Detent (click) amplitude 0 → 15 mNm'; '12 clicks/360°'; '30 clicks/360°'  
   Source: https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/Designing_for_Feel_Contrasts_between_Human_and_Automated_Parametric_Capture_of_Knob_Physics.pdf

39. **How small a torque ripple people can feel (Tan et al. 2008, turning a rotary switch): the threshold falls from 8.64 to 0.13 mN·m as the ripple period shrinks from 180° to 2.8°, and is as low as 0.08 mN·m at 200 Hz. My inference: a truly smooth mode needs cogging and ripple below about 0.1–0.2 mN·m; fine clicks need very little torque to be felt; control-loop buzz around 100–300 Hz is easy to feel.** (read; question 3)  
   Evidence: 'varied from 8.64 to 0.13 N·mm ... as spatial frequency increased from 0.006 to 0.357 cycle/degree'; 'minimum of 0.08 N·mm at 200 Hz'  
   Source: https://engineering.purdue.edu/~hongtan/pubs/PDFfiles/J38_Tan_etal_ToH2008.pdf

40. **Cogging and fine clicks (my calculation): a 12-slot, 14-pole motor like the OT-EM3215 cogs every 360/LCM(12,14) = 4.29°. That falls right in a fine-click range (3–8°) and can beat against the virtual detents unless the motor has near-zero cogging, a skewed rotor (as the iDrive used), or cogging compensated in firmware.** (inferred; question 3)  
   Evidence: '14 poles (7 pole-pairs), 12 slots'  
   Source: https://github-wiki-see.page/m/scottbez1/smartknob/wiki/Motor-Status

41. **Smooth, 12 clicks and fine clicks are just three parameter sets on one motor: SmartKnob's demos switch between free spin, coarse 32-step, 60° and 1° detents on the same hardware. A 12-click mode is a 30° detent width.** (inferred; question 3)  
   Evidence: Configs 'Unbounded\nNo detents', 'Coarse values\nStrong detents' (8.2258°), 'On/off' (60°), 'Fine values\nWith detents' (1°)  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/firmware/src/interface_task.cpp

42. **Height under the wheel (my estimate): proven 32 mm-class motors are 12.75–16 mm tall (EM3215 is 15 mm with magnet, the maxon is about 14–16 mm, the Faulhaber 12.4–16 mm). The sensor magnet sits within 2 mm of the sensor. With the wheel fixed to an outer rotor, as SmartKnob fixes its glass, the stack under the wheel top is roughly 17–21 mm.** (inferred; question 3)  
   Evidence: '15mm overall height (including magnet), 12.75mm height w/o magnet'  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/README.md

43. **Power per click torque (my calculation, from datasheet torque constants and resistances; copper loss = (T/kM)²·R). At 10 mN·m peak: Faulhaber 3216 (24 V winding) about 0.25 W, maxon EC 32 flat (24 V) about 0.57 W, OT-EM3215 about 0.6 W. At 20 mN·m: about 1.0, 2.3 and 2.4 W. Averaged over a detent while turning, probably about half of peak; at rest on a detent centre, close to zero.** (inferred; question 3)  
   Evidence: kM 35.8 mNm/A, R 3.26 Ω (3216 W024); maxon 24 V: 49 mNm/A, 13.8 Ω  
   Source: https://docs.rs-online.com/8fa8/0900766b816d30df.pdf

44. **Heat (my calculation from maxon's thermal data): about 16 K of winding rise per watt in free air. A hand holding the wheel against an end stop at 2–3 W for minutes gives roughly +30–45 K. Normal clicking (0.1–0.3 W average) gives a few kelvin. A firmware limit on end-stop hold time and torque is advisable.** (inferred; question 3)  
   Evidence: Thermal resistance housing-ambient 10.8 K/W; winding-housing 4.99 K/W; thermal time constant motor 120 s  
   Source: https://www.maxongroup.com/medias/sys_master/root/8882562662430/EN-21-292.pdf

45. **Idle power and switching it off (my inference): the MT6701 (10 mA) and TMC6300 (7 mA) draw about 60–85 mW together and the MT6701 has no sleep mode. So cut its power with a load switch, put the driver in standby (30 nA), and wake on touch, as TorqueTuner proposes and Roto-Control's touch-sensitive knobs suggest.** (inferred; question 3)  
   Evidence: 'capacitive touch sensing ... allows for disabling the actuator when there is no user interaction'  
   Source: https://zenodo.org/records/4813359/files/nime2020_paper52.pdf?download=1

46. **Battery cost of a click by vibration, for comparison: TI measured 52.6 mA average over a 40 ms LRA click, about 2 million clicks per 1200 mAh, roughly 8 mJ per click by my arithmetic. A motor detent click at 10 mN·m is about 0.3 W for about 30 ms, also around 10 mJ, so it is the same order of magnitude.** (inferred; question 3)  
   Evidence: Table 2-1: LRA 52.6 mA mean, 40 ms window, 2053232 max clicks (1200-mAh)  
   Source: https://www.ti.com/lit/an/sloa194a/sloa194a.pdf

47. **Control loop rates actually used: SmartKnob about 1 kHz; TorqueTuner 1 kHz; the UBC lab rig 5 kHz; another student knob commutates at 20 kHz. Recommended PWM is about 20 kHz (SimpleFOC rule of thumb; 30 kHz is the ESP32 default) and 62.7 kHz in the DAFx knob, both to keep it inaudible.** (read; question 3)  
   Evidence: 'The rule of thumb is to stay around 20kHz.'; ESP32 default 30kHz. Larson: 'Motor commutation is handled via timer interrupts firing at 20 kHz.'  
   Source: https://docs.simplefoc.com/bldcdriver6pwm

48. **Where the loop should run: iDrive ran each screen's haptic profile in the knob's own controller, commanded over CAN. Interval Research found it best to keep the dynamic model on the haptic controller for low latency. iDrive owners complained of lag with long lists.** (read; question 3)  
   Evidence: 'we have found it advantageous to locate the dynamic model with the haptic controller'  
   Source: https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/HapticTecniquesforMediaControl.pdf

49. **Failure mode: voltage-mode control like SmartKnob's does not limit current, so stalls or end-stop pushes are limited only by the voltage cap.** (read; question 3)  
   Evidence: 'does not limit the current in any way!'  
   Source: https://docs.simplefoc.com/voltage_torque_mode

50. **Failure modes found in real builds: back-EMF when a hand spins the motor (Makerfabs added protection); a press-sensing Hall sensor thrown off by the encoder magnet; encoder lockups (TLV493D); hum from sensor noise; trouble sourcing low-cogging motors.** (read; question 3)  
   Evidence: 'the Hall sensor output showed a position-dependent offset caused by the rotating field of the encoder magnet'  
   Source: https://larson-nick.github.io/SmartKnobController

51. **Failure behaviour (my inference): with power lost or the motor disabled, the wheel spins freely with only cogging and no detents, but position sensing can keep working. A software or sensor fault can produce buzzing or runaway torque, which is why SmartKnob cuts torque above 60 rad/s. There are no wear parts besides bearings: compare Roto-Control's 50-million-cycle claim with 30,000 cycles for a mechanical encoder.** (inferred; question 3)  
   Evidence: 'if (fabsf(motor.shaft_velocity) > 60) {'  
   Source: https://raw.githubusercontent.com/scottbez1/smartknob/master/firmware/src/motor_task.cpp

52. **Wheel inertia (my calculation): an aluminium disc 44 mm across and 5 mm thick is about 20 g and 50 g·cm², comparable to motor rotors (18–35 g·cm²) and below the 159 g·cm² of the UBC rig. Experts there said more inertia made detents feel less noticeable, so a light wheel favours crisp clicks.** (inferred; question 3)  
   Evidence: 'When increasing inertia, two experts stated that this made detents feel less noticeable.'; rig motor 134 gcm², cap 25 gcm²  
   Source: https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/Designing_for_Feel_Contrasts_between_Human_and_Automated_Parametric_Capture_of_Knob_Physics.pdf

53. **Maturity: the technique has shipped since 2001 (iDrive), in DJ gear since 2018, and in a music controller since 2025, with industrial (RAFI) and automotive (Alps 2026) offerings. Espressif publishes an official knob example and development kit. The open parts are less mature: SmartKnob is 'not recommended for general use', and suitable low-cogging small motors are scarce.** (inferred; question 3)  
   Evidence: 'This example is specifically designed for ESP32-S3-Motor-LCDkit.'; 'The BLDC Motor Model 5v 2804 is compatible'  
   Source: https://components.espressif.com/components/espressif/esp_simplefoc/versions/1.2.2/examples/foc_knob_example

54. **Rendered versus real knobs (Swindells, MacLean & Booth 2009): 15 novices tuned a motor-rendered knob to match 5 real mechanical knobs and rated all matches favourably. They were significantly less satisfied with the detented knobs (12-click and irregular-shaped detents) than the non-detented ones. People mistook subtle detents for damping, and irregular, backlash-y real detents could not be matched by a sinusoidal model.** (read; question 4)  
   Evidence: 'Participants gave favorable satisfaction ratings for all knob renderings [M = 2.5, SD = 1.0]'; 'Humans Confused Subtle Detents with Damping'; non-sinusoidal knob 'impossible to match perfectly'  
   Source: https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/Designing_for_Feel_Contrasts_between_Human_and_Automated_Parametric_Capture_of_Knob_Physics.pdf

55. **Informal observations of about 50 users of haptic media wheels (Snibbe et al. 2001): quality of feel was essential and many users enjoyed it for its own sake. Textures worked better than forces for marking points. A loosely mounted device blurred the haptics, and active 'nudges' interfered with browsing.** (read; question 4)  
   Evidence: 'Hand-crafting and quality of haptic experience were essential to our techniques' acceptance, with many users simply enjoying the feel'; 'Textures generally worked better than forces for emphasis and annotation.'  
   Source: https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/HapticTecniquesforMediaControl.pdf

56. **Musical task (Piao et al. 2024, 20 trained musicians, TorqueTuner): detent force feedback improved pitch accuracy over no force feedback and was rated more helpful, but not more comfortable. Preferences were split and a few preferred no feedback; spring mode was called too heavy.** (read; question 4)  
   Evidence: Detent vs No-FF pitch error W = 13.0, p = 0.007; 'A small amount of resistance is good, but Spring mode requires too much force.'  
   Source: https://www.mdpi.com/2076-0825/13/11/462/htm

57. **Audio-parameter task (De Pra et al. 2021, 10 subjects): resistive haptic markers lowered matching error from 4.54 to 3.7 pixels, with no significant change in time.** (read; question 4)  
   Evidence: 'F(1, 9) = 13.4, p < .005' (M = 3.7 vs 4.54); time 'F(1, 9) = 0.43, p > .05'  
   Source: https://dafx2020.mdw.ac.at/proceedings/papers/DAFx20in21_paper_6.pdf

58. **In-car rotary menu studies (Grane & Bengtsson): in 2012 some haptic support helped, but more haptic information gave mixed results and some people missed or misread it. In 2013, full haptic support had the least negative effect on driving.** (read; question 4)  
   Evidence: 'Full haptic support had the least negative effect on driver performance.' (2012 abstract, paraphrased, at search.emarefa.net)  
   Source: https://www.saferresearch.com/node/317

59. **iDrive owners, anecdotally (forum, March 2007): they liked the adaptive clicks and hard end stops, would trade them for less lag, and found the plain mechanical clicks that replaced them 'worked fairly well'.** (read; question 4)  
   Evidence: 'I'll gladly give up the feedback if it'll mean the car will keep up with my spinning of the controller.'  
   Source: https://5series.net/forums/e60-discussion-2/why-dont-we-have-8-way-idrive-button-37888/page2/?nojs=1

60. **Product reviews of programmable feel are mostly positive: Apple's Digital Crown 'like a satisfying mechanical dial' though applied inconsistently; Logitech's MagSpeed 'silky smooth'; Roto-Control 'very satisfying'; S4 MK3 'great'.** (read; question 4)  
   Evidence: 'every interaction has been transformed to feel more like a satisfying mechanical dial'; 'the behavior doesn't always feel consistently applied'  
   Source: https://9to5mac.com/2018/10/04/apple-watch-series-4-digital-crown-evolution-review/

61. **Gap: I found no blind side-by-side study pitting motor-rendered detents against mechanical detents on the same knob for preference. The closest is the 2009 UBC matching study, where detented renderings were the weakest match.** (inferred; question 4)  
   Evidence: Satisfaction lower for 'moderate-detent and nonsinusoidal-detent knobs'  
   Source: https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/Designing_for_Feel_Contrasts_between_Human_and_Automated_Parametric_Capture_of_Knob_Physics.pdf

## Could not read

- https://core-electronics.com.au/three-phase-brushless-gimbal-stabilizer-motor.html.plain.md (HTTP 403)
- https://www.hackster.io/news/karl-makes-music-and-he-does-so-with-a-customized-smartknob-powered-by-an-stmicro-stm32-8766c853b9e6 (HTTP 403; a SmartKnob customised for music)
- https://www.cnx-software.com/2025/02/12/matouch-smartknob-assembled-esp32-based-rotary-knob-touchscreen-display/ (HTTP 403)
- https://www.electronics-lab.com/news/rafis-smart-encoder-brings-software-defined-haptics-to-rotary-controls/ (HTTP 403; read RAFI's own pages instead)
- https://www.autonews.com/article/20030407/ANE/304070845/art-of-feel-becomes-a-science (HTTP 403; the claim that Immersion haptics were in the Rolls-Royce Phantom and VW Phaeton is unverified)
- https://www.ai-online.com/2005/12/volkswagen-ag-licenses-immersion-touchsense-technology (HTTP 402)
- https://www.analog.com/media/en/knowledge-bundles/tmc6300_datasheet_rev1.08.md and https://www.analog.com/en/products/TMC6300.html (HTTP 503; used SparkFun's TMC6300 documentation instead)
- https://blog.native-instruments.com/how-we-made-the-haptic-drive/ (article removed, redirects to a blog listing); web.archive.org cannot be fetched from here
- https://ilab.ucalgary.ca/static/publications/nime-2020-kirkegaard.pdf and https://nime.org/proc/nime20_52 (HTTP 404; read the Zenodo copy instead)
- https://www.researchgate.net/publication/333935194_DynaKnob_Combining_Haptic_Force_Feedback_and_Shape_Change (HTTP 403)
- https://onlinelibrary.wiley.com/doi/10.1155/2012/787469 (HTTP 403; used an abstract page instead)
- https://journals.sagepub.com/doi/10.5772/51320 (HTTP 403; source on the 1 kHz haptic update rate)
- http://web.stanford.edu/class/cs277/resources/papers/Weir2008.pdf (HTTP 404; Weir & Colgate on stability of haptic displays)
- https://www.preh.com/en/competencies/innovations (HTTP 404)
- https://www.melbourneinstruments.com/roto-control (HTTP 404; used reviews and retailer specs instead)
- https://www.farnell.com/datasheets/3449647.pdf (timed out; read Bourns' own PEC11R PDF instead)
- https://dafx.de/paper-archive/2021/proceedings/papers/DAFx20in21_paper_6.pdf (HTTP 503; read the mdw.ac.at copy instead)
- https://www.tomshardware.com/reviews/logitech-mx-master-3-wireless-mouse,6311.html (review text not delivered)
- https://raw.githubusercontent.com/scottbez1/smartknob/master/firmware/platformio.ini (HTTP 404; read the repository-root platformio.ini instead)
- GitHub API for the SmartKnob repository: access is not enabled in this session, so I read public github.com pages instead
- https://www.native-instruments.com/en/press-area/djing/traktor-kontrol-s4/ (redirects to a third-party press site; not followed); NI's current product page no longer lists the S4 MK3
