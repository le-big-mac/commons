# Second look (referee ja): look-ups of quoted sentences at their sources, counts of phrases in the revised text,
# and the arithmetic of the revised statements in exact fractions.  Everything "assert" is asserted; the rest is printed and read.
from fractions import Fraction as F
from math import comb, isqrt
import re, difflib

E = '/home/agent3/lean/lift-check/even/'
TXT = E + 'below/j/result.as-at-second-look.md'
OLD = E + 'below/j/result.as-returned.md'
ACC = E + 'below/report-j-after-referees.md'

def norm(s):
    return ' '.join(s.replace('**', '').split())

def load(p):
    return open(p, encoding='utf-8').read()

def look(path, strings, label):
    src = norm(load(path))
    for s in strings:
        n = src.count(norm(s))
        print("  [%s] %d x  %s" % (label, n, s[:110]))
    return src

print("== A. look-ups at the sources (line breaks and bold marks taken out; the count of places)")
t24 = look(E + 'round24e/t24/result.final.md', [
    "t_X = NP(x+y)·NP(x+z)/2",
    "2·(NU(a+1)/2)·(NU(c+1)/2)",
    "M(z) + NP(y+z)/2",
    "NU(x+z)/2",
    "for even r: NU(r) = Z(r) + NP(r) with |N′| ≤ NP(r)",
    "sets of bad signings, and N(A), are closed under negating all signs",
    "(8.2): a bad signing of two elements has opposite signs",
    "(8.4): a bad signing of four elements has sum 0",
    "Words as T22 uses them (its part 1, \"Setting and words\")",
    "N(A) = the signings of A bad at some e prime to 3 (e = 1 included), N′(A) = N(A) \\ F_0(A)",
], 'T24')
m = re.search(r"NP\(r\)\s*=\s*([0-9, ]+) for r = 2, 4, …, 24", t24)
NP = [int(x) for x in m.group(1).replace(' ', '').split(',')]
print("  T24's NP(2..24) read from its Given:", NP)
assert len(NP) == 12
m = re.search(r"NU\(r\)\s*=\s*([0-9, ]+) for r = 1, 3, …, 23", t24)
NUodd = [int(x) for x in m.group(1).replace(' ', '').split(',')]
print("  T24's NU(1..23), odd sizes:", NUodd, "all even:", all(x % 2 == 0 for x in NUodd))
q3 = look(E + 'quarter/three/result.md', [
    "A bad signing of four elements on an odd modulus has signs adding up to 0",
    "Four elements.",
    "at most three", "at most 3", "three other", "three elements",
], 'quarter/three')
i = q3.find("A bad signing of four elements on an odd modulus")
print("  context:", q3[max(0, i - 120): i + 420])
look(E + 'below/plan/plan-below.md', [
    "311084",
    "for every multiset B of an even number m of elements",
    "The descent stays inside the divisors of e: `quarter/two`'s Lemma 2 (lines 99 to 107, read by me after the runs) shows \"bad at d and no cell of d is p-full ⟹ bad at d/p\", so the least divisor of e at which a signing is bad is 1 or fully live",
    "my remark, not checked by anyone",
], 'plan')
pl = norm(load(E + 'below/plan/plan-below.md'))
i = pl.find("311084")
print("  plan context of 311084:", pl[max(0, i - 200): i + 120])
look(E + 'kpairs/combination-pairs.final.md', [
    "Of role P1, Theorem V needs Lemma X and Theorem 1 only",
    "P2's Theorem 2 under these four hypotheses (the last line of its statement, which has no relation sign; by its referee's second look it \"means K′ < 1.009271 under H(5, 1/120), H(7, 1/2016), H(11, κ_11) and H(13, κ_13) together\"): the sum is 0.009270180645… (P2's `sums_joint2.out` prints 0.009270181; its referee's copy recomputed 0.009270180645), so K_same < 1.009271 for every decoration on every modulus prime to 3",
    "P3's Theorem 6 is stated for every s with K′ ≤ 1 + s. Take s = 0.009271, by (a). Its conditions (C1) to (C3) hold for the pair κ = 0.182174603146, κ_3 = 0.176773:",
    "by P3's program, run by me at this s",
    "by the program of P3's referee",
    "the four values that P3's text does not have",
    "Numbers that differ: none.",
    "The program, the five lines and the comparison are its copy's and are carried on that copy's report",
    "Each of the three was written in the night of 29 November by a fresh instance and refereed by a fresh instance of its own in two looks; the replacements asked at the second looks are made and, by the three texts' own words, not read again by their referees.",
    "Refereed on 29 November by a fresh instance of its own, briefed to assume that the text is wrong",
    "its ten replacements, four of which correct words that it had itself suggested, are made, and it has not read them as made. Not in Lean; read by no person.",
    "The three texts' proofs were not refereed again.",
    "the quantity is the same in the three roles, with v_1 counted",
    "This text's referee has not seen them",
    "Taken, not rewritten",
    "the referee itself worked out the rows (2, 2), (6, 10), (6, 6) and (2, 10) by hand at s = 0.009271",
    "(a) K′ < 1.009271, that is, K_same(E) < 1.009271 for every decoration E on every modulus prime to 3",
    "(b) K_same(D) − 1 ≤ 0.182174603146 for every decoration D on every odd modulus, so K_even < 1.182175",
], 'combination')
p3 = look(E + 'kpairs/p3/result.final.md', [
    "K′ is ANY number with K_same(E) ≤ K′ for every decoration E on every modulus prime to 3; s := K′ − 1",
    "0.182174603146", "0.1821746", "0.009271", "9271",
], 'P3')
look(E + 'kpairs/p2/result.final.md', [
    "For every decoration D on a modulus prime to 3",
    "N_d := { v_d is new at d and v_d ≡ r (mod 2) }",
    "#{v ∈ V_ε, v ≡ r} ≤ 1 + Σ_d [M_d]",
], 'P2')
look(E + 'kpairs/p2/sums_joint2.out', ["hypothesis c_q = kappa_q for q = 5, 7, 11, 13: sum = 0.009270181, K' < 1.009271"], 'sums_joint2.out')
look(E + 'kpairs/brief-kpairs-COMMON.md', [
    "s := K′ − 1 as a parameter",
    "K_same(D) := E #{ v ∈ V_ε(D) : v ≡ r (mod 2) }",
], 'kpairs brief')
look(E + 'kconst/one/result.md', ["K_same(D) = 1 + Σ_(d > 1) P(v_d exists, v_d ≡ r, v_d met at no smaller divisor)"], 'kconst/one')
look(E + 'quarter/two/result.md', ["A bad signing is bad at 1 or at some fully live d > 1"], 'quarter/two')
p1 = load(E + 'kpairs/p1/result.final.md').split('\n')
print("  [P1] the proof of Theorem 1 is on lines:", [k + 1 for k, l in enumerate(p1) if l.startswith('**Theorem 1.**')])
for k, l in enumerate(p1):
    if 72 <= k + 1 <= 97 and ('k even' in l or 'k odd' in l or 'k is even' in l or 'k is odd' in l):
        j = min([x for x in (l.find('k even'), l.find('k odd'), l.find('k is even'), l.find('k is odd')) if x >= 0])
        print("  [P1] line %d: ...%s..." % (k + 1, l[max(0, j - 60): j + 160]))
