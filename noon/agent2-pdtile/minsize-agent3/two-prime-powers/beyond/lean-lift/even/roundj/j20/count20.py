# Role J20, check (f).  The box's multiset and the multisets that the texts name for the rows, each cut from its file
# by program and counted over all 2^20 signings and every divisor of its modulus with cnt20.py (from the definition).
import re, json, sys, math
import cnt20

EV = "/home/agent3/lean/lift-check/even/"
SRC = {
    "box": EV + "roundj/brief-j-COMMON.md",
    "brief-twenty": EV + "round20/brief-twenty-COMMON.md",
    "brief-rows20": EV + "round20/brief-rows20-COMMON.md",
    "T20": EV + "round20/t20/result.final.md",
    "R16a": EV + "round20/r16a/result.final.md",
    "R866": EV + "round20/r866/result.final.md",
    "R884": EV + "round20/r884/result.final.md",
    "R1244": EV + "round20/r1244/result.final.md",
    "R1064": EV + "round20/r1064/result.final.md",
}
# (label, source, first three elements that select the list, a word that must stand near it)
WANT = [
    ("the box's multiset (my brief, role J20)", "box", (7, 7, 697), "219190"),
    ("the brief's multiset of round20 (the one the texts call 'the brief's multiset')", "brief-twenty", (36, 36, 59), "219190"),
    ("T20, Remark III: the column 9392 attained", "T20", (1647, 1647, 1656), "33776"),
    ("R866: the multiset with 218824, first split (8,6,6)", "R866", (1435, 1435, 1940), "218824"),
    ("R884, Remark O2 (1): 218728, first split (10,6,4)", "R884", (656, 656, 777), "218728"),
    ("R1064, Remark L: its own multiset for (10,6,4)", "R1064", (891, 891, 1299), "218728"),
    ("R884, Remark X: the built multiset with 33456 outside sum 0 (218212 in all), first split (8,8,4)", "R884", (135, 135, 650), "33456"),
    ("rows brief: the best known (12,4,4), 218722", "brief-rows20", (591, 591, 643), "218722"),
    ("rows brief: the best known (8,6,6) among pairs on Z_2835, 218776", "brief-rows20", (779, 779, 780), "218776"),
    ("rows brief: the best known (10,6,4) among pairs on Z_2835, 218632", "brief-rows20", (571, 571, 656), "218632"),
    ("rows brief: the best known (8,8,4) among pairs on Z_2835, 218174", "brief-rows20", (82, 82, 219), "218174"),
]
pat = re.compile(r"\[(\d+(?:,\s*\d+){19})\]")


def cut(src, head, word):
    txt = open(SRC[src], encoding="utf-8").read()
    if src == "box":
        txt = txt[txt.index("**Role J20"):txt.index("**Role J22")]
    flat = " ".join(txt.split())
    best = None
    for mt in pat.finditer(flat):
        L = [int(x) for x in re.split(r",\s*", mt.group(1))]
        if tuple(L[:3]) != head:
            continue
        after = flat[mt.end():mt.end() + 260]
        before = flat[max(0, mt.start() - 420):mt.start()]
        ctx = before + " [..the list..] " + after
        if word not in ctx:
            continue
        ma = re.match(r"\s*on Z_(\d+)", after)
        if ma:
            n = int(ma.group(1))
        else:
            mb = re.findall(r"Z_(\d+)", before)
            n = int(mb[-1]) if mb else None
        if src == "brief-rows20":   # the table's lists: the modulus stands in the head of their column
            n = int(re.search(r"on Z_(\d+) with the split kept", flat).group(1))
        cand = (L, n, before[-150:] + " [..the list..] " + after[:150])
        if ma:                      # a list with "on Z_n" right after it is taken first
            return cand
        if best is None and n is not None:
            best = cand
    return best


out = []
for label, src, head, word in WANT:
    got = cut(src, head, word)
    assert got is not None, label
    L, n, ctx = got
    assert n is not None and n % 2 == 1 and len(L) == 20
    r = cnt20.count(L, n)
    r["label"], r["src"], r["list"], r["word"], r["ctx"] = label, src, L, word, ctx
    out.append(r)
    print("==", label)
    print("   cut from:", SRC[src].replace(EV, ""))
    print("   context: ...%s..." % ctx)
    print("   list:", L, "on Z_%d (%d divisors)" % (n, len(cnt20.divisors(n))))
    print("   bad signings: %d of %d;  of sum 0: %d;  outside sum 0: %d" % (r["bad"], 1 << 20, r["sum0"], r["outside"]))
    print("   the number named beside it in the text (%s) is the count: %s" %
          (word, "yes" if int(word) in (r["bad"], r["outside"]) else "NO"))
    print("   first split (from the definition): %s at level j_0 = %s of 3" % (r["split"], r["j0"]))
    print("   levels of 5 at which all twenty lie in one class of the level below, with the class sizes:", r["mod5"])
    print("   the same for 7:", r["mod7"])
    print("   outside sum 0 by the least divisor:", r["least"])
    if "E" in r:
        print("   pieces (the texts' sets): E = %d (all in II: %s); S' = %d (outside N': %d); III outside F_0 = %d "
              "(outside N' too: %d); N' = %d; union of the four = %d; bad outside F_0 and outside N', II, III: %d"
              % (r["E"], r["E_in_II"] == r["E"], r["Sprime"], r["Sprime_notN"], r["III_out"], r["III_out_notN"],
                 r["Nprime"], r["union_check"], r["uncovered"]))
    assert int(word) in (r["bad"], r["outside"]), (label, word, r["bad"], r["outside"])
    assert r["sum0"] == math.comb(20, 10)
    sys.stdout.flush()

# the box's number and value
box = open(SRC["box"], encoding="utf-8").read()
box = " ".join(box[box.index("**Role J20"):box.index("**Role J22")].split())
m = re.search(r"at most (\d+) bad signings of (\d+)", box)
top, allsign = int(m.group(1)), int(m.group(2))
assert allsign == 1 << 20
assert out[0]["bad"] == top and out[1]["bad"] == top
g = math.gcd(top, allsign)
print()
print("the box: at most %d of %d; %d/%d = %d/%d; C(20,10) = %d; %d - %d = %d" %
      (top, allsign, top, allsign, top // g, allsign // g, math.comb(20, 10), top, math.comb(20, 10), top - math.comb(20, 10)))
print("ASSERTED: the box's multiset and the brief's multiset of round20 each have exactly %d bad signings" % top)

# are the box's multiset and the brief's multiset one multiset up to x -> a*x + c on Z_2835 ?
A, Bm = sorted(out[0]["list"]), sorted(out[1]["list"])
n = out[0]["n"]
assert n == out[1]["n"]
target = tuple(Bm)
hits = []
for a in range(1, n):
    if math.gcd(a, n) != 1:
        continue
    scaled = [(a * x) % n for x in A]
    for c in {(Bm[0] - s) % n for s in scaled}:
        if tuple(sorted((s + c) % n for s in scaled)) == target:
            hits.append((a, c))
print("maps x -> a*x + c of Z_%d (a a unit; all %d units, every translation that can fit) that carry the box's "
      "multiset to the brief's multiset of round20: %d %s" % (n, sum(1 for a in range(1, n) if math.gcd(a, n) == 1),
                                                                 len(hits), hits[:4]))
json.dump([{k: (v if not isinstance(v, tuple) else list(v)) for k, v in r.items() if k not in ("at",)} for r in out],
          open("count20.json", "w"), default=str)
