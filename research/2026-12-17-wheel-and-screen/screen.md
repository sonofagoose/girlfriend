# Small screens: panels, viewing angles and glass

> **Evidence, not the design.** What was read on the day it was written. Where it speaks of this instrument, it means a design that has changed since. The design is only in `spec/instrument.toml`.

*Research agent, 2026-12-17, one of five run together. Each finding gives the claim, the evidence as read, its source and how sure the agent was. Kept as the report was handed back; only local file paths were removed. Check a figure at its source before relying on it.*

---


## Summary

Q1: No published rectangular circle of fifths with majors on an outer band and relative minors on an inner band turned up. Nested rings are old (Kellner, 1730s) and still standard (Camelot wheel; Cubase Chord Assistant, which puts the key's seven triads in its top quadrant). Rectangular precedents are lines and grids: Weber's 1817 key grid (fifths on one axis, relative and parallel keys on the other; later Schoenberg's regions, the Tonnetz) and chord-button instruments running fifths along columns with chord types in rows (Stradella bass, autoharp, Omnichord, Minichord). Q2: Standards set angular minimums: x-height at least 16 arcmin, 20-22 preferred, 12 for footnotes; flat-panel characters at least 9x13 px; strokes 10-16% of height. On this 0.153 mm-pitch panel 16 arcmin is about 11 px at 35 cm and 18 px at 60 cm. Glance studies favour open humanist shapes, dark-on-light, and bold for single words. Printed staves are about 7 mm with thin lines (thick lines doubled sight-reading errors). A print-size stave here is about 46 px (11 px staff space), like a 166 dpi scan, inside the 100-200 dpi range shown to keep all detail; lines should sit on whole pixels. Q3: 2.4-inch 240x320 IPS is common (6+ vendors, ST7789): 80 degrees all round, 750-1500:1, 320-480 nits standard or 850-1200 bright; TN is 50-55 degrees, 200:1, about 280 nits. Sunlight needs roughly 800-1000+ nits and low reflection. Q4: phones sit 32-40 cm away; a tabletop instrument about 50-80 cm, 40-65 degrees below eye level (my geometry).

## Findings

1. **The 'majors on an outer ring, relative minors on an inner ring' layout goes back to David Kellner; Heinichen (1728) had instead placed each relative minor next to its major on one circle.** (read; question 1)  
   Evidence: "David Kellner (1737) proposed having the major keys on one circle, and the relative minor keys on a second, inner circle." / "Heinichen placed the relative minor key next to the major key"  
   Source: https://en.wikipedia.org/wiki/Circle_of_fifths

2. **Heinichen's 1728 circle has 24 slots alternating major and relative minor (C, a, G, e...). This source dates Kellner's variant to 1732, and its wording about Kellner reads the opposite way from Wikipedia's, so the attribution is uncertain.** (read; question 1)  
   Evidence: "In Heinichen's Circle, 24 slots are filled alternately by major and minor keys." ... "Kellner suggested decomposing the two nested circles into a single circle." (Purwins, Blankertz, Obermayer, 'Toroidal Models in Tonal Theory and Pitch-Class Analysis')  
   Source: https://doc.ml.tu-berlin.de/bbci/publications/PurBlaObe08.pdf

3. **Gottfried Weber's 1817 key chart is a rectangular grid. Fifths run down the vertical axis; the horizontal axis alternates relative and parallel major/minor pairs (thirds). A horizontal strip cut from it and curled up gives a torus. It is the origin of Schoenberg's Chart of the Regions.** (read; question 1)  
   Evidence: "the vertical axis descends by fifths, while the horizontal axis traverses parallel major-minor key pairs"; Fig 5.3: "with thirds on the horizontal plane and fifths on the vertical"; Fig 5.6: "Strip of keys cut out from Weber's chart ... rotated to horizontal orientation"  
   Source: https://doc.ml.tu-berlin.de/bbci/publications/PurBlaObe08.pdf

4. **In the Vial/Weber square lattice, each triad's vertical neighbours are a fifth away and its left and right neighbours are its relative and parallel; C major sits between a minor and c minor.** (read; question 1)  
   Evidence: Vial and Weber "suggested a grid graph or square lattice model"; "every triad is related to its upper and lower neighbors by fifth-transposition"; left/right neighbours are its "parallel and relative triads"  
   Source: https://en.wikipedia.org/wiki/Chordal_space

5. **Weber's table spans 12 fifths vertically and 4 thirds horizontally, and it is the source of Schoenberg's Chart of the Regions (Structural Functions of Harmony, pp. 20 and 30).** (read; question 1)  
   Evidence: "extends to twelve fifths on the vertical axis and four thirds (both from major to major and from minor to minor) on the horizontal axis"  
   Source: https://europeanmusictheory.eu/webers-key-relationships/

6. **The Tonnetz is a lattice with fifths along horizontal rows and thirds on the diagonals. It is the dual of Schoenberg's chart of regions, and its equal-tempered form wraps to a torus with 12 nodes and 24 triangles.** (read; question 1)  
   Evidence: "The Tonnetz is the dual graph of Schoenberg's chart of the regions, and of course vice versa." / "mathematically isomorphic to a torus"  
   Source: https://en.wikipedia.org/wiki/Tonnetz

7. **The Stradella bass (accordion) is a hardware rectangle. Its columns follow the circle of fifths. Its rows are counterbass (major third) and root bass, then chord rows: major, minor, 7th and diminished. A 120-bass layout has 20 columns, and I, IV and V sit in three adjacent columns.** (read; question 1)  
   Evidence: "places the principal major chords of a key (I, IV and V) in three adjacent columns"; layout table: 20 columns for 120-bass  
   Source: https://en.wikipedia.org/wiki/Stradella_bass_system

8. **In Stradella, the minor chord in a column is built on that column's root, so it is the parallel minor. The relative minor sits three columns away. The page does not state this.** (inferred; question 1)  
   Evidence: Page gives the chord rows but no column-by-column chart; same-root pairing inferred from standard accordion practice  
   Source: https://en.wikipedia.org/wiki/Stradella_bass_system

9. **The factory autoharp layout has 21 bars in three rows of seven, each row running in fifths order. The columns are offset, so a relative minor is not under its major.** (read; question 1)  
   Evidence: 21-chord rows: Eb Bb F C G D A / F7 C7 G7 D7 A7 E7 B7 / Ab Bb7 Cm Gm Dm Am Em  
   Source: https://en.wikipedia.org/wiki/Autoharp

10. **The Suzuki Omnichord has 36 chord buttons in three rows of 12: majors, minors and sevenths. This source does not confirm that the columns follow the circle of fifths.** (read; question 1)  
   Evidence: "36 buttons ... divided into three rows; majors, minors and sevenths" (Omnichord 200-M, Micro Music, Dec 1989)  
   Source: https://www.muzines.co.uk/articles/omnichord/5275

11. **The Minichord has 21 chord buttons in 7 columns labelled F C G D A E B (fifths order), with 3 rows: major on top, minor in the middle, dominant 7th at the bottom. A sharp modifier and a 12-section touch harp complete it. This is a secondary source.** (read; question 1)  
   Evidence: "21 chord buttons: arranged as seven columns of three"; columns labelled F, C, G, D, A, E, B  
   Source: https://www.documentarytube.com/?p=275289

12. **Cubase's Chord Assistant draws a circle of fifths and groups the key's seven diatonic triads in the top quadrant, with chords further out of key as you move away. Its chord pads also offer a grid layout.** (read; question 1)  
   Evidence: "The seven basic triad chords in the selected key are shown in the upper quadrant of the display." / "You can also opt for a grid-based layout"  
   Source: https://www.soundonsound.com/techniques/cubase-using-chord-pads?amp

13. **The DJ Camelot wheel uses 12 numbered positions that wrap from 12 to 1, with minor keys (A) on the inner ring and major keys (B) on the outer ring.** (read; question 1)  
   Evidence: "Inner ring: A = minor"; "Outer ring: B = major"; "Numbers wrap between 12 and 1."  
   Source: https://mixedinkey.com/camelot-wheel/

14. **A web circle-of-fifths tool uses three concentric rings: majors outside, relative minors in the middle, diminished chords inside.** (read; question 1)  
   Evidence: "The outer ring shows major keys, the middle ring their relative minors, the inner ring diminished chords."  
   Source: https://kkjsf.github.io/harmonic-atlas

15. **A band-shaped precedent: an interactive key slider lays the keys in fifths order along a horizontal strip, with major-function rows above and minor-function rows below, and you scroll sideways.** (read; question 1)  
   Evidence: "ordered by the circle of fifths"; "The top two rows of the triangle area show major key function, and the bottom two rows show minor key function."  
   Source: https://harmonious.nfshost.com/p/a9/Interactive-Key-Slider

16. **The Chordwalk app has a rectangular chord matrix that can be switched to circle-of-fifths order. Triads and sevenths are on the bottom and middle rows, and parallel-key triads are on the top row.** (read; question 1)  
   Evidence: "You can display the chord positions in a Circle of Fifths profile"; "The parallel key triad chords are shown on the top row."  
   Source: https://chordwalk2022.squarespace.com/user-manual/scale-degree-positions-for-chord-selection-matrix

17. **Hardware with circular button rings: the Terraphones Nymira (shown 2026) puts major and minor triads on the outer ring and function 'star' keys on an inner ring. Song Kernel (NIME 2017) uses three concentric circles of buttons.** (read; question 1)  
   Evidence: "It features major and minor triads on the outer ring of the circle." / "star keys in the inner ring"  
   Source: https://synthanatomy.com/?p=103150

18. **Song Kernel's interface: an outer circle of the 12 notes, a middle circle of black buttons, and an inner circle of the 7 diatonic triads.** (read; question 1)  
   Evidence: "Song Kernel's interface shows three concentric circles of buttons."  
   Source: https://zenodo.org/records/1176352/files/nime2017_paper0105.pdf

19. **Several searches for square, rectangular, grid or '12 around the edge' versions found only circular charts, linear strips and grids. No documented rectangle with majors on an outer band and relative minors on an inner band was found.** (inferred; question 1)  
   Evidence: Usual form "generally shown as a circle"; searches for square/rectangular/grid versions returned circles, Weber-type grids, chord-button rows  
   Source: https://en.wikipedia.org/wiki/Circle_of_fifths

20. **Ways to put 12 cells around a 320x240 border: (a) the perimeter of a 4x4 grid (12 cells of 80x60, leaving a 160x120 centre); (b) 5 cells top, 5 bottom, 1 each side, with C top-centre, A on the right, F#/Gb bottom-centre and Eb on the left, leaving about a 192x120 centre with 60 px rows; (c) equal spacing along the perimeter, 1120 px / 12 = 93.3 px each; (d) square-clock radial projection (equal 30-degree angles, unequal edge lengths). An inner band for the minors has a shorter perimeter, so its cells are smaller; for example, a 260x180 inner ring gives 880/12 = 73 px each.** (inferred; question 1)  
   Evidence: Own geometry from 320x240 px; clockwise fifths order from the standard circle  
   Source: https://en.wikipedia.org/wiki/Circle_of_fifths

21. **Human-factors standard (BSR/HFES 100-2026 public-review draft): x-height in body text should be at least 16 arcmin, comfortable reading needs at least 22, and below 30 avoids slowing reading. Footnotes can go down to 12 arcmin. Characters with less than 3:1 contrast need 30 arcmin or more. Larger heights are allowed on low-resolution screens.** (read; question 2)  
   Evidence: "The minimal x height in body text should be 16 arc minutes"; "Comfortable, efficient reading requires minimally 22 arc minutes"; "can be as low as 12 arc minutes"  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

22. **The same draft, on pixel formation: width-to-height ratio 0.5-1.0 (0.6-0.9 preferred), based on at least 4 px width for lowercase and 5 px for uppercase. Stroke width 10-16% of character height and at least 1 px. Anti-aliased fonts need a larger size and wider strokes. Character spacing at least one stroke width; line spacing at least 15% of H height and at least 1 px.** (read; question 2)  
   Evidence: "character width of at least 4 pixels for lowercase letters and 5 pixels for uppercase letters"; stroke "from 10 percent to 16 percent of the minimal character height, and at least one pixel width"; "Antialiasing fonts require a larger character size"  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

23. **The HFES pixel-pitch example implies about 9 px per character height: 16 arcmin at 50 cm is 2.33 mm, which is 9.3 px at 0.25 mm pitch. The fill-factor rule only applies below 30 pixels per degree; this panel gives about 40, 57, 68 and 80 px/degree at 35, 50, 60 and 70 cm.** (inferred; question 2)  
   Evidence: "if the design viewing distance is 50 cm ... the pixel pitch must be 0.25 mm ... for characters 16 arc minutes high"; "fewer than 30 pixels per degree"  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

24. **FAA Human Factors Design Standard, flat panels: characters at least 9x13 px (vertical orientation); non-vertical at least 8x11, preferably 15x21; at least 10 resolution elements per character height. Stroke-width table for uppercase height in px: 7-8 → 1; 9-12 → 1-2; 13-14 → 2; 15-20 → 2-3; 21-23 → 2-4. Width table: a 7 px tall character is at least 4 px wide (5 preferred), a 10 px one 5 (7 preferred).** (read; question 2)  
   Evidence: 5.3.1 "formed from a matrix of at least 9 by 13 pixels"; 5.3.2 "at least 8 by 11 pixels, preferably 15 by 21"; 5.2.4.3 "at least 10 resolution elements per character height"  
   Source: https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch5_Displays_and_printers.pdf

25. **The FAA standard gives a preferred character size of 20-22 arcmin. Minimum eye-to-display distance is 330 mm, or 250 mm for short viewing (from MIL-STD-1472F).** (read; question 2)  
   Evidence: "preferred character size for readability is 20-22 arc minutes"; "shall not be less than 330 mm (13 in) ... the minimum can be 250 mm (10 in)"  
   Source: https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch5_Displays_and_printers.pdf

26. **Panel-label rules (MIL-STD-1472F via FAA). Labels must be legible at 710 mm, where about 5 mm characters are recommended. Minimum height is 2.3 mm under 0.5 m and 4.7 mm at 0.5-1.0 m. Stroke width is 1/6-1/7 of height for dark-on-light, 1/7-1/8 for light-on-dark and 1/10 for transilluminated. Single-word labels are in all capitals. Dark characters on a light background are used when ambient light is above 10 lux.** (read; question 2)  
   Evidence: "Less than 0.5 m (20 in) 2.3 mm"; "0.5 - 1.0 m (20 - 40 in) 4.7 mm"; "stroke width shall be 1/6 to 1/7 of the height"  
   Source: https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch6_Controls_and_visual_indicators.pdf

27. **Glance legibility study (Dobres et al. 2016, Ergonomics), viewing at 68.6 cm. Cap height 3 mm (about 15 arcmin, about 10 px on their monitor) was much worse than 4 mm (about 20 arcmin, about 13 px). Light-on-dark thresholds: humanist 136 vs 108 ms, square grotesque 196 vs 121 ms. Dark-on-light beat light-on-dark (humanist 82 vs 113 ms).** (read; question 2)  
   Evidence: Study II: Humanist 3 mm 136.1 ms vs 4 mm 107.7 ms; Square grotesque 195.7 vs 120.7 ms; about 20.1 arcmin (4 mm) and 15.0 arcmin (3 mm)  
   Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC5213401

28. **Regular weight reads better than bold for blocks of text, but bold raises the visibility of a single word seen briefly. Open humanist shapes (Frutiger) beat closed rectangular ones (Eurostile) at a glance.** (read; question 2)  
   Evidence: "setting text in a regular weight will be more legible than in bold, but this applies mainly for large blocks of text"; for a single word, "setting it in bold increases its visibility"  
   Source: https://ctl.mit.edu/publications/chasing-glances

29. **On their own phones, people read at a median x-height of 1.59 mm (non-presbyopes) or 1.72 mm (presbyopes). That averages 17.06 arcmin (range 9.62-29.13), with about 77% below 20 arcmin, which is under the ANSI 22-30 arcmin recommendation.** (read; question 2)  
   Evidence: "non-presbyopes used smaller character sizes (Md = 1.59 mm...)"; "(mean: 17.06 min; range: 9.62 to 29.13 min)"; "~77% using heights smaller than 20 min"  
   Source: https://flore.unifi.it/retrieve/1ccf5197-8c5b-4392-aee1-4d4976eda58b/journal.pone.0282947%20%282%29.pdf

30. **Embedded practice (LVGL): the built-in fonts are Montserrat 12-48 px at 4 bpp, a 12 px subpixel-rendered Montserrat, and 8 px and 16 px 'pixel perfect' unscii fonts. Subpixel rendering triples horizontal resolution but needs about 3x memory and horizontal RGB stripes, which this panel family has.** (read; question 2)  
   Evidence: "LV_FONT_UNSCII_8: 8 px pixel perfect font"; "LV_FONT_MONTSERRAT_12_SUBPX"; subpixel "allows for tripling the horizontal resolution"  
   Source: https://lvgl.io/docs/open/8.0/overview/font

31. **Pixel conversion for this panel (0.153 mm pitch). 1 arcmin is 0.665 px at 35 cm, 0.951 at 50 cm, 1.141 at 60 cm and 1.331 at 70 cm. In that order: 12 arcmin is 8.0/11.4/13.7/16.0 px; 16 arcmin is 10.6/15.2/18.3/21.3 px; 20 arcmin is 13.3/19.0/22.8/26.6 px. Phone-habit text (17 arcmin x-height) needs about 16 px x-height at 50 cm and 19.5 px at 60 cm. At 60 cm the 240 px screen height spans 3.5 degrees, room for only about 10 rows of 20-arcmin text.** (inferred; question 2)  
   Evidence: Computed: size = d*tan(arcmin)/0.153 mm, using the HFES arcmin thresholds  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

32. **Bold with 2 px strokes fits the stroke-width rules only from about 9-12 px character height up: FAA allows 2 px from 9 px caps; HFES's 10-16% needs 12.5-20 px; MIL's 1/6-1/8 gives 12-16 px. Below about 9 px caps the norm is 1 px strokes, and a 2 px 'bold' closes counters.** (inferred; question 2)  
   Evidence: Exhibit 5.3.3: 9 to 12 px caps → stroke 1-2 px; 13 to 14 → 2; 15 to 20 → 2-3  
   Source: https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch5_Displays_and_printers.pdf

33. **Printed music: across 63 scores from 50 publishers, stave height averaged 6.9 mm (SD 0.4), range 5.6-7.6, most often 7.0. Line thickness averaged 0.27 mm (0.10-0.45). A 6.85 mm stave subtends 0.98 degrees at 0.4 m and 0.65 at 0.6 m, giving 5-8 cycles/degree, near the frequency that most provokes visual distortion. Sight-reading errors doubled with 0.4-0.45 mm lines compared with 0.1 mm lines, so thin lines are better.** (read; question 2)  
   Evidence: "The average height of the staves was 6.9mm (SD 0.4mm)"; "Errors doubled when the line thickness increased from 0.1mm to 0.4mm."  
   Source: https://repository.essex.ac.uk/12644/1/2014-221.pdf

34. **Standard engraving staff sizes (LilyPond): 3.9 mm 'pocket scores', 4.4, 5.0, 5.6, 6.3 mm 'song books', 7.0 mm 'standard parts' (default 7.03 mm), 7.9 and 8.9 mm.** (read; question 2)  
   Evidence: "The default staff size is 20 points, which corresponds to a staff height of 7.03mm."  
   Source: https://lilypond.org/doc/v2.24/Documentation/notation/setting-the-staff-size

35. **SMuFL scales music fonts to the stave: one staff space is 0.25 em (font em = stave height), and time-signature digits are two staff spaces tall.** (read; question 2)  
   Evidence: "one staff space = 0.25 em"; digits "two staff spaces tall, i.e. 0.5 em"  
   Source: https://www.w3.org/2021/03/smufl14/specification/scoring-metrics-glyph-registration.html

36. **SMuFL defines an optical-variant set for small staves, and Bravura ships one as ss01.** (read; question 2)  
   Evidence: opticalVariantsSmall: "Glyphs designed for use on smaller staff sizes"; Bravura ss01 "Smaller optical size for small staves"  
   Source: https://www.w3.org/2021/03/smufl14/specification/sets.html

37. **Bravura metrics in staff spaces: staff line thickness 0.13; black notehead 1.18 wide (1 staff space tall); whole notehead advance 1.688.** (read; question 2)  
   Evidence: staff_line_thickness "StaffSpaces(0.13)"; NoteheadBlack bounding box ne.x "StaffSpaces(1.18)"; NoteheadWhole "StaffSpaces(1.688)"  
   Source: https://docs.rs/smufl/latest/smufl/

38. **Engraving defaults as shipped in SMuFL font metadata (font not named; the Bravura values agree): stem 0.12, ledger line 0.16, ledger extension 0.4, beam 0.5, beam spacing 0.25, thin barline 0.16, thick barline 0.5 staff spaces.** (read; question 2)  
   Evidence: "staffLineThickness": 0.13, "stemThickness": 0.12, "legerLineThickness": 0.16, "beamThickness": 0.5  
   Source: https://forums.steinberg.net/t/what-changes-are-made-to-engraving-notation-and-layout-options-upon-setting-a-new-music-font/1036640

39. **On screen, anti-aliased staff lines that fall between pixels show as two grey rows instead of one black row. Dorico accepts this rather than snapping, because snapping gives uneven spacing at odd zooms. Sibelius offers a 'Smooth staff lines' switch.** (read; question 2)  
   Evidence: "you may indeed see some staff lines drawn in two rows of grey pixels rather than a single row of black pixels" (D. Spreadbury, 2016)  
   Source: https://forums.steinberg.net/t/gray-line-at-certain-of-zoom/667464

40. **A low-resolution score render shows some staff lines crisp at one pixel and others blurred across two, depending on where each line falls.** (read; question 2)  
   Evidence: "causing a neat clear line at pixel 16" vs "a blurred line over pixels 25 and 26"  
   Source: https://lists.gnu.org/archive/html/lilypond-user/2009-02/msg00426.html

41. **For on-screen display of scanned scores, 100-200 dpi of the original page size shows all relevant notation detail (Fujinaga and Riley, ISMIR 2002).** (read; question 2)  
   Evidence: "Grayscale or color images at 100-200dpi (based on original page size) generally display all relevant detail on the screen"  
   Source: https://archives.ismir.net/ismir2002/paper/000036.pdf

42. **Applied to this panel: a print-size 7 mm stave is 45.7 px (staff space about 11.4 px), the same as a 166 dpi scan, inside the 100-200 dpi range. Matching a 6.9 mm stave read at 0.5 m takes about 45 px at 0.5 m, 54 px at 0.6 m and 63 px at 0.7 m (staff space 11-16 px). A 1 px line (0.153 mm) on a 45 px stave is 2.2% of its height, between thin (1.4%) and average (3.9%) print. Bravura's 0.13 staff space comes to 1.4-2.1 px, so 1 px lines on whole-pixel, integer staff spacing match the 'thin is better' finding.** (inferred; question 2)  
   Evidence: Computed from 0.153 mm pitch, 6.9 mm stave, 0.10/0.27 mm line data  
   Source: https://repository.essex.ac.uk/12644/1/2014-221.pdf

43. **Clef sizes in staff spaces, not read in this session: treble clef about 7 tall (about 2.6 below to 4.4 above its baseline in Bravura) and about 2.7 wide; bass clef about 3.5 tall; C clef spans the stave (4). At an 11 px staff space the treble clef is about 77 px tall, larger than the stave.** (inferred; question 2)  
   Evidence: Bounding boxes are given in staff spaces (bBoxNE/bBoxSW); the gClef values are recalled, not read here  
   Source: https://www.w3.org/2021/03/smufl14/specification/glyphbboxes.html

44. **An IPS 2.4-inch 240x320 panel (Orient Display AFY240320A1-2.4INTH): normally black, transmissive, anti-glare, ST7789VI. Viewing angle 70 min / 80 typ degrees in all four directions at CR>10. Contrast 500 min / 750 typ, luminance 800 min / 1000 typ cd/m2, NTSC 50%, response 35 ms typ. Backlight is 4 LEDs, 80 mA at 6 V, 0.48 W. Active area 36.72x48.96 mm, pitch 0.153 mm.** (read; question 3)  
   Evidence: "High Brightness, 1000 nits"; Viewing angle 70/80 deg; Contrast ratio 500/750; "angle at which the contrast ratio is greater than 10"  
   Source: https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/AFY240320A1_2D00_2.4INTH_2D00_spec.pdf

45. **A high-brightness IPS module (Newhaven NHD-2.4-240320AF-CSXP): 80 degrees top/bottom/left/right at CR>=10, contrast 800 min / 1500 typ, luminance 1000 min / 1200 typ cd/m2 at 160 mA, 3.0 V backlight, response 35 ms. Listed at US$13.94.** (read; question 3)  
   Evidence: "Normally Black, Transmissive, Anti-Glare, 1200cd/m²"; Contrast Ratio 800 / 1500; Luminance 1000 / 1200 at ILED = 160mA  
   Source: https://newhavendisplay.com/content/specs/NHD-2.4-240320AF-CSXP.pdf

46. **A standard-brightness IPS module (Newhaven NHD-2.4-240320AF-CTXP): 80 degrees all round, contrast 800 min / 1500 typ, luminance 252/350/480 cd/m2 at 80 mA, 3.1 V backlight. IPS needs display inversion turned on in the init code.** (read; question 3)  
   Evidence: "Normally Black, Transmissive, Anti-Glare, 350cd/m²"; "Command_out(0x21); //Color inversion for IPS"  
   Source: https://newhavendisplay.com/content/specs/NHD-2.4-240320AF-CTXP.pdf

47. **A TN module of the same size (Newhaven NHD-2.4-240320CF-CTXI-FT, ST7789S): normally white, optimal view 6:00. Viewing angle top 50 / bottom 55 / left 55 / right 55 degrees at CR>=10. Contrast 150 min / 200 typ, luminance 200/280/360 cd/m2 at 80 mA, rise 4 ms and fall 12 ms typ.** (read; question 3)  
   Evidence: "Transmissive / Normally White / Anti-Glare"; "Optimal View: 6:00"; Contrast Ratio 150 / 200; Luminance 200 / 280 / 360  
   Source: https://wordpress-courses2527.wolfware.ncsu.edu/ece-460560-fall-2025-emb-sys-arch/wp-content/uploads/sites/27/2020/01/NHD-2.4-240320CF-CTXI-FT.pdf

48. **A high-brightness TN (Newhaven NHD-2.4-240320CF-CSXN-F) keeps the same 50/55/55/55 degree angles and 150/200 contrast but reaches 850 min / 1000 typ / 1450 max cd/m2 at 100 mA.** (read; question 3)  
   Evidence: Luminance LV ILED = 100 mA 850 / 1000 / 1450 cd/m2; Contrast Ratio 150 / 200  
   Source: https://newhavendisplay.com/content/specs/NHD-2.4-240320CF-CSXN-F.pdf

49. **The Newhaven 'Premium TFT' NHD-2.4-240320CF-BSXV-F: 70 degrees in all directions but only 150/200 contrast (probably a wide-view TN film type, my inference), 700/850/1300 cd/m2 at 100 mA, transmissive, anti-glare.** (read; question 3)  
   Evidence: "2.4” 240x320 Premium TFT"; viewing 70/70/70/70; CR 150 / 200; Luminance 700 / 850 / 1300  
   Source: https://newhavendisplay.com/content/specs/NHD-2.4-240320CF-BSXV-F.pdf

50. **The 4D Systems 4DLCD-24320240-IPS: 80 degrees typ in all four directions, contrast 800 typ, luminance 320 cd/m2 typ without touch (270 with resistive, 300 with capacitive touch), anti-glare, backlight 4 LEDs x 20 mA at 3.2 V. The datasheet defines the viewing angle loosely (CR>2, with CR>10 for the module).** (read; question 3)  
   Evidence: Viewing angle 80 typ; Contrast ratio 800 typ; Surface luminance 320 cd/m² typ (non-touch)  
   Source: https://resources.4dsystems.com.au/datasheets/4dlcd/4DLCD-24320240-IPS

51. **Common hobby 2.4-inch modules are TN with an ILI9341 driver. DisplayModule's DM-TFT24-401 has a 12 o'clock viewing direction, CR>=10 and at least 300 cd/m2, and warns that its quoted angle is where contrast peaks, not where the image is good. Waveshare lists its 2.4-inch only as 'TFT' with an ILI9341.** (read; question 3)  
   Evidence: "Viewing direction for good image quality is 12 O'clock."; L/G Surface Luminance min 300 cd/m2; Controller IC ILI9341  
   Source: https://cdn.shopify.com/s/files/1/0264/7629/files/DM-TFT24-401_Datasheet.pdf

52. **Crystalfontz sells a 2.4-inch 240x320 at 850 nits, 800:1, 160-degree viewing angle and 'All' view direction (IPS-like specs, ST7789V) for US$16.38, or $14.20 at 1000 pieces.** (read; question 3)  
   Evidence: "850 nits - Sunlight readable"; contrast 800:1; viewing angle 160°, view direction "All"  
   Source: https://crystalfontz.com/product/cfaf240320a0024sn

53. **Focus LCDs sells a 2.4-inch 240x320 IPS at 850 nits (ST7789V2, transmissive) for US$18.25.** (read; question 3)  
   Evidence: "Brightness | 850 Nits"; "Display Type | IPS"; "Viewing Area | 36.72 X 48.96mm"  
   Source: https://focuslcds.com/product/e24ga-i-cw850-r/

54. **2.4-inch 240x320 IPS is common, not exotic. At least six vendors list it (Newhaven x2, Orient, 4D Systems, Focus, Crystalfontz) at about US$14-20 single quantity, all with the same 36.72x48.96 mm active area and 0.153 mm pitch (6.54 px/mm, 166 ppi), mostly on ST7789V/VI drivers. TN versions are typically ILI9341 or ST7789S.** (inferred; question 3)  
   Evidence: "Display Type: IPS"; "Luminance: 1,200 Nits"; "Optimal View: Full View"; $13.94; plus other datasheets above  
   Source: https://newhavendisplay.com/2-4-tft-lcd-ips-high-brightness-display/

55. **Manufacturer comparison: TN has 'limited viewing angles, especially vertically', lower contrast and color shift off-centre, and TN panels 'usually don't perform as well as IPS displays in direct sunlight'. TN is cheaper, faster and lower-power.** (read; question 3)  
   Evidence: "limited viewing angles, especially vertically"; IPS "typically offer[s] better readability in direct sunlight"  
   Source: https://newhavendisplay.com/blog/tn-vs-ips-whats-the-difference-/

56. **Sunlight brightness tiers: standard indoor LCDs are 200-400 nits. A display starts to hold its own in bright ambient light at 800 nits and is outdoor-capable at 1000+. The vendor's tiers are 200-500, 500-800 and 800+ nits. Even a 1000-nit transmissive panel can struggle in very high ambient light. IPS reaches up to 160 degrees, while TN shifts color dramatically off-axis.** (read; question 3)  
   Evidence: "runs between 200 and 400 nits"; "At 800 nits, a display begins to hold its own"; "At 1,000 nits and above, you're in genuine outdoor-capable territory."  
   Source: https://www.crystalfontz.com/blog/sunlight-readable-tft-is-no-longer-a-specialty-spec/

57. **Contrast in sunlight is set by reflection. Riverdi's example: a 400-nit display at 400:1 falls to about 2:1 in sun with 4.5% reflection; 800-1000 nits gives about 3:1; AR coating (1% reflection) gives about 5:1. Readability starts at 5:1. Bare glass reflects 4-5%, AR coating 1-2.5%, and an air gap 10% or more, hence optical bonding. Riverdi moved its bright line from TN to IPS for viewing angle.** (read; question 3)  
   Evidence: "we go down from 400 to 2 to 1 only"; "reasonable readability starts at 5"; "typical glass reflection is 4% or 5%"  
   Source: https://riverdi.com/blog/sunlight-readable-displays-the-most-important-parameters-of-outdoor-lcd-displays-you-need-to-know

58. **Another vendor puts the sunlight target at 700-1000 nits, notes that most TFTs use transmissive polarizers that wash out in direct sun, and says transflective polarizers reflect sunlight back to help.** (read; question 3)  
   Evidence: "increase the display's brightness between 700 Nits to 1000 Nits to overpower the sun's brightness"  
   Source: https://focuslcds.com/journals/choosing-a-sunlight-readable-display-for-outdoor-applications/

59. **Viewing geometry: a screen lying flat on a table is seen 40-65 degrees below eye level, which is 25-50 degrees off its normal. That is well inside IPS's 80-degree cone but near or beyond TN's 50-55 degree CR>=10 limit. A TN panel's optimal (6:00) direction is defined in its native portrait orientation, so in landscape the gray-inversion side moves to the left or right.** (inferred; question 3)  
   Evidence: TN 50/55/55/55 deg at CR>=10, Optimal View 6:00; geometry from Q4 inferred figures  
   Source: https://wordpress-courses2527.wolfware.ncsu.edu/ece-460560-fall-2025-emb-sys-arch/wp-content/uploads/sites/27/2020/01/NHD-2.4-240320CF-CTXI-FT.pdf

60. **Smartphone text (Rosenfield et al. 2011, Optometry and Vision Science, 129 users): mean working distance 36 cm for text messages and 32 cm for web pages, closer than the usual 40 cm for print.** (read; question 4)  
   Evidence: text messages 36 cm (14.2 in); internet pages 32 cm (12.6 in); printed text 40 cm  
   Source: https://www.news-medical.net/news/20110713/Study-evaluates-viewing-distance-and-font-size-in-smart-phone-users.aspx

61. **Boccardo 2021 (J Optom, 233 people, sitting and standing averaged): overall 36.8 +/- 6.6 cm. Non-presbyopes 35.0, presbyopes 39.0; women 34.7, men 38.2. The mean +/- 1.96 SD band runs about 23-52 cm.** (read; question 4)  
   Evidence: Overall 36.8 ± 6.6 cm; 22.9–47.3 cm (non-presbyopes), 26.4–51.8 cm (presbyopes)  
   Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8093538

62. **Boccardo et al. 2023 (PLoS ONE, 217 people): non-presbyopes 33.4 +/- 7.6 cm, presbyopes 39.7 +/- 6.3 cm; males 38.1, females 32.8.** (read; question 4)  
   Evidence: "presbyopes (mean = 39.7 cm; std = 6.3 cm) than nonpresbyopes (mean = 33.4 cm; std = 7.6 cm)"  
   Source: https://flore.unifi.it/retrieve/1ccf5197-8c5b-4392-aee1-4d4976eda58b/journal.pone.0282947%20%282%29.pdf

63. **Field study of 600 people photographed in public in Taipei (Chen et al. 2022): standing 33.7 +/- 9.7 cm, unsupported sitting 33.9 +/- 10.6, supported sitting 33.6 +/- 12.4. Posture had no effect; men averaged 36.7 cm and women 31.3.** (read; question 4)  
   Evidence: Standing 33.7 (9.7); Unsupported sitting 33.9 (10.6); Supported sitting 33.6 (12.4); p = 0.972 for posture  
   Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC9030495

64. **HFES workstation guidance (2026 draft): minimum design viewing distance 40 cm; desktop displays 50-100 cm from the eyes, preferred 75-83 cm. Eye resting focus is about 67 cm (range 29-192). ISO 9241-303 suggests 30 cm for handheld. Desk depth should allow at least 500 mm, and 500-750 mm is common. The screen centre should be 15-25 degrees below horizontal eye level, with the whole viewing area within 60 degrees below.** (read; question 4)  
   Evidence: "be 40 cm (15.7in.)"; "between 50 cm (19.7 in.) and 100 cm (39.4 in.)"; "ISO 9241-303 suggests a 30 cm (11.8 in.) design viewing distance"; "between 15 degrees and 25 degrees"  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

65. **HFES surface heights: a sit-only input surface is 554-739 mm (584-769 mm with shoes); a stand-only one is 914-1177 mm (944-1207 mm with shoes); seat height is 338-478 mm (368-508 mm with shoes).** (read; question 4)  
   Evidence: "within the range of 554 mm to 739 mm"; "at least the range of 914 mm to 1177 mm"; seat "338 mm to 478 mm"  
   Source: https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf

66. **Eye heights (FAA survey of 1,244 people), 5th/50th/95th percentile. Standing: men 153.5/165.2/175.6 cm, women 141.2/151.8/162.1. Sitting, above the seat: men 74.8/81.0/86.7 cm, women 69.7/75.4/81.4.** (read; question 4)  
   Evidence: Eye Height (standing) Men 153.5 / 165.2 / 175.6 cm; Eye Height, Sitting Men 74.8 / 81.0 / 86.7 cm  
   Source: https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/App_B_Tech_Ops_Anthropometrics.pdf

67. **Minimum eye-to-display distance is 330 mm, or 250 mm for short viewing. Beyond 20 inches (508 mm), symbol size should be enlarged.** (read; question 4)  
   Evidence: "shall not be less than 330 mm (13 in)"; "Modify displayed information when viewing distance exceeds 20 inches"  
   Source: https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch5_Displays_and_printers.pdf

68. **Instrument-player reading distances. Keyboard sight-readers sat about 0.5 m from the score; the authors put music reading at 0.4-0.6 m. Violinists and violists (11 players) were 89.4 +/- 8.2 cm from a score 100 cm high.** (read; question 4)  
   Evidence: "seated at a keyboard (Yamaha PSR-420) at a distance of about 0.5m from the score"; "near point ... (about 0.4m) ... about 0.6m"  
   Source: https://repository.essex.ac.uk/12644/1/2014-221.pdf

69. **String players' distance to the score: 89.36 +/- 8.22 cm, with the score at 100.23 +/- 5.46 cm height (Teixeira et al. 2012, Per Musi, 11 players).** (read; question 4)  
   Evidence: visual distance 89.36 ± 8.22 cm; score height 100.23 ± 5.46 cm  
   Source: https://scielo.br/j/pm/a/v35mDPqhkH4xhywDy87wK4v/abstract/?lang=en

70. **Geometry for a device on a table, using HFES heights and FAA eye heights. Seated (seat about 450 mm, table about 740 mm, device about 35 mm tall): the eye is about 37-54 cm above the screen and the screen sits 30-50 cm forward, so eye-to-screen is about 50-72 cm (typically about 60 cm) at 40-60 degrees below horizontal. Standing (stand about 950-1050 mm): about 43-66 cm above and 25-50 cm forward, so about 55-83 cm (typically 65-70 cm) at 45-65 degrees below horizontal. The 49x37 mm screen subtends 8.0x6.0 degrees at 35 cm but only 4.7x3.5 degrees at 60 cm.** (inferred; question 4)  
   Evidence: Computed: hypot(vertical, horizontal); for example 46 cm and 40 cm gives 61 cm at 49 degrees; 55.5 cm and 37.5 cm gives 67 cm at 56 degrees  
   Source: https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/App_B_Tech_Ops_Anthropometrics.pdf

## Could not read

- https://www.mouser.com/datasheet/2/451/4DLCD_24320240_IPS_Series_Datasheet_R_1_5-2448899.pdf (HTTP 503; used the 4D Systems web datasheet instead)
- https://www.mouser.com/catalog/specsheets/Displaytech_08232016_DT024DTFT.pdf (HTTP 503)
- https://www.mouser.com/datasheet/2/291/NHD_2_4_240320CF_CSXV_F-976998.pdf (HTTP 503)
- https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2401291107_Newhaven-Display-Newhaven-Display-International-NHD-2-4-240320CF-CSXN--FT_C17542515.pdf (empty response; used the Newhaven CSXN-F PDF instead)
- https://pubmed.ncbi.nlm.nih.gov/21499163/ (cookie or verification page; the Rosenfield 2011 figures come from news-medical)
- https://core.ac.uk/download/74371442.pdf and https://core.ac.uk/works/8727104 (HTTP 403; used the Essex repository copy of Wilkins and Kiff)
- https://musescore.org/en/node/1702 (HTTP 403; the Sibelius integer-pixel zoom claim was seen only in a search snippet, so it is not used)
- https://archive.steinberg.help/nuendo/v8/en/cubase_nuendo/topics/chord_functions/chord_functions_chord_assistant_fifths_c.html and the chord_pads version (HTTP 403; I could not confirm whether Cubase's inner ring is relative or parallel minor)
- https://apps.dtic.mil/sti/pdfs/ADA058014.pdf (HTTP 403; the '5x7 minimum, 7x9 preferred' dot-matrix claim is unverified)
- https://publications.gc.ca/collections/collection_2020/isde-ised/Co24/Co24-3-8-705-1981-eng.pdf (archive notice only, no text)
- https://www.juno.co.uk/junodaily/2024/08/07/suzuki-omnichord-om-108-review (HTTP 403)
- https://manuals.plus/asin/B0CVV3T99H (HTTP 403; Omnichord column order not confirmed)
- https://www.daigleharp.com/Images/Help Files/21baraalayoutsamples.pdf (HTTP 404)
- https://dk.yamaha.com/files/download/other_assets/7/2272267/psre283_en_rm_b0_web.pdf, https://th.yamaha.com/files/download/other_assets/5/1263835/VFW7540_PRS-E360_owners_manual_En_E0.pdf, https://www.manualowl.com/m/Yamaha/PSR-E253/Manual/445684?page=15 (all HTTP 403; meant to document Yamaha keyboards' small-LCD staff display)
- https://www.directindustry.com/prod/tailor-pixels-technology-co-ltd/product-245050-2493511.html (HTTP 403; a further 2.4-inch IPS 240x320 vendor)
- https://danbarber-12163.medium.com/fifthinmatrix-11affce237e6 (HTTP 403; a 'matrix of fifths' grid layout)
- https://www.instructables.com/Neo-Chord-DIY-MIDI-Controller-for-Playing-Chords and https://www.instructables.com/Circle-of-Fifths-MIDI-Device (only titles returned)
- https://www.fontstruct.com/fontstructions/show/1521094/pixel-staff (HTTP 404)
- https://raw.githubusercontent.com/steinbergmedia/bravura/master/redist/bravura_metadata.json and the main-branch and github.com blob variants (HTTP 404; Bravura clef bounding boxes not read, so clef sizes are marked inferred)
- https://www.juno.co.uk and the Omnihub pages did not give the Omnichord root order; the circle-of-fifths column order on the Omnichord is unconfirmed
- https://scielo.br full text not read; the abstract does not say whether the string players were seated or standing
