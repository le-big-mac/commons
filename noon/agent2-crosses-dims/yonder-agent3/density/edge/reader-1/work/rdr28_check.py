# Reader, twenty-eighth look: (1) the two drafts against the forms of my twenty-seventh look with the author's 4 changes, and
# those forms against the drafts of that look with my 5 pairs; (2) the floors reckoned from the solver's logs; (3) the note's
# figures from the print-outs; (4) the trial of the form by rounds; (5) the whole numbers between 25/7 and 26/7; (6) the score.
import os, re, collections, difflib, hashlib
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentyeighth/"
rd = lambda p: open(p, encoding="utf-8", errors="replace").read(); rb = lambda p: open(p, "rb").read()
def pairs_of(text):
    trip = []; cur = None; old = None
    for l in text.split("\n"):
        m = re.match(r"^In ([A-Za-z0-9.-]+):$", l)
        if m: cur = m.group(1); continue
        m = re.match(r"^- \*\*Old:\*\* `(.*)`$", l)
        if m: old = m.group(1); continue
        m = re.match(r"^- \*\*New:\*\* `(.*)`$", l)
        if m: trip.append((cur, old, m.group(1))); old = None
    return trip
mine = pairs_of(rd(N + "floor3-mine.txt"))
for std, drf in (("page-sentences-fourteenth-c.txt", "page-sentences-fourteenth-d-draft.txt"), ("about-this-copy-q.md", "about-this-copy-r-draft.md")):
    t = rd(N + "as-they-stood/" + std); n = 0
    for f, o, nw in mine:
        if f == drf: assert t.count(o) == 1, o[:40]; t = t.replace(o, nw); n += 1
    print("(1) %s is %s with the author's %d changes, character for character: %s" % (drf, std, n, t == rd(N + drf)))
src = rd(os.path.join(HERE, "rdr27_old_strings.py")); ns = {}; exec(src[src.index("O2 = "):src.index("bad = 0")], ns)
for std, d27, key in (("page-sentences-fourteenth-c.txt", "page-sentences-fourteenth-c-draft.txt", "page"), ("about-this-copy-q.md", "about-this-copy-q-draft.md", "about")):
    t = rd(R + "twentyseventh/" + d27); n = 0
    for f, o, nw in ns["PAIRS"]:
        if f == key: assert t.count(o) == 1; t = t.replace(o, nw); n += 1
    print("    %s is the draft of my twenty-seventh look with my %d pairs of that look in: %s" % (std, n, t == rd(N + "as-they-stood/" + std)))
t = rd(R + "twentyseventh/note-fourteenth-5-draft.md"); n = 0
for f, o, nw in ns["PAIRS"]:
    if f == "fourteenth": assert t.count(o) == 1; t = t.replace(o, nw); n += 1
print("    note-fourteenth-5.md is the draft of my twenty-seventh look with my %d pairs in: %s; note-depth4-look-3.md is its draft, byte for byte: %s" % (n, t == rd(N + "note-fourteenth-5.md"), rb(N + "note-depth4-look-3.md") == rb(R + "twentyseventh/note-depth4-look-3-draft.md")))
# (2) the floors from the logs
tgt = F(474552, 7); note = rd(N + "note-floor3.md")
for r in ("floor3-a", "floor3-b"):
    lg = rd(N + "long/" + r + ".highs.log"); out = rd(N + "long/" + r + ".out")
    obj = F(re.search(r"^Objective value +: +(-?[0-9.e+]+)$", lg, re.M).group(1)); its = re.findall(r"^ +(\d+)\*? +(-?[0-9.e+]+) +(-?[0-9.e+]+) +\S+ +\S+ +(\S+) +(\d+)s$", lg, re.M); last = its[-1]
    gap = re.search(r"interior solution objective gap \(abs/rel\): +(\S+) / (\S+)", lg).groups(); pres = re.search(r"interior solution primal residual \(abs/rel\): +(\S+) / (\S+)", lg).groups(); dres = re.search(r"interior solution dual residual \(abs/rel\): +(\S+) / (\S+)", lg).groups()
    fl = (-obj - tgt) / 216; pr = re.search(r"less a seventh of the cells: (-?[0-9.]+) centres", out).group(1)
    print("(2) %s: the solver's last objective %s; less 474552/7, over 216: %.7f; the floor printed %s: the same to six places: %s; last iteration %s: the two objectives %s and %s, apart by %s (%s relatively), that is %.7f centres; primal residual %s, dual residual %s; status: %s; crossover: %s; warnings in the log: %d" % (r, float(obj), float(fl), pr, ("%.6f" % float(fl)) == pr, last[0], last[1], last[2], gap[0], gap[1], float(gap[0]) / 216, pres[0], dres[0], re.search(r"^Model status +: (\w+)", lg, re.M).group(1), re.search(r"Status crossover: +(.*)$", lg, re.M).group(1), lg.count("WARNING")))
    for w in re.findall(r"^num/max .*$|^ +\d+ / \S+ +P-D objective error.*$", lg, re.M): print("       " + w[:130])
    g = lambda p: re.search(p, out, re.M).groups()
    print("    %s.out: %s" % (r, g(r"(\d+) columns, (\d+) rows, (\d+) entries; the sum") + g(r"ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) .*rho = ([0-9.]+) centres") + g(r"^the box: rho = ([0-9.]+) centres") + g(r"largest inside the box: (\d+) of (\d+)") + g(r"status (\w+) after (\d+) s \((\d+) iterations\)") + g(r"row error ([0-9.e+-]+), the most negative share (\S+), the bounded column ([0-9.]+)") + g(r"^exit (\d+) at (\S+)")))