n24 = norm(load(E + 'round-n24/n24/result.final.md'))
for s in ["on Z_385, one full group (6,6,4,4,4) at 5, (4,4,4,4,4,2,2) at 7, (4,2^10) at 11",
          "single elements, not pairs, except the brief's two multisets", "E385-0",
          "at most 30928 signings that do not have sum 0 and are bad at some divisor prime to 3"]:
    print("  [N24] %d x  %s" % (n24.count(s), s))
for mm in list(re.finditer("E385-0", n24))[:4]:
    print("  N24 context:", n24[max(0, mm.start() - 150): mm.start() + 330])

print("== B. the revised text: counts of phrases (line breaks taken out)")
txt_raw = load(TXT)
txt = norm(txt_raw)
for s in ["read by nobody but its referee and me", "read by nobody but their referee and me", "from 5 other", "5 other elements",
          "4 or 5 other", "second footing", "first footing", "I do not use", "has not seen", "copies of itself", "NP(m) =",
          "has only the signings of sum 0", "at r ≤ 24", "smaller numbers", "wrong by ten per cent", "too small by ten per cent",
          "0.889700152", "0.889700151945", "311083", "311082", "Nothing else", "the proof of Remark R", "detail that was wrong",
          "five per cent", "5.2 per cent", "at large h only", "Three of the additions", "NU", "Z(r)", "(R4)", "one clause corrected",
          "one clause completed", "their classes modulo 5", "proved)", "which occurs", "This is Remark J6 (a) in numbers"]:
    print("  %d x  %s" % (txt.count(s), s))
lines = txt_raw.split('\n')
for s in ["from 5 other", "second footing", "I do not use", "at r ≤ 24", "smaller numbers", "Three of the additions", "five per cent", "NP(m) ="]:
    print("  lines with '%s':" % s, [k + 1 for k, l in enumerate(lines) if s in l])
# the statements as the author's account gives them against the frozen text
acc = load(ACC).split('\n')
st = [l for l in acc if l.startswith(('**Lemma J1', '**Theorem J', '- (i)', '- (ii)', '- (iii)', '- (iv)', '- **(J2)', '- **(J3)', '- **(J4)',
                                       '**Corollary J5', '**Remark J6', '- (a)', '- (b)', '- (c)', '**Remark J7', '**Remark R'))]
miss = [l[:70] for l in st if norm(l) not in txt]
print("  statement lines of the author's account: %d, of them not found word for word in the frozen text: %d %s" % (len(st), len(miss), miss))
# which lines of the returned text are unchanged / changed
old = load(OLD).split('\n')
sm = difflib.SequenceMatcher(None, old, lines, autojunk=False)
same = sum(b.size for b in sm.get_matching_blocks())
print("  lines: returned %d, revised %d, identical lines %d" % (len(old), len(lines), same))
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        print("   %s returned %d-%d -> revised %d-%d : %s" % (tag, i1 + 1, i2, j1 + 1, j2, (lines[j1][:60] if j1 < len(lines) and j2 > j1 else '')))

