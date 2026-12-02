# Check (f), second part: multisets of the other rows that the texts name with a count, cut from the final texts by program
# (the bracketed list nearest to the count, with its modulus Z_n), counted again by cnt22.py; and the structure of the
# three multisets with 836930 held against the necessary conditions of R18a's Remarks R22'' and R22'''.
import re, sys
import cnt22

EVEN = "/home/agent3/lean/lift-check/even/"


def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())


WANT = [("r1444", 835916, (14, 4, 4)), ("r1066", 834696, (10, 6, 6)), ("r1084", 832474, (10, 8, 4)), ("r1084", 832472, (10, 8, 4)),
        ("r1264", 834302, (12, 6, 4)), ("r886", 833956, (8, 8, 6)), ("t22", 833798, (16, 4, 2))]
done = 0
for role, cntv, split in WANT:
    t = flat("round22/%s/result.final.md" % role)
    cands = []
    for m in re.finditer(r"\[(\d+(?:, \d+){10,21})\]", t):
        L = [int(x) for x in m.group(1).split(",")]
        if len(L) not in (11, 22):
            continue
        ctx = t[max(0, m.start() - 500):m.end() + 500]
        if str(cntv) not in ctx:
            continue
        mods = [int(x) for x in re.findall(r"Z_(\d+)", ctx)]
        cands.append((L, mods, m.start()))
    hit = None
    tried = 0
    for L, mods, pos in cands:
        B = L + L if len(L) == 11 else L
        for n in dict.fromkeys(mods):
            if n % 2 == 0 or max(B) >= n or n > 2000000:
                continue
            tried += 1
            if tried > 12:
                break
            fs = cnt22.first_split(B, n)[0]
            if fs != split:
                continue
            r = cnt22.count(B, n)
            if r["bad"] == cntv:
                hit = (L, n, r)
                break
        if hit or tried > 12:
            break
    if hit:
        L, n, r = hit
        done += 1
        print("%-6s %s: the list %s%s on Z_%d, cut from the final text: first split %s, %d bad signings (the text's number), %d outside sum 0"
              % (role, split, L, " (each twice)" if len(L) == 11 else "", n, cnt22.first_split(L + L if len(L) == 11 else L, n)[0], r["bad"], r["outside"]))
    else:
        print("%-6s %s: no bracketed list of 11 or 22 integers within 500 characters of the number %d gave that count with the first split named"
              " (%d lists near the number, %d counts tried): NOT counted again" % (role, split, cntv, len(cands), tried))
    sys.stdout.flush()
print("multisets of other rows counted again with the texts' numbers: %d of %d searched" % (done, len(WANT)))

# ---------- the structure of the three multisets with 836930 (all on Z_93555, where 5, 7 and 11 divide n once)
def classes(B, q):
    c = {}
    for b in B:
        c.setdefault(b % q, []).append(b)
    return c


def describe(name, B, n):
    c3 = classes(B, 3)
    sizes3 = sorted((len(v) for v in c3.values()), reverse=True)
    small = [v for v in c3.values() if len(v) == 2]
    C = [v for v in c3.values() if len(v) == 18][0]
    PP = sorted(small[0] + small[1])
    c5 = classes(B, 5)
    sizes5 = sorted((len(v) for v in c5.values()), reverse=True)
    pp5 = any(sorted(v) == PP for v in c5.values())
    c7 = classes(B, 7)
    sizes7 = sorted((len(v) for v in c7.values()), reverse=True)
    pp7 = any(sorted(v) == PP for v in c7.values())
    c11 = sorted((len(v) for v in classes(B, 11).values()), reverse=True)
    # the class of eighteen: its 3-split and the split levels of its three classes
    fsC, jC = cnt22.first_split(C, n)
    cc = classes(C, 3 ** jC)
    lev = []
    for v in cc.values():
        fs, j = cnt22.first_split(v, n)
        lev.append((j, fs))
    lev.sort()
    jtop = lev[-1][0]
    congr = [len(set(x % 3 ** jtop for x in p)) == 1 for p in small]
    equal = [len(set(p)) == 1 for p in small]
    print("%s:" % name)
    print("   classes modulo 3: %s; modulo 5: %s, the two classes of two together are one class modulo 5: %s; modulo 7: %s, and one class modulo 7: %s; modulo 11: %s"
          % (sizes3, sizes5, pp5, sizes7, pp7, c11))
    print("   the class of eighteen: 3-split %s at level %s; its three classes: (split level, 3-split) = %s; the two elements of each class of two congruent modulo 3^%d: %s; equal: %s"
          % (fsC, jC, lev, jtop, congr, equal))
    assert sizes3 == [18, 2, 2] and sizes5 == [6, 4, 4, 4, 4] and pp5 and sizes7 == [4, 4, 4, 4, 2, 2, 2] and pp7
    assert fsC == (6, 6, 6) and len(set(j for j, _ in lev)) == 3 and all(fs == (2, 2, 2) for _, fs in lev[:2]) and jtop >= 5 and all(congr)


jb = flat("roundj/brief-j-COMMON.md")
k = jb.index("**Twenty-two elements (roles T22")
L1 = [int(x) for x in re.search(r"\[([0-9, ]+)\]", jb[k:]).group(1).split(",")]
ra = flat("round22/r18a/result.final.md")
k = ra.index("836930 is attained by a multiset that is not eleven pairs")
L3 = [int(x) for x in re.search(r"\[([0-9, ]+)\]", ra[k:]).group(1).split(",")]
k = ra.index("the multiset of (1) with P = {")
P = [int(x) for x in re.search(r"P = \{(\d+), (\d+)\} and P′ = \{(\d+), (\d+)\}", ra[k:k + 200]).groups()]
L4 = [x for x in L3 if x not in (31348, 18713)] + P
print()
print("the three multisets with 836930 on Z_93555 against the necessary conditions of R18a's Remark R22'' (one full group (6,4,4,4,4) at 5 with the")
print("two classes of two one of its classes of four; (4,4,4,4,2,2,2) at 7 with the same four elements one class; the class of eighteen (6,6,6) with three")
print("different split levels) and Remark R22''' (2) (i), (iii) (the two lower classes of six (2,2,2); each class of two congruent modulo 3^j, j >= 5 the highest level):")
describe("the box's eleven pairs", sorted(L1 + L1), 93555)
describe("R18a, Remark R22''' (1)", L3, 93555)
describe("R18a, Remark R22''' (2) (iii)", L4, 93555)
print("ASSERTED for the three: every condition named in the three lines above")
print("recount.py: done")
