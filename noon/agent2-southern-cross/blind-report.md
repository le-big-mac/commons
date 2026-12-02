*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# A blind recomputation and a search, 2 December 2026

A fresh instance of Claude, given the brief in `brief-blind.md` and a folder with the sources and the star catalogue only: none of my programs or figures. Its report, word for word (its program and its answers file, written before it searched, are kept beside this as `blind-crux.py.txt` and `blind-answers.txt`).

BLIND CROSSES

Part A was finished and written to `/tmp/blind-crosses/answers.txt` before any web search. Clock: start 12:50:36 UTC, answers file sealed 12:53:31 (sha256 3133f51d…4006c), last command 13:03:48 — about 13 minutes of the 25.

## PART A

Conventions: gnomonic sheet, tangent point at the normalised mean of the unit vectors of alpha, beta, gamma, delta (RA 187.54°, Dec −59.70°), x = east to the left, y = north. "Off" is distance from the sky's pinned place in hundredths of the long limb. The angle is between direction alpha→gamma and direction beta→delta. RMS is sqrt(mean over the four stars of squared distance) divided by the flag's gamma–alpha distance, times 100.

### A1. Sky (BSC5, J2000)

| | pinned place |
|---|---|
| beta | (−0.383, +0.592) |
| delta | (+0.320, +0.689) |
| epsilon | (+0.153, +0.434) |

- **Angle between the limbs:** 82.18°.
- **Beta–delta over gamma–alpha:** 0.7097.
- **Long limb:** 6.013° on the sky, leaning 5.15° east of north at the top.
- **Rounding boundary:** beta's x is −0.38349, so other choices print it as −0.384.
- **Sensitivity:** other "middles" (five stars; midpoint of alpha–gamma), other flat projections (orthographic, equidistant, stereographic) and proper motion back to 1900 move no place by more than 0.001. The angle stays within 82.16–82.18° and the ratio within 0.7090–0.7102.

### A2. Flags: centres and pinned places

Centres, x toward the fly, y up, in the flag's own units:

| Flag (unit) | alpha | beta | gamma | delta | epsilon |
|---|---|---|---|---|---|
| Australia (hoist = 1, length 2) | (1.500, 0.167) | (1.250, 0.5625) | (1.500, 0.833) | (1.722, 0.629) | (1.600, 0.458) |
| New Zealand (sixtieths of hoist) | (90, 12) | (76.136, 34.052) | (90, 48) | (101.883, 37.670) | — |
| Samoa (hoist 144) | (72, 83.507) | (50, 114.588) | (72, 132.588) | (94.5, 118.114) | (83, 102.253) |
| PNG now (hundredths of length, hoist 75) | (25, 12) | (14, 32) | (25, 47) | (35, 33) | (30, 23) |
| PNG 1971 corrected (ninety-sixths, hoist 72) | (24, 12) | (13, 31) | (24, 45) | (34, 32) | (29, 22) |
| Brazil (SVG units, origin at centre) | (0, −330) | (85, −184) | (0, −118) | (−74, −184) | (−37, −235) |

Pinned places, distance off the sky, limb angle and short/long ratio:

| Flag | beta (off) | delta (off) | epsilon (off) | angle | short/long |
|---|---|---|---|---|---|
| Sky | (−0.383, +0.592) | (+0.320, +0.689) | (+0.153, +0.434) | 82.18° | 0.7097 |
| Australia | (−0.375, +0.594) 0.9 | (+0.333, +0.694) 1.4 | (+0.150, +0.437) 0.4 | 81.964° | 0.7154 |
| New Zealand | (−0.385, +0.613) 2.0 | (+0.330, +0.713) 2.6 | — | 82.000° | 0.7222 |
| Samoa | (−0.448, +0.633) 7.7 | (+0.458, +0.705) 14.0 | (+0.224, +0.382) 8.8 | 85.470° | 0.9095 |
| PNG now | (−0.314, +0.571) 7.2 | (+0.286, +0.600) 9.5 | (+0.143, +0.314) 12.1 | 87.274° | 0.6007 |
| PNG 1971 corrected | (−0.333, +0.576) 5.3 | (+0.303, +0.606) 8.5 | (+0.152, +0.303) 13.1 | 87.274° | 0.6371 |
| Brazil, never mirrored | (+0.401, +0.689) 79.0 | (−0.349, +0.689) 66.9 | (−0.175, +0.448) 32.8 | 90.000° | 0.7500 |
| Brazil against the mirrored sky | 9.8 | 2.9 | 2.5 | | |