j = rd(N + "long/d3-jmom-58.out"); print("    the road's last step: %s; columns in play there: %s; its box %s" % (re.search(r"(\d+) columns, (\d+) rows, (\d+) entries; the sum", j).groups(), re.search(r"largest inside the box: (\d+) of", j).group(1), re.search(r"^the box: rho = ([0-9.]+)", j, re.M).group(1)))
fa, fb, w0 = F("3.409005"), F("3.632329"), F("3.694649")
print("(3) B less A %.6f; worth less A %.6f; worth less B %.6f; B less 25/7 %.6f; A less 25/7 %.6f; 3.6947 - 3.6323 = %.4f; columns B over A %.3f; 0.0012 * 0.85^2 = %.6f; floor B cut at four places: %s; depth 2: 5.918675 - 5.876146 = %.6f" % (float(fb - fa), float(w0 - fa), float(w0 - fb), float(fb - F(25, 7)), float(fa - F(25, 7)), 3.6947 - 3.6323, 919585 / 470807, 0.0012 * 0.85 ** 2, str(float(fb))[:6], 5.918675 - 5.876146))
print("    the fingerprint of the sheet: %s; in the note: %s; in the seal's file: %s" % (hashlib.sha256(rb(N + "floor3/expectations-floor3.md")).hexdigest()[:16], "b02b445b5f300189adb7127ff2af3f94d1c02e13a04a1b409f3cef435da4f49e" in note, rd(N + "floor3/seal-floor3.sha256").split()[0][:16]))
# (4) the form by rounds
s = rd(N + "long/floor-sift-d1-test.out"); fl = re.findall(r"^round (\d+): A FLOOR \(floating point\): ([0-9.]+) centres", s, re.M); wo = [float(x) for x in re.findall(r"^round \d+: the round's duals with ALL columns: .*: worth ([0-9.]+) ", s, re.M)]
print("(4) the form by rounds at depth 1: rounds %d; their floors: %s; worths of the rounds' duals with all columns: %d, from %.1f to %.1f; the start's worth: %s" % (len(fl), dict(collections.Counter(f for _, f in fl)), len(wo), min(wo), max(wo), re.search(r"\(the programme's value ([0-9.]+)\)", s).group(1)))
# (5) whole numbers
fl_ = lambda q: q.numerator // q.denominator
for nm, c in (("25/7", F(25, 7)), ("the floor 3.632329", fb), ("Theorem 16's constant", F(374890839103, 101468602368)), ("just below 26/7", F(26, 7) - F(1, 10 ** 9)), ("just below 25/7", F(25, 7) - F(1, 10 ** 9)), ("run A's floor", fa)):
    print("(5) a constant %s: above the seventh rounded up, r = 0..6: %s" % (nm, [fl_(F(r, 7) + c) - (1 if r else 0) for r in range(7)]))
# (6) the score
odds = {1: .8, 2: .5, 3: .2, 4: .9, 5: .6, 6: .6, 7: .65, 8: .35, 9: .6}; MARK = 3.571429; a, b = float(fa), float(fb)
held = {1: True, 2: a >= MARK, 3: a >= 3.65, 4: a < 3.670689, 5: 99.9069 < 100, 6: True, 7: b >= MARK, 8: b >= 3.65, 9: b - a >= 0.01}
print("(6) held: %s: %d of 9; Brier %.4f" % ([k for k in held if held[k]], sum(held.values()), sum((odds[k] - (1.0 if held[k] else 0.0)) ** 2 for k in odds) / 9))