print("== C. arithmetic")
def c(h):
    return F(comb(h, h // 2), 2 ** h)
def dec(x, places):
    n = x.numerator * 10 ** places // x.denominator
    s = str(n).rjust(places + 1, '0')
    return s[:-places] + '.' + s[-places:]
def rnd(x, places):
    return dec(F(round(x * 10 ** places), 10 ** places), places)
K = F(46355, 10 ** 7)
fl = {}; ev = {}
for m in range(2, 40, 2):
    x = K * 2 ** m
    fl[m] = x.numerator // x.denominator
    y = K * 2 ** (m - 1)
    ev[m] = 2 * (y.numerator // y.denominator)
    assert ev[m] % 2 == 0 and ev[m] <= fl[m] and fl[m] - ev[m] in (0, 1)
    assert ev[m] == fl[m] - (fl[m] % 2)
print("  floors 26..38:", [fl[m] for m in range(26, 40, 2)])
print("  even   26..38:", [ev[m] for m in range(26, 40, 2)])
assert [fl[m] for m in range(26, 40, 2)] == [311083, 1244332, 4977330, 19909320, 79637283, 318549134, 1274196537]
assert [ev[m] for m in range(26, 40, 2)] == [311082, 1244332, 4977330, 19909320, 79637282, 318549134, 1274196536]
sh = ["0.02991", "0.03102", "0.03209", "0.03312", "0.03413", "0.03510", "0.03605"]
for k, m in enumerate(range(26, 40, 2)):
    assert rnd(F(fl[m], comb(m, m // 2)), 5) == sh[k] == rnd(F(ev[m], comb(m, m // 2)), 5)
print("  asserted: both rows; the shares of either row to five places")
print("  r, T24's NP(r), floor, even number, even/NP, 0.0046355*2^r/NP:")
for k, r in enumerate(range(2, 26, 2)):
    q1 = rnd(F(ev[r], NP[k]), 4) if NP[k] else '-'
    q2 = rnd(K * 2 ** r / NP[k], 4) if NP[k] else '-'
    rel = '<' if NP[k] < ev[r] else ('=' if NP[k] == ev[r] else '>')
    print("   r=%d NP=%d floor=%d even=%d  NP %s even  %s  %s" % (r, NP[k], fl[r], ev[r], rel, q1, q2))
    assert NP[k] <= ev[r] and NP[k] % 2 == 0
print("  30928/(0.0046355*2^24) =", rnd(F(30928) / (K * 2 ** 24), 4))
n5 = 2 * (comb(6, 4) ** 2 * comb(4, 3) ** 3 + comb(6, 5) ** 2 * comb(4, 4) ** 3)
print("  five equal class sums other than 0, list (6,6,4,4,4):", n5)
assert n5 == 28872
s = F(9271, 10 ** 6)
hs = [h for h in range(1, 25) if 28872 < s * c(h) * 2 ** 24]
print("  largest h with 28872 < 0.009271*c_h*2^24:", max(hs), "; upper end is an interval:", hs == list(range(1, max(hs) + 1)))
assert max(hs) == 16
A = F(1182175, 10 ** 6)
v = A * A * c(27) ** 2 * 32
print("  1.182175^2*c_27^2*32 =", dec(v, 9), "-> rounded", rnd(v, 6))
# largest constant: A_max^2 = 1/(c_27^2*32)
t = 1 / (c(27) ** 2 * 32)
lo = F(isqrt(t.numerator * 10 ** 16 // t.denominator), 10 ** 8)
print("  the threshold h0(32) = 27 holds for constants below", dec(lo, 8), "(square root of 1/(c_27^2*32), cut)")
print("  0.0034766*8/3 =", dec(F(34766, 10 ** 7) * 8 / 3, 12))
print("  0.9*0.009271 =", dec(F(9, 10) * s, 8), "; 17/2048 =", dec(F(17, 2048), 8))
d175 = F(36881, 4194304)
assert d175 == F(2065, 2048) * F(2049, 2048) - 1
print("  36881/4194304 =", dec(d175, 10), "; /0.009271 =", dec(d175 / s, 6), "; 1 - that =", dec(1 - d175 / s, 6))
print("  0.0088354247/0.009271 =", dec(F(88354247, 10 ** 10) / s, 6), "; 1 - that =", dec(1 - F(88354247, 10 ** 10) / s, 6))
print("  0.0046355*2^11 =", dec(K * 2 ** 11, 4))
rule = F(8897002, 10 ** 7)
print("  the rule h >= 0.8897002*m - 1/2 gives m - h =", [m - (-((-(rule * m - F(1, 2)).numerator) // (rule * m - F(1, 2)).denominator)) for m in range(26, 40, 2)])
print("  Z(r) = 2*C(r-1, r/2-1) for even r <= 60:", all(comb(r, r // 2) == 2 * comb(r - 1, r // 2 - 1) for r in range(2, 62, 2)))
print("DONE")
