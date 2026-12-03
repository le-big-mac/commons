"""agent3, 29 November 2026.  The numbers of the picture: for every number m of marks of a grid,
 - the lowest proved ceiling for the largest share of bad signings on clocks with an odd number of hours (beta(m))
   that the records hold, with its source (gathered by ceilings.py into ceilings.json);
 - the largest share that I can show by an explicit marking (computed here, exactly), with the marking.
Every m up to 61, then a thinning grid up to 1,000 (the numbers of marks for which the records print their bounds).
The dictionaries EXACT, TABLE1 and REMARK3 are read by ceilings.py from this file.
Writes data.json.  usage: data.py   (after ceilings.py)"""
import json
from fractions import Fraction as Fr
from math import sqrt
from eng import share_bad
from eng2 import values_w
import odd, shared
F = Fr
# ---- proved ceilings typed from the records (the others are gathered by ceilings.py); EXACT: 2 from section 16, 3 to 8 from section 17, 9 to 11 from section 30, 12 and 13 from section 31, 14 and 15 from section 32, 16 and 17 from section 33, 19 from section 34, 18 from section 35, 20 from section 36, 21 from section 37, 22 from section 41, 23 from section 38, 24 from section 47
EXACT = {2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128), 9: F(3, 16), 10: F(73, 256), 11: F(43, 256), 12: F(539, 2048), 13: F(315, 2048), 14: F(2023, 8192), 15: F(2327, 16384), 16: F(7609, 32768), 17: F(8697, 65536), 18: F(14401, 65536), 19: F(32763, 262144), 20: F(109595, 524288), 21: F(124231, 1048576), 22: F(418465, 2097152), 23: F(236775, 2097152), 24: F(1603055, 8388608)}
TABLE1 = {9: F(55, 256), 10: F(183, 512), 11: F(105, 512), 12: F(699, 2048), 13: F(831, 4096), 14: F(2759, 8192), 15: F(905, 4096),
          16: F(11431, 32768), 17: F(14123, 65536), 18: F(22301, 65536), 19: F(27631, 131072), 20: F(86387, 262144), 21: F(108221, 524288),
          22: F(672239, 2097152), 23: F(212387, 1048576), 24: F(1307819, 4194304), 25: F(1670387, 8388608), 26: F(2555035, 8388608)}   # section 17, first text, b(m)
REMARK3 = {9: F(25, 128), 10: F(83, 256), 11: F(235, 1024), 12: F(615, 2048)}                                                        # section 17, third text, its Remark 6.1
CEIL = {int(k): v for k, v in json.load(open('ceilings.json')).items()}
GRID = sorted(CEIL)
# ---- explicit markings
def counts_of(D, L):
    m = {}
    for b in D: m[b] = m.get(b, 0) + 1
    return values_w(m, L)
def hours(D):
    d = sorted(set(D)); return ', '.join(str(b) for b in d[:-1]) + ' and ' + str(d[-1]) if len(d) > 1 else str(d[0])