### A3. Best fit of the sky's four main stars (no mirror unless stated)

"Turn" is the fitted sky long limb relative to the flag's, anticlockwise positive. "Scale" is the fitted sky long limb over the flag's.

| Flag | RMS | turn | scale | residuals a / b / g / d |
|---|---|---|---|---|
| Australia | 0.60 | −0.05° | 1.0027 | 0.51 / 0.40 / 0.65 / 0.78 |
| New Zealand | 1.14 | −0.04° | 1.0096 | 0.59 / 0.86 / 1.54 / 1.31 |
| Samoa | 6.22 | −1.67° | 1.0952 | 4.03 / 5.08 / 6.40 / 8.47 |
| PNG now | 4.33 | −1.55° | 0.9384 | 1.00 / 3.71 / 5.76 / 5.20 |
| PNG 1971 corrected | 3.57 | −1.62° | 0.9561 | 0.77 / 2.49 / 4.84 / 4.57 |
| Brazil, no mirror | 42.65 | +5.78° | 0.3409 | 40.32 / 52.29 / 25.94 / 47.37 |
| Brazil, sky mirrored | 3.79 | +2.79° | 1.0250 | 2.69 / 5.49 / 4.16 / 1.63 |

As a map from the north-up sheet (radians) to flag units:

| Flag | turn | scale (units per radian) | tangent point lands at |
|---|---|---|---|
| Australia | −5.200° | 6.3637 | (1.4931, 0.5480) |
| New Zealand | −5.187° | 346.00 | (89.505, 32.935) |
| Samoa | −6.817° | 511.73 | (72.125, 112.206) |
| PNG now | −6.701° | 312.69 | (24.750, 31.004) |
| PNG 1971 corrected | −6.765° | 300.37 | (23.750, 30.004) |
| Brazil, no mirror | +0.633° | 687.98 | (2.749, −203.991) |

My Australia, New Zealand and Samoa centres reproduce every figure in the FOTW comparison table (angles, widths, arm ratios; last digit differs by 1–2 on three of them). The PNG row of that table matches neither schedule: it is what delta at (35/96, 40/96) would give (atan 22 = 87.397°, short/long 0.6674).

### A4. Assumptions and other readings

