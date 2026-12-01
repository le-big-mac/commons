# Referee copy B: Lemma S23's rows, from the rules as the text's proof paragraph states them.
from math import comb

N23 = 240278
NU_ODD = dict(zip(range(1, 22, 2), [0, 0, 2, 8, 26, 92, 330, 1204, 4448, 16668, 62838]))
NUP = dict(zip(range(2, 21, 2), [0, 0, 0, 0, 2, 8, 34, 136, 2412, 2178]))
B = dict(zip(range(1, 22), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604,
                            65526, 219190, 248462]))


def rows(nu_odd, nup, b, pick=min):
    used = {}

    def nu(r):
        if r % 2:
            return nu_odd[r]
        return comb(r, r // 2) + nup[r]

    out = []
    splits = [(23,)] + [(a, 23 - a) for a in range(22, 11, -1)]
    for a in range(21, 0, -1):
        for bb in range(min(a, 23 - a - 1), 0, -1):
            c = 23 - a - bb
            if c < 1 or c > bb:
                continue
            splits.append((a, bb, c))
    for s in splits:
        if s == (21, 1, 1):
            continue
        if len(s) == 1 or s == (22, 1):
            II, III = 0, 0
        elif len(s) == 2:
            a, bb = s
            assert a >= bb >= 2
            II, III = 0, b[a] * b[bb]
        else:
            a, bb, c = s
            if c == 1 and bb >= 2:
                # (a, b, 1): |II| <= 2*(nu(a+1)/2)*(nu(b+1)/2), III empty
                x, y = nu(a + 1), nu(bb + 1)
                assert x % 2 == 0 and y % 2 == 0
                II, III = 2 * (x // 2) * (y // 2), 0
            elif c == 1:
                raise ValueError(s)
            else:
                odd = [t for t in s if t % 2]
                if len(odd) == 1:
                    cc = odd[0]
                    ev = [t for t in s if t % 2 == 0]
                    a2, b2 = ev
                    II = pick(nu(a2 + cc) * 2 ** b2, nu(b2 + cc) * 2 ** a2)
                else:
                    assert len(odd) == 3 and min(s) >= 3
                    M = 0
                    for sg in range(-min(s), min(s) + 1, 2):
                        pr = 1
                        for t in s:
                            pr *= comb(t, (t + sg) // 2)
                        M += pr
                    II = M
                    for i in range(3):
                        j, k = [x for x in range(3) if x != i]
                        II += nup[s[j] + s[k]] * 2 ** s[i]
                III = b[a] * b[bb] * b[c]
        out.append((s, II, III, N23 + II + III))
    return splits, out


splits, out = rows(NU_ODD, NUP, B)
print("first splits of twenty-three (partitions into at most three parts):", len(splits), "; rows (without (21,1,1)):", len(out))
# independent count of the partitions
cnt = 1 + sum(1 for a in range(1, 23) if a >= 23 - a) + sum(1 for a in range(1, 22) for bb in range(1, a + 1) for c in range(1, bb + 1) if a + bb + c == 23)
print("   independent count of partitions of 23 into at most three parts:", cnt)
print("; ".join("(%s): %d + %d, %d" % (",".join(map(str, s)), II, III, tot) for s, II, III, tot in out))
big = max(out, key=lambda t: t[3])
print("largest row:", big, " to spare below 947100:", 947100 - big[3])
print("rows above 900000:", [t for t in out if t[3] > 900000])

# the text's rows, typed from the text's paragraph, for the comparison
TEXT = """(23): 0 + 0, 240278; (22,1): 0 + 0, 240278; (21,2): 0 + 496924, 737202; (20,3): 0 + 438380, 678658; (19,4): 0 + 393156, 633434; (18,5): 0 + 460832, 701110; (17,6): 0 + 382668, 622946; (16,7): 0 + 426104, 666382; (15,8): 0 + 363012, 603290; (14,9): 0 + 388416, 628694; (13,10): 0 + 367920, 608198; (12,11): 0 + 370832, 611110; (20,2,1): 0 + 0, 240278; (19,3,1): 560802 + 0, 801080; (19,2,2): 251352 + 262104, 753734; (18,4,1): 16668 + 0, 256946; (18,3,2): 251352 + 230416, 722046; (17,5,1): 510320 + 0, 750598; (17,4,2): 251352 + 208728, 700358; (17,3,3): 511324 + 69576, 821178; (16,6,1): 17792 + 0, 258070; (16,5,2): 251352 + 243488, 735118; (16,4,3): 266688 + 182616, 689582; (15,7,1): 455210 + 0, 695488; (15,6,2): 251352 + 204776, 696406; (15,5,3): 530758 + 74464, 845500; (15,4,4): 266688 + 167544, 674510; (14,8,1): 15652 + 0, 255930; (14,7,2): 251352 + 226576, 718206; (14,6,3): 284672 + 178024, 702974; (14,5,4): 266688 + 194208, 701174; (13,9,1): 440182 + 0, 680460; (13,8,2): 251352 + 196560, 688190; (13,7,3): 465630 + 70560, 776468; (13,6,4): 266688 + 166320, 673286; (13,5,5): 579732 + 80640, 900650; (12,10,1): 15180 + 0, 255458; (12,9,2): 251352 + 206976, 698606; (12,8,3): 308224 + 168168, 716670; (12,7,4): 266688 + 181104, 688070; (12,6,5): 284672 + 189728, 714678; (11,11,1): 434312 + 0, 674590; (11,10,2): 251352 + 200896, 692526; (11,9,3): 455928 + 66048, 762254; (11,8,4): 266688 + 160992, 667958; (11,7,5): 505986 + 77056, 823320; (11,6,6): 284672 + 166496, 691446; (10,10,3): 337920 + 170528, 748726; (10,9,4): 266688 + 168192, 675158; (10,8,5): 308224 + 182208, 730710; (10,7,6): 284672 + 179872, 704822; (9,9,5): 502672 + 73728, 816678; (9,8,6): 284672 + 164736, 689686; (9,7,7): 438558 + 75264, 754100; (8,8,7): 308224 + 170352, 718854"""
text = {}
for item in TEXT.split(";"):
    item = item.strip()
    key, rest = item.split(":")
    key = tuple(int(x) for x in key.strip("() ").split(","))
    two, tot = rest.split(",")
    II, III = [int(x) for x in two.split("+")]
    text[key] = (II, III, int(tot))
mine = {s: (II, III, tot) for s, II, III, tot in out}
print("rows in the text:", len(text), "; same set of splits as mine:", set(text) == set(mine))
diff = [(s, mine.get(s), text.get(s)) for s in sorted(set(text) | set(mine), reverse=True) if mine.get(s) != text.get(s)]
print("rows that differ from the text (split, mine, text):", diff)

# the second way: the LARGER of the two alternatives where the text says "the smaller of"
_, out2 = rows(NU_ODD, NUP, B, pick=max)
ch = [(s, II, III, tot) for (s, II, III, tot), (s1, II1, III1, tot1) in zip(out2, out) if tot != tot1]
print("with the LARGER alternative in the rule (a,b,c) one odd: rows that change:", len(ch))
print("   those above 900650:", [(s, tot) for s, II, III, tot in ch if tot > 900650])
print("   those above 947100:", [(s, tot) for s, II, III, tot in ch if tot > 947100])
print("   largest:", max(ch, key=lambda t: t[3]) if ch else None)


# which rows move when a quoted number changes
def moved(nu_odd=NU_ODD, nup=NUP, b=B):
    _, o = rows(nu_odd, nup, b)
    return [s for (s, II, III, tot), (s1, II1, III1, tot1) in zip(o, out) if tot != tot1]


for r in (18, 20, 21):
    b2 = dict(B)
    b2[r] += 2
    print("rows that use b(%d):" % r, moved(b=b2))
nup2 = dict(NUP)
nup2[20] += 2
print("rows that use nu'(20):", moved(nup=nup2))
nu2 = dict(NU_ODD)
nu2[21] += 2
print("rows that use nu(21):", moved(nu_odd=nu2))
for r in (19, 17):
    nu2 = dict(NU_ODD)
    nu2[r] += 2
    print("rows that use nu(%d):" % r, moved(nu_odd=nu2))
nup2 = dict(NUP)
nup2[18] += 2
print("rows that use nu'(18):", moved(nup=nup2))
print("largest index of nu, nu' ever asked: no entry 22 exists in the lists (a KeyError would have stopped the run)")


# thresholds
def tot_with(r, val, split):
    b2 = dict(B)
    b2[r] = val
    _, o = rows(NU_ODD, NUP, b2)
    return [t for t in o if t[0] == split][0][3]


def largest_with(r, val):
    b2 = dict(B)
    b2[r] = val
    _, o = rows(NU_ODD, NUP, b2)
    return max(o, key=lambda t: t[3])


for r, split in ((21, (21, 2)), (20, (20, 3)), (18, (18, 5)), (18, (18, 3, 2))):
    lo, hi = 0, 10 ** 7
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if tot_with(r, mid, split) <= 947100:
            lo = mid
        else:
            hi = mid - 1
    lo2 = lo - (lo % 2)
    print("row", split, ": at most 947100 for b(%d) up to" % r, lo, "(even:", lo2, ")")
    lo, hi = 0, 10 ** 7
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if tot_with(r, mid, split) <= 900650:
            lo = mid
        else:
            hi = mid - 1
    print("        at most 900650 (the number of case (A)) for b(%d) up to" % r, lo)
print("b(18) = 89204: row (18,5) =", tot_with(18, 89204, (18, 5)), "; row (18,3,2) =", tot_with(18, 89204, (18, 3, 2)))
print("b(18) = 57898: row (18,5) =", tot_with(18, 57898, (18, 5)), "; row (18,3,2) =", tot_with(18, 57898, (18, 3, 2)),
      "; largest row then:", largest_with(18, 57898))
print("b(20) = 345548: row (20,3) =", tot_with(20, 345548, (20, 3)), "; largest row then:", largest_with(20, 345548))
print("b(21) = 353410: row (21,2) =", tot_with(21, 353410, (21, 2)))

# item 6: the arithmetic
a = 145860 + 51032 + 3466 + 932 + 70 + 20 + 2
print("not heavy at 5: N <=", a, "; 705432 + that =", 705432 + a)
print("largest X with 906814 + X <= 947100:", 947100 - 906814, "; <= 947098:", 947098 - 906814)
b0 = 51032 + 3466 + 932 + 70 + 20 + 2
print("(B0): N <=", b0, "; N'(D) <=", 3 * 512 + 330 + 92 + 8 + 2, "; total", 705432 + b0 + 3 * 512 + 330 + 92 + 8 + 2)
c = 184756 + 39018 + 3466 + 932 + 70 + 20 + 2
print("(C): N <=", c, "; 705432 + that =", 705432 + c, "; + 5400 =", 705432 + c + 5400,
      "; X up to", 947100 - 705432 - c, "and", 947098 - 705432 - c)
print("4490 = 3466 + 932 + 70 + 20 + 2:", 3466 + 932 + 70 + 20 + 2)
print("Proposition 3: largest X with 906814 + X <= 942240:", 942240 - 906814, "; < 942240 (even):", 942238 - 906814,
      "; <= 939096:", 939096 - 906814)
print("947100/8388608 reduced:", __import__("fractions").Fraction(947100, 8388608))
print("7692 = 2*15*4^4 + 2*6:", 2 * 15 * 4 ** 4 + 2 * 6)