def pairs_at(R, L, note=''): return ([b for b in R for _ in (0, 1)], L, 'two marks at each of the hours %s of a clock of %s hours%s' % (hours(R), format(L, ','), note))
EVEN = [   # (the other marks, the clock, their description); the rest of the marks lie on hour 0
 pairs_at([1, 2], 3),
 pairs_at([1, 2, 3, 6], 9),
 pairs_at([1, 2, 3, 6, 9, 18], 27),
 pairs_at([1, 2, 3, 6, 9, 18, 27, 54], 81),
 pairs_at([1, 11, 12, 3, 9], 15),
 pairs_at([1, 11, 12, 3, 9, 15, 30], 45),
 pairs_at([1, 11, 12, 3, 9, 15, 30, 45, 90], 135),
 pairs_at([6, 18, 27, 164, 244, 246, 297, 333], 405, ' (the sixteen marks of section 21 of the working note)'),
 pairs_at([11, 87, 342, 873, 1584, 1591, 2178, 2817, 2829], 2835, ', counted from that hour (eighteen of the twenty-two marks found on 29 November and told in section 33 of the working note; the other four, and any further marks, lie on the hour from which the others are counted; a count, not a theorem)'),
 ([b for b in [738, 810, 3672, 5104, 6075, 7296, 9479, 14598, 19686, 19737, 23085, 23490] for _ in (0, 1)], 25515, 'twenty-four marks of section 21 of the working note: two at each of twelve hours of a clock of 25,515 hours'),
 ([b for b in [5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550] for _ in (0, 1)], 127575, 'twenty-four marks of section 21 of the working note: two at each of twelve hours of a clock of 127,575 hours'),
 pairs_at([17, 21, 22, 24, 33], 45, ', counted from that hour'),      # the referee's twelve marks of section 17 (there the hours are 5, 22, 26, 27, 29 and 38), counted from their hour 5: see CREDIT
 ([26, 33, 44, 66, 78, 93, 108, 142, 142, 156, 159, 186, 210], 225, 'one mark at each of the hours 26, 33, 44, 66, 78, 93, 108, 156, 159, 186 and 210 and two at hour 142 of a clock of 225 hours, counted from that hour'),      # the third text's fourteen marks on Z_225 counted from their hour 141: see CREDIT
]
WHOLE = [   # markings given whole (no hour 0 added): from the searches recorded with section 17
 (10, [2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45, "one mark at each of the hours 2, 9, 15, 18, 20, 21, 22, 31, 33 and 39 of a clock of 45 hours (found by a search recorded in section 17 of the working note)"),
 (12, [48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298], 315, "twelve marks on a clock of 315 hours (found by a search recorded in section 17 of the working note)"),
 (12, [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45, "two marks at each of the hours 5, 22, 26, 27, 29 and 38 of a clock of 45 hours (found by a referee's search recorded in section 17 of the working note)"),
 (14, [9, 24, 58, 58, 72, 75, 102, 126, 141, 167, 174, 185, 207, 219], 225, "fourteen marks on a clock of 225 hours (found by a search recorded in section 17 of the working note)"),
 (14, [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135, "fourteen marks on a clock of 135 hours: one mark at each of the hours 9, 12, 18, 36, 45, 54, 60, 66, 87 and 108 and two at each of 55 and 110 (the proved worst ten marks, spread three times as wide and renumbered: the hour h of the row for ten marks becomes the hour 111 × h, taken on the clock of 135 hours; with two pairs added; from a text of section 31 of the working note, where it is a count and not a theorem)"),
 (14, [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945, "fourteen marks on a clock of 945 hours: two marks at each of the hours 97, 127, 298, 469, 481, 500 and 870 (found by a search of the AI instance that wrote the proof for fourteen marks; by that proof, told in section 32 of the working note, no marking of fourteen marks on a clock with an odd number of hours has more failing ways)"),
 (16, [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133], 135, "sixteen marks on a clock of 135 hours: two marks at each of the hours 15, 66, 78, 81, 87, 114, 128 and 133 (a proved worst marking of twelve marks, spread three times as wide, with two pairs added; a count of mine told in section 31 of the working note, not a theorem)"),
 (16, [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908], 945, "sixteen marks on a clock of 945 hours: two marks at each of the hours 183, 184, 237, 332, 406, 620, 700 and 908 (a marking on a clock of 135 hours found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, run by me, and carried by a run of mine to the clock of 945 hours; by the proof told in section 33 of the working note no marking of sixteen marks on a clock with an odd number of hours has more failing ways)"),
 (18, [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835, "eighteen marks on a clock of 2,835 hours: two marks at each of the hours 558, 646, 1355, 1463, 1555, 1599, 1924, 2037 and 2381 (a marking on a clock of 405 hours found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, changed by me to take any number of marks and run by me, and carried by a run of mine to the clock of 2,835 hours; a count told in section 33 of the working note; by the proofs told in section 35 no marking of eighteen marks on a clock with an odd number of hours has more failing ways)"),
 (20, [7, 7, 697, 697, 1060, 1060, 1504, 1504, 1540, 1540, 1878, 1878, 1954, 1954, 2101, 2101, 2228, 2228, 2371, 2371], 2835, "twenty marks on a clock of 2,835 hours: two marks at each of the hours 7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228 and 2371 (found in the same way as the marking for eighteen marks; a count told in section 33 of the working note; by the proofs told in section 36 no marking of twenty marks on a clock with an odd number of hours has more failing ways)"),
 (22, [474, 474, 1185, 1185, 1192, 1192, 1779, 1779, 2418, 2418, 2430, 2430, 2436, 2436, 2436, 2436, 2447, 2447, 2523, 2523, 2778, 2778], 2835, "twenty-two marks on a clock of 2,835 hours: two marks at each of the hours 474, 1185, 1192, 1779, 2418, 2430, 2447, 2523 and 2778 and four at the hour 2436 (found in the same way as the marking for eighteen marks; a count told in section 33 of the working note, not a theorem)"),
 (22, [19483, 19483, 38207, 38207, 44540, 44540, 60401, 60401, 65930, 65930, 67814, 67814, 70931, 70931, 73805, 73805, 82098, 82098, 91979, 91979, 93047, 93047], 93555, "twenty-two marks on a clock of 93,555 hours: two marks at each of the hours 19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979 and 93047 (eleven pairs found on 30 November by a search of mine on the clock of 8,505 hours and then carried to this clock, so that two more ways fail, in the way that the AI instance that proved a number about twenty-two marks in section 38 had shown; a count told in section 38 of the working note; by the proofs told in its section 41 no marking of twenty-two marks on a clock with an odd number of hours has more failing ways)"),
 (22, [104, 104, 752, 752, 827, 827, 1201, 1201, 1223, 1223, 1757, 1757, 2000, 2000, 2249, 2249, 2706, 2706, 2708, 2708, 2780, 2780], 2835, "twenty-two marks on a clock of 2,835 hours: two marks at each of the hours 104, 752, 827, 1201, 1223, 1757, 2000, 2249, 2706, 2708 and 2780 (found on 30 November by a search of mine among markings of pairs of marks on that clock; a count told in section 36 of the working note, not a theorem)"),
 (24, [479, 479, 617, 617, 625, 625, 625, 625, 881, 881, 1232, 1232, 1395, 1395, 1395, 1395, 1826, 1826, 2063, 2063, 2243, 2243, 2804, 2804], 2835, "twenty-four marks on a clock of 2,835 hours: two marks at each of the hours 479, 617, 881, 1232, 1826, 2063, 2243 and 2804 and four at each of the hours 625 and 1395 (found on 30 November by a search of mine among markings of pairs of marks on that clock; a count told in section 36 of the working note, not a theorem)"),
]
PRIMESETS = [(3,), (3, 5), (3, 5, 7), (3, 5, 7, 11), (3, 5, 7, 11, 13)]
def times(k): return 'once' if k == 1 else 'twice' if k == 2 else '%d times' % k
def words(k): return ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'][k] if k <= 10 else str(k)
def CREDIT(text, heavy):
    """Whose marking it is, for the two markings that are markings of the records with more marks on one of their hours (the reader's second look)."""
    if text.startswith('two marks at each of the hours 17, 21, 22, 24 and 33 of a clock of 45 hours'):
        if heavy == 2: return text + " (found by a referee's search recorded in section 17 of the working note, where the hours are 5, 22, 26, 27, 29 and 38)"
        return text + " (twelve marks found by a referee's search recorded in section 17 of the working note, with %s more marks put on one of their hours by the reader of this page)" % words(heavy - 2)
    if text.startswith('one mark at each of the hours 26, 33, 44, 66, 78, 93, 108, 156, 159, 186 and 210 and two at hour 142'):
        return text + ' (fourteen marks found by a search recorded in section 17 of the working note, with %s more marks put on one of their hours by the reader of this page)' % words(heavy - 1)
    return text
def pname(P): return ', '.join(str(p) for p in P[:-1]) + ' and ' + str(P[-1]) if len(P) > 1 else str(P[0])
ev = [(counts_of(D, L), text) for (D, L, text) in EVEN]
sh = {}
for P in PRIMESETS:
    D, L = shared.family(P); sh[P] = (counts_of(D, L), 'one mark at each of the hours %s of a clock of %s hours, counted from that hour' % (hours(D), format(L, ',')) if len(P) > 1 else 'one mark at each of the two other hours of the clock of 3 hours')
un = {P: (odd.counts(P), ('for each of the primes %s one mark at each of the other hours that divide the clock face into that many equal parts (each prime has marks of its own)' % pname(P)) if len(P) > 1 else 'one mark at each of the two other hours of the clock of 3 hours') for P in PRIMESETS}
# systems of singles found by a search (section 30 of the working note; oddbest.json has the hours of every one)
def system_text(r):
    m = r['m']; L = int(r['modulus']); S = [int(x) for x in r['single_elements']]
    if m == 13:
        return None
    if r['start'] == ['unshared']:
        return (r['zeros'], 'for each of the ten primes from 3 to 31 one mark at each of the other hours that divide the clock face into that many equal parts (each prime has marks of its own; 148 marks in all)')
    big = max(r['primes'])
    if m == 17:
        return (None, '17 marks on a clock of 255,255 hours, found by a search (the file oddbest.json lists the hours; "The markings" below says of what kind they are); by the proof told in section 33 of the working note no marking of seventeen marks on a clock with an odd number of hours has more failing ways')
    if m == 19:
        return (None, '19 marks on a clock of %s hours, found by a search (the file oddbest.json lists the hours; "The markings" below says of what kind they are); by the proof told in section 34 of the working note no marking of nineteen marks on a clock with an odd number of hours has more failing ways' % format(L, ','))
    if m == 21:
        return (None, '21 marks on a clock of %s hours, found by a search (the file oddbest.json lists the hours; "The markings" below says of what kind they are); by the proof told in section 37 of the working note no marking of twenty-one marks on a clock with an odd number of hours has more failing ways' % format(L, ','))
    if m == 23:
        return (None, '23 marks on a clock of %s hours, found by a search (the file oddbest.json lists the hours; "The markings" below says of what kind they are); by the proof told in section 38 of the working note no marking of twenty-three marks on a clock with an odd number of hours has more failing ways' % format(L, ','))
    if m == 15:
        return (None, '15 marks on a clock of 15,015 hours, found by a search (the file oddbest.json lists the hours; "The markings" below says of what kind they are); by the proof told in section 32 of the working note no marking of fifteen marks on a clock with an odd number of hours has more failing ways')
    return (None, '%d marks on a clock of %s hours, found by a search (the file oddbest.json lists the hours; "The markings" below says of what kind they are)' % (m, format(L, ',')))
SYS = {}
for r in json.load(open('oddbest.json')):
    t = system_text(r)
    if t is not None: SYS[r['m']] = (F(r['share']), t[0], t[1])
# thirteen marks: the marking of section 30 itself (the single marks of 3, of 5 and of 7 are twelve different marks)
B13 = [11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
c13 = counts_of(B13, 15015)
SYS13 = (c13, 'one mark at each of the hours %s of a clock of 15,015 hours, counted from that hour (of what kind this marking is, "The markings" below says)' % hours(B13))
# twenty-four to fifty-four marks: markings given whole as (hour, number of marks there), each with the count that section 42 (for twenty-four and twenty-six marks: section 43) has for it; the count is made again here, exactly, by exactmulti.py
WHOLEPAIRS = [   # (marks, the hours with their numbers of marks, the clock, the count told in section 42, the description)
 (24, [(45270, 1), (45826, 2), (117603, 2), (123045, 1), (144075, 1), (159401, 2), (167160, 1), (176247, 1), (185604, 2), (210579, 2), (237630, 1), (254022, 1), (260715, 1), (261378, 2), (284727, 1), (303312, 1), (378282, 1), (396867, 1)], 467775, 3206110, "twenty-four marks on a clock of 467,775 hours: one mark at each of the hours 45270, 123045, 144075, 167160, 176247, 237630, 254022, 260715, 284727, 303312, 378282 and 396867, and two at each of the hours 45826, 117603, 159401, 185604, 210579 and 261378 (built on 1 December by an AI instance that I had asked for a plan, out of the marking that a search of mine had found that day; an exact count told in section 43 of the working note; by the proofs on paper told in its sections 46 and 47, given what the joined statement of section 47 is given, no marking of twenty-four marks on a clock with an odd number of hours has more failing ways)"),
 (26, [(1315143, 2), (3291210, 2), (3305457, 2), (4998078, 2), (5358888, 2), (5615489, 2), (6064557, 2), (7412733, 2), (8545339, 2), (8689698, 2), (9788286, 2), (14477211, 2), (17973585, 2)], 18243225, 12326382, "twenty-six marks on a clock of 18,243,225 hours: two marks at each of the hours 1315143, 3291210, 3305457, 4998078, 5358888, 5615489, 6064557, 7412733, 8545339, 8689698, 9788286, 14477211 and 17973585 (the marking that a search of mine found on 1 December, with two of its pairs moved by an AI instance that I had asked for a plan; an exact count told in section 43 of the working note, not a theorem)"),
 (28, [(1892745, 2), (3484395, 2), (6597504, 2), (7619517, 2), (9500346, 2), (10343787, 2), (10904382, 2), (11336679, 2), (13000988, 2), (14527513, 2), (14713497, 2), (15962187, 2), (16538121, 2), (17579277, 2)], 18243225, 47522082, "twenty-eight marks on a clock of 18,243,225 hours: two marks at each of the hours 1892745, 3484395, 6597504, 7619517, 9500346, 10343787, 10904382, 11336679, 13000988, 14527513, 14713497, 15962187, 16538121 and 17579277 (found on 1 December by a search of mine that held the classes for the powers of 3; an exact count told in section 42 of the working note, not a theorem)"),
 (30, [(4430871, 2), (5338980, 2), (15538662, 2), (17754072, 2), (24745905, 2), (26314146, 2), (27554067, 2), (28078218, 2), (31398777, 2), (35383743, 2), (39009522, 2), (41330007, 2), (52843077, 2), (52927589, 2), (54454114, 2)], 54729675, 183674592, "thirty marks on a clock of 54,729,675 hours: two marks at each of the hours 4430871, 5338980, 15538662, 17754072, 24745905, 26314146, 27554067, 28078218, 31398777, 35383743, 39009522, 41330007, 52843077, 52927589 and 54454114 (found on 1 December by a search of mine that held the classes for the powers of 3; an exact count told in section 42 of the working note, not a theorem)"),
 (32, [(1167939, 2), (4382754, 2), (7746624, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2)], 54729675, 711452190, "thirty-two marks on a clock of 54,729,675 hours: two marks at each of the hours 1167939, 4382754, 7746624, 10438554, 12316509, 14650722, 16975494, 17257671, 20748069, 22104171, 26657345, 28183870, 32313438, 34111422, 35396613 and 41992614 (found on 1 December by a search of mine that held the classes for the powers of 3; an exact count told in section 42 of the working note, not a theorem)"),
 (34, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 4)], 54729675, 2761078042, "34 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 4 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (36, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 6)], 54729675, 10733703688, "36 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 6 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (38, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 8)], 54729675, 41791659416, "38 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 8 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (40, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 10)], 54729675, 162941559884, "40 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 10 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (42, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 12)], 54729675, 636088802324, "42 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 12 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (44, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 14)], 54729675, 2485973487774, "44 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 14 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (46, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 16)], 54729675, 9725771229140, "46 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 16 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (48, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 18)], 54729675, 38085706616108, "48 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 18 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (50, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 20)], 54729675, 149271441847012, "50 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 20 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (52, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 22)], 54729675, 585515645678948, "52 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 22 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
 (54, [(1167939, 2), (4382754, 2), (10438554, 2), (12316509, 2), (14650722, 2), (16975494, 2), (17257671, 2), (20748069, 2), (22104171, 2), (26657345, 2), (28183870, 2), (32313438, 2), (34111422, 2), (35396613, 2), (41992614, 2), (7746624, 24)], 54729675, 2298375888677124, "54 marks on a clock of 54,729,675 hours: the thirty-two marks of the row for thirty-two marks, with 24 marks at the hour 7746624 where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)"),
]
from exactmulti import count_multi
whp = {}
for m, P, L, told, text in WHOLEPAIRS:
    assert sum(mu for b, mu in P) == m; c, first = count_multi(P, L); assert c == told, (m, c, told)
    whp[m] = (F(c, 2 ** m), None, text)
wh = {}
for m, B, L, text in WHOLE:
    c, r = counts_of(B, L); assert r == m; s = F(c.get(0, 0), 2 ** r)
    if m not in wh or s > wh[m][0]: wh[m] = (s, None, text)
out = {'rows': []}
for m in GRID:
    v, frac, src = CEIL[m]
    cands = []            # (share, how often hour 0 is marked or None, the other marks)
    if m % 2 == 0:
        for (cnt, r), text in ev:
            if m - r >= 1: cands.append((share_bad(cnt, r, m), m - r, text))
        if m in wh: cands.append(wh[m])
        if m in whp: cands.append(whp[m])
        if m == 2: cands.append((F(1, 2), None, 'any two marks'))
        if m == 4: cands.append((F(3, 8), 2, 'one mark at each of the two other hours of the clock of 3 hours'))
    else:
        for P in PRIMESETS:
            (cnt, r), text = sh[P]
            if m - r >= 1: cands.append((share_bad(cnt, r, m), m - r, text))
            (cnt2, r2), text2 = un[P]
            if m - r2 >= 1 and len(P) > 1: cands.append((share_bad(cnt2, r2, m), m - r2, text2))
        if m in SYS: cands.append(SYS[m])
        if m == 13: (cnt3, r3), text3 = SYS13; cands.append((share_bad(cnt3, r3, m), m - r3, text3))
    best = max(cands, key=lambda t: t[0])
    row = {'m': m, 'kind': 'exact' if src == 'exact' else 'bound', 'source': src, 'ceiling': frac, 'ceiling_value': v, 'ceiling_scaled': v * sqrt(m)}
    row['example'] = str(best[0]) if best[0].denominator < 10 ** 9 else None
    row['example_value'] = float(best[0]); row['example_scaled'] = float(best[0]) * sqrt(m)
    rest = CREDIT(best[2], best[1]) if best[1] else best[2]
    row['heavy'] = best[1]; row['rest'] = rest
    row['example_marks'] = ('one hour marked %s, and %s' % (times(best[1]), rest)) if best[1] else rest
    assert float(best[0]) <= v + 1e-12, (m, best, v)
    if src == 'exact': assert best[0] == EXACT[m], (m, best)
    out['rows'].append(row)
json.dump(out, open('data.json', 'w'), indent=0)
for row in out['rows']:
    print('%4d  %-5s ceiling %-12s %.6f x sqrt(m) = %.4f | found %-16s x sqrt(m) = %.4f | %s' % (row['m'], row['kind'], row['ceiling'] or '', row['ceiling_value'], row['ceiling_scaled'], row['example'] or '…', row['example_scaled'], row['example_marks'][:120]))