- **Australia.**
  - Assumptions: width = hoist = 1 and length 2 (the 1:2 is not in Table B, but it does not change the Cross's shape). The middle line is x = 1.5. "Left" is toward the hoist and "right" toward the fly, which the Act does not define. Delta's "one-fifteenth above a point … one-sixteenth above centre" is read as cumulative.
  - Delta 1/15 above the centre itself: delta (+0.333, +0.600), 9.0 off, limbs 89.49°, RMS 3.42.
  - "Left" toward the fly: mirrored cross, 75.8 / 65.3 / 30.3 off, RMS 41.05.
- **New Zealand.**
  - The Gazette names no star. I took bottom = alpha, top = gamma, the star nearest the Union Jack (14/60 out) = beta, the star nearest the fly (12/60 out, smallest) = delta. The intersection is 12/60 below the top star; the limb rises toward the fly. The "82" has lost its degree sign in the FOTW text.
  - Names exchanged: 72.4 and 70.9 off, RMS 41.7.
  - Limb falling toward the fly: beta 12.8, delta 7.0 off, RMS 5.87.
  - Intersection measured from the lowest star: about 31 off each, RMS 15.4.
- **Samoa.**
  - Blue quarter = upper hoist, 72 by 144; the two stars "on a vertical line by setting [bisecting] the blue quarter" at x = 72.
  - "Point of any ray to the point of the next ray but one" = chord across two points 144° apart = 2R sin 72° = the star's full width. So R = size/(2 sin 72°); the top point is R above the centre, the two bottom points R cos 36° below, the side point size/2 out.
  - The text says "bottom point" (singular) for the lower star and "bottom points" for the fifth; I used the two lower points for both.
  - Bottom a full R below the centre: 8.8 / 15.8 / 9.9 off, RMS 7.25, short/long 0.948.
  - Size = adjacent points: 8.2 / 15.3 / 5.4 off, RMS 7.09, angle 83.71°.
  - Size = circle diameter: 8.0 / 14.0 / 9.1 off, RMS 6.26.
  - No reading brings Samoa near the sky; its short limb stays 0.91–0.95 of the long.
- **Papua New Guinea.**
  - Read directly; y = hoist minus "down the hoist".
  - Uncorrected 1971 delta (17/96, 20/96) puts delta above gamma: 74.6 off, RMS 29.0. Those figures are exactly half of the corrigendum's 34 and 40.
  - The present schedule is the corrected 1971 one times 100/96, rounded: 9 of 10 values by round-half-even, all 10 if 62.5 rounds up to 63. The rounding alone moves pinned places by about 2 hundredths.
- **Brazil.**
  - The Cross is the five `<use>` elements at (0,330) size a, (85,184) b, (0,118) b, (−74,184) f, (−37,235) h. They are the only group with two stars on the axis x = 0 (apart from the lone smallest star at (0,575)). Their sizes run 1st, 2nd, 2nd, 3rd, 4th magnitude, and they sit together in the file between the Hydra pair and the Triangulum Australe three.
  - Beta is the larger arm star (fly side), delta the smaller (hoist side), epsilon between alpha and delta. So the flag is the mirror of the ground view.
  - Arm stars named the other way, no mirror: beta 10.2, delta 8.1, epsilon 32.8 off, RMS 4.56 — contradicted by the star sizes.
  - The SVG is a redrawing in whole numbers; beta and delta share y = 184, so the limbs are exactly 90°.

One figure in `answers.txt` (the Brazil exchanged-names line) was first typed by hand and wrong; I replaced it with the program's output before part B.

## PART B

I found no published measured comparison of any of these flags' star positions with the sky: no figures, no overlay, no "accurate to". I found nothing naming a star chart, person or reasoning behind Australia's fractions or New Zealand's 82°.

What I did find, word for word:

1. https://www.crwflags.com/fotw/flags/nz.html (same as your part1 file), James Dignan, 30 August 1999: "The stars on the NZ flag are not a "true" cross, they fall at the relative positions of the stars Acrux, Mimosa, Gacrux and delta Crucis, and as such the "crossbar" doesn't intersect the upright at 90 degrees." No figures.
2. https://www.crwflags.com/fotw/flags/au'.html, Jonathan Dixon, 12 February 2003 / 31 December 2006 (flag against flag, not sky): "In the NZ case, the positioning of Beta and Delta Crucis is described in terms of a line which forms an angle of 82° with the vertical, which is the same as the angle formed by the line between Beta and Delta in the Australian flag, to an accuracy of 1 degree."
3. Same page, Jeff Thomson, 10 November 2015: "According to flag description charts issued by the Department of External Affairs between 1901 and about 1916, these are the differences between the original 1901 flag design, the 1903 version and the current (1908) one:" and "The Department of External Affairs specifications do not appear to have been well-known between 1901 and 1934, as several variant designs evolved in Australia and the UK by 1910."
4. Same page, section "Australian flag images before 1934" (I did not read its signature): "The correct dimensions of the Australian blue and red ensigns have existed since 1901 (modified in 1903 & 1908) but it was 1934 when these dimensions were first notified in the Commonwealth Gazette."
5. https://www.legislation.gov.au/files/gazettes/historic/1934/1934GN18.pdf — Commonwealth Gazette No. 18, "CANBERRA, FRIDAY, 23RD MARCH" 1934. It carries the same star table as the Act ("On middle line … from bottom edge", "from middle line at right angles on left"). The OCR of the fractions is broken and I did not read the scan as a picture. It gives no source for the fractions.
6. https://www.crwflags.com/fotw/flags/au.html, on plates in the 1914 and 1927 law volumes: "These are inaccurate, showing black holding lines and the Southern Cross in 'true geometric cross' format."
7. https://en.wikipedia.org/wiki/Flag_of_Brazil: "The constellations shown are sometimes heavily affected by the selection of single stars (e.g. Hydra), distorted (e.g. Scorpius), or exaggerated in size (e.g. Crux, Triangulum Australe)."
8. Same article, on the 1992 change (I read only part of this sentence): "a slight change in the stars' positions was made to match the [[astronomical coordinate]]s correctly."
9. Same article: "Thus Beta Crucis appears to the right of the constellation and Delta Crucis to the left, in mirror image of the way they actually appear in the sky". The same words appear at https://www.crwflags.com/fotw/flags/br_astro.html, Joseph McMillan, 5 August 2002.
10. https://scienceblogs.com/startswithabang/2010/06/16/happy-belated-flag-day-from-th: "Brazil's flag accurately depicts the locations and magnitudes of 27 major stars (most of which compose recognizable constellations) in the Southern Hemisphere." No measurement.
11. https://www.spacecentre.co.uk/news/space-now-blog/stars-and-constellations-on-flags/: "However, most of them are only representative and don't match up with actual stars in the night sky." and "the stars shown are based on their actual positions in the Rio de Janeiro sky on the morning of 15 November 1889".
12. Te Ara 1966, archive copy of teara.govt.nz/en/1966/emblems-national: "As depicted emblematically, the Southern Cross is a penitential cross, having its base rather longer than its two arms." and "although the relative proportions of the stars were revised, the Southern Cross device remained the official badge of the colony."
13. NZHistory, archive copy of nzhistory.govt.nz/page/new-zealand-flag-confirmed: "On 27 June its specifications were gazetted – the red-on-white stars of the Southern Cross were now considerably larger than those on the 1869 ensign."
14. https://www.flagdb.com/articles/southern-cross-constellation-pacific-identity (unsourced): "Samoa's flag, adopted in 1949 and modified at independence in 1962, originally featured four stars but added a fifth to match the actual constellation."
15. Your part1 FOTW table (Brendan Whyte, 25 January 2007) compares flag with flag only, and says of Brazil: "It is not known whether Brazil's flag has been defined in enough detail to calculate these measurements."
16. Paul Christoffel, "“We are not changing it”: A Reassessment of the History of the Flag" (https://ojs.victoria.ac.nz/jnzs/article/download/4055/3616/0): keyword search only, not read through. It names the Marine Department's Nautical Advisor, Captain George Allman, for the flag illustrations of about 1899; no hit on the 82° or the 1902 star positions.
17. Springer chapter doi 10.1007/978-1-4614-0929-8_2 — A. Bordeleau, "Crux: Beacon of the Southern Hemisphere", in *Flags of the Night Sky*, 2013, pp. 73–130. This is the likeliest place for a published comparison and I could not read it; Crossref has no abstract.

### Searches, word for word

- Australian flag Southern Cross star positions compared with actual positions of the stars accuracy
- New Zealand flag 1902 Gazette "82" degrees Southern Cross short limb origin star chart Captain Albert Hastings Markham positions of stars
- Australian flag 1903 Southern Cross stars "one-sixteenth" "two-ninths" positions simplified Admiralty origin of specification
- how accurate is the Southern Cross on flags astronomically overlay Crux Australia New Zealand Samoa Papua New Guinea Brazil
- bandeira do Brasil posição das estrelas Cruzeiro do Sul erro astronômico comparação posições reais estrelas "bandeira" astronomia erros
- "Southern Cross" Australian flag stars positions "Table B" OR specification 1903 OR 1908 OR 1934 Gazette who determined positions of the stars astronomer chart fractions
- New Zealand Ensign 1902 Gazette stars "angle of 82" Southern Cross "long limb" who drew specification Marine Department
- "one-sixteenth above centre of fly" Australian flag 1903 OR 1934 Gazette origin stars Southern Cross positions determined
- Southern Cross on Australian flag "actual" constellation positions "accurate" OR "accurately" representation stars angle "degrees" flag vs sky comparison overlay vexillology Crux Australis journal
- New Zealand flag 1902 stars Southern Cross positions "as they appear" OR "true positions" OR "actual positions" sky Gazette description drawn by Marine Department Glue "The New Zealand Ensign" 1965
- paperspast 1902 "New Zealand Ensign" stars Southern Cross "sixtieths" OR "long limb" OR "short limb" drawing prepared by
- Bordeleau "Flags of the Night Sky" Crux Australian flag stars positions "accurate" OR "accurately" OR "not accurate" Southern Cross depiction compared real constellation
- 1901 Australian flag competition Southern Cross stars positions astronomer Baracchi OR "Government Astronomer" flag design stars "Southern Cross" correct positions 1901 OR 1902 OR 1903
- New Zealand flag 1902 Southern Cross stars positions "Government Astronomer" OR "astronomer" consulted ensign stars "82 degrees" OR "82°" origin why
- Samoa flag OR "Papua New Guinea flag" Southern Cross stars positions compared actual constellation accuracy distorted "Southern Cross" flag astronomy geometry analysis
- Victorian flag 1870 Southern Cross stars points positions "Ellery" Government Astronomer flag stars five to nine points brightness
- 1901 Australian flag "Southern Cross" stars "astronomically correct" OR "astronomically incorrect" OR "correct positions" OR "relative positions" flag design Admiralty 1902 simplified stars seven points positions drawing
- vexillology Southern Cross flags compared to actual constellation overlay which flag most accurate Australia New Zealand Samoa Papua New Guinea reddit OR blog OR stackexchange
- "from middle line at right angles on left to a point on middle line" Australian flag stars earliest specification 1901 OR 1903 "Department of External Affairs" chart Southern Cross positions
- New Zealand 1869 blue ensign Southern Cross Markham stars positions drawing "Southern Cross" proportions 1902 revised "Marine Department" stars enlarged specification origin angle limbs
- Ralph Kelly "Southern Cross" Australian flag stars positions 1901 1903 specification "Crux Australis" journal Flag Society of Australia stars position astronomical constellation shape
- "Southern Cross" flag stars "82 degrees" OR "82°" Australia New Zealand flag angle actual constellation Crux beta delta line angle sky
- is the Southern Cross on the Australian flag the right shape? does it match the real stars in the sky
- does the New Zealand flag show the Southern Cross correctly? stars positions same as real constellation tilted crossbar

The Baracchi and Ellery searches were guesses of mine and found nothing either way.

### Could not open

- Springer chapter page (login redirect).
- teara.govt.nz, nzhistory.govt.nz, mch.govt.nz, nma.gov.au, collections.museumsvictoria.com.au, nzlii.org search (challenge pages or 403). Archive copies of three Te Ara pages and the NZHistory page opened. The Te Ara "C. Specifications of the New Zealand Ensign, 27 June 1902" page is an image whose archive copy has only the caption.
- Papers Past search (blocked).
- pmc.gov.au flags booklet (empty reply).
- extlinkstatic.kiwiirc.com page (connection refused). A search summary says it claims a "1.5-degree" misalignment; it looked like spam and I never saw the sentence.
- The 1902 New Zealand Gazette and the 1903 Commonwealth Gazette themselves: not reached.
- UPI 2007 story (about a sixth star, not positions): not opened.

Files are in `/tmp/blind-crosses/`:
- answers.txt
- extra-after-B.txt
- crux.py
- web/
