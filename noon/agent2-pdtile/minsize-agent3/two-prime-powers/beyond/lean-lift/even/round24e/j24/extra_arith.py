# extra_arith.py -- the sums asked for after the two referees' reports, each formed by this program from
# numbers parsed out of the final texts (nothing typed but the patterns), with what each is held against.
import contextlib
import importlib.util
import io
import re
from math import comb

EVEN = "/home/agent3/lean/lift-check/even/"


def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())


def load(name):
    spec = importlib.util.spec_from_file_location(name + "_mod", name + ".py")
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


S = load("splits61")          # the Rules, the numbers of T24's "Given", the parsed table
TARGET = S.TARGET
C2412 = comb(24, 12)
t24 = flat("round24e/t24/result.final.md")
closed = [s for s in S.order if S.rows[s][6].startswith("closed")]
lemma_closed = [s for s in closed if len(S.nums(S.rows[s][4])) == 2]


def row_by_rules(s):
    E, II, III = S.rules(s)
    return E + II + III + S.NP[24]


base = {s: row_by_rules(s) for s in S.order}
print("(1) which rows take b(18), b(20), b(22) (each raised by 1 alone; a row is listed if its number by the Rules moves):")
for r in (18, 20, 22):
    old = S.b[r]
    S.b[r] = old + 1
    moved = [s for s in S.order if row_by_rules(s) != base[s]]
    S.b[r] = old
    cl = [s for s in moved if s in closed and s not in lemma_closed]
    lm = [s for s in moved if s in lemma_closed]
    op = [s for s in moved if s not in closed]
    print(f"    b({r}) = {old}: closed rows by the Rules: {cl}; closed rows whose table number is a lemma's (the Rules' number moves, the lemma's is not formed here): {lm}; open rows: {op}")
# how far b(18) may rise before (18,4,2) opens
old = S.b[18]
k = old
while True:
    S.b[18] = k + 1
    if row_by_rules((18, 4, 2)) > TARGET:
        break
    k += 1
S.b[18] = old
print(f"    (18,4,2) is at most {TARGET} by the Rules while b(18) <= {k}; b(18) is {old}; the row is {base[(18, 4, 2)]}")
# the single texts' own numbers, as T24's Remark B names them
m = re.search(r"with T18.s own (\d+) for O\(18\) the rows \(18,6\) and \(18,3,3\) read (\d+) and (\d+) and stay closed, and \(18,4,2\) reads (\d+) by Lemma R1842, open", t24)
o18, r186, r1833, r1842 = map(int, m.groups())
m = re.search(r"with T20.s Corollary B20 \((\d+) for O\(20\)\) the row \(20,4\) reads (\d+), with T22.s Corollary B22 \((\d+) for b\(22\)\) the row \(22,2\) reads (\d+), both closed", t24)
o20, r204, b22, r222 = map(int, m.groups())
S.b[18] = S.Z(18) + o18
got = [row_by_rules(s) for s in ((18, 6), (18, 3, 3), (18, 4, 2))]
S.b[18] = old
old20, old22 = S.b[20], S.b[22]
S.b[20] = S.Z(20) + o20
got.append(row_by_rules((20, 4)))
S.b[20] = old20
S.b[22] = b22
got.append(row_by_rules((22, 2)))
S.b[22] = old22
said = [r186, r1833, r1842, r204, r222]
print(f"    with the single texts' own numbers (T18's O(18) = {o18}, T20's O(20) = {o20}, T22's b(22) = {b22}), by my program for the Rules: "
      f"(18,6) {got[0]}, (18,3,3) {got[1]}, (18,4,2) {got[2]}, (20,4) {got[3]}, (22,2) {got[4]}; T24's Remark B has {said}: {'equal' if got == said else 'DIFFERS'}; "
      f"at most {TARGET}: {[g <= TARGET for g in got]}")
# the second form of (18,4,2)
m = re.search(r"\*\*\|III\(B\) . \(F_0 ∪ N′\(B\)\)\| ≤ 12·\|Z\(X\)\| ≤ 12·(\d+) = (\d+)\*\*, and B has at most (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*(\d+)\*\*", t24)
z18, iii, e, s, iii2, npr, r2 = map(int, m.groups())
m2 = re.search(r"without them 12·(\d+) = (\d+) and the row (\d+), still closed with (\d+) to spare", t24)
z18b, iiib, r3, room3 = map(int, m2.groups())
ok = 12 * z18 == iii == iii2 and e + s + iii + npr == r2 and 12 * z18b == iiib and e + s + iiib + npr == r3 and TARGET - r3 == room3
print(f"(2) the second form of (18,4,2), T24's Remark R1842' (iii): 12*{z18} = {12 * z18}; {e} + {s} + {iii} + {npr} = {e + s + iii + npr} (the text: {r2}); "
      f"without the two referees' remarks 12*{z18b} = {12 * z18b}; {e} + {s} + {iiib} + {npr} = {e + s + iiib + npr} (the text: {r3}, {room3} to spare): {'equal' if ok else 'DIFFERS'}")
closed_final = {s: S.nums(S.rows[s][4])[-1] for s in closed}
second = sorted(((v, s) for s, v in closed_final.items() if s != (18, 4, 2)), reverse=True)[0]
print(f"    the largest closed row other than (18,4,2): {second[1]} with {second[0]}")
# the table of the twelve numbers
number = {}
for ln in open("table_e.md", encoding="utf-8"):
    mm = re.match(r"\| \((\d+), (\d+), (\d+)\) \| [^|]* \| (\d+) \|", ln)
    if mm:
        number[tuple(int(mm.group(i)) for i in (1, 2, 3))] = int(mm.group(4))
others_open = max(v for s, v in number.items() if s != (20, 2, 2))
for label, v1842 in (("with W18's Theorem 8", r2), ("without that theorem's two referees' remarks", r3)):
    mx = max(max(v for s, v in closed_final.items() if s != (18, 4, 2)), v1842, others_open)
    print(f"(3) referee j24a's sum: (18,4,2) by Remark R1842' (iii) {label} ({v1842}): every row but (20,2,2) has at most "
          f"max({second[0]}, {v1842}, {others_open}) = {mx} outside sum 0, in all {mx + C2412}")

# ---------- the main row ----------
r20h = flat("round24d/r20h/result.final.md")
r20a = flat("round24d/r20a/result.final.md")
n24 = flat("round-n24/n24/result.final.md")
m = re.search(r"the sums are (\d+) \+ 4·(\d+) and (\d+) \+ 4·(\d+), both exactly 501954", r20h)
a8, z2, a10, z3 = map(int, m.groups())
assert a8 + 4 * z2 == TARGET and a10 + 4 * z3 == TARGET
m = re.search(r"Here \|Z\(C\)\| ≤ (\d+) for every C \(Z20b.s Statement 3", r20h)
z_all = int(m.group(1))
m = re.search(r"read (\d+) \+ 4·(\d+) = \*\*(\d+)\*\* and (\d+) \+ 4·(\d+) = \*\*(\d+)\*\*", r20h)
b8, y9, v9, b10, y10, v10 = map(int, m.groups())
assert (b8, b10) == (a8, a10) and b8 + 4 * y9 == v9 and b10 + 4 * y10 == v10
print(f"(4) the two placements that take Z20b's Statements 9 and 10 ((pi1) of (8,4,4,4,4) and of (10,4,4,4,2)): with them {a8} + 4*{y9} = {v9} and {a10} + 4*{y10} = {v10}; "
      f"with {z_all} (Z20b's Statement 3 and the second sentence of Z20's Theorem 7) in their place: {a8} + 4*{z_all} = {a8 + 4 * z_all} and {a10} + 4*{z_all} = {a10 + 4 * z_all}; "
      f"at most {TARGET}: {a8 + 4 * z_all <= TARGET}, {a10 + 4 * z_all <= TARGET}")
tab = dict((mm.group(1), int(mm.group(2))) for mm in re.finditer(r"\| (\([0-9,]+\)) \| [^|]*? \| \*\*(\d+)\*\* \| attained", n24))
assert len(tab) == 13
T = int(re.search(r"\|T\| = 2·C\(20,11\) = (\d+)", r20h).group(1))
m = re.search(r"the 7450 of its Remark NH′ \(\"7450 for 7498\"\), with the 560 would give (\d+)", r20h)
alt = int(m.group(1))
u5174 = int(re.search(r"\|S\| ≤ (\d+) in \(π4\)", r20h).group(1))
print(f"(5) referee j24b's third line: (pi4) (|S| at most {u5174} by U22) at Statement 11's {z_all}: the room for |S| by list is {TARGET} - {T} - 4*{z_all} - N24's number:")
below = []
for lst, nb in tab.items():
    if lst == "(6,6,4,4,4)":
        continue
    room = TARGET - T - 4 * z_all - nb
    if room < alt:
        below.append((lst, room))
    print(f"      {lst}: {room}{'  (below the ' + str(alt) + ' that R20h names without U20s Statement 14)' if room < alt else ''}")
print(f"    lists of the twelve whose room is below {alt}: {below}; every room is at least {u5174}: {all(TARGET - T - 4 * z_all - nb >= u5174 for l, nb in tab.items() if l != '(6,6,4,4,4)')}")
m = re.search(r"at most (\d+) \+ 4·(\d+) \+ (\d+) \+ (\d+) = \*\*(\d+)\*\* signings \((\d+) below 501954\)", r20h)
t6, z6, s6, h6, v6, room6 = map(int, m.groups())
nc = int(re.search(r"\*\*\|N′\(B\)\| ≤ (\d+) = 10296 \+ 14572\*\*", n24).group(1))
assert t6 + 4 * z6 + s6 + h6 == v6 and TARGET - v6 == room6
print(f"(6) referee j24b's fourth line: case (i) is {t6} + 4*{z6} + {s6} + {h6} = {v6}, {room6} to spare; with N24 (c)'s {nc} for H24's {h6}: {t6 + 4 * z6 + s6 + nc}, at most {TARGET}: {t6 + 4 * z6 + s6 + nc <= TARGET}")
# U22's Statement 7 and the list (14,4,2,2,2)
m = re.search(r"without Statement 7, (\d+) stands and ρ\(\(14,2,2,2,2\)\) = \d+; with neither, (\d+) = \d+ \+ \d+ stands", r20h)
w7, wn = map(int, m.groups())
u7128 = 7128
assert re.search(r"7242, 7128 for the ten heavy lists", r20h)
cand = [int(mm.group(1)) for mm in re.finditer(r"\| \(14,4,2,2,2\) \| (\d+) \| [^|]*? \| (\d+) \|", r20h) if TARGET - int(mm.group(1)) == int(mm.group(2))]
assert len(cand) == 1, cand            # the row of Statement 11's table: its second number is its room
f14 = cand[0]
assert f14 == T + 4 * z_all + u7128 + tab["(14,4,2,2,2)"]
print(f"(7) the list (14,4,2,2,2) in the first column of Statement 11: {T} + 4*{z_all} + {u7128} + {tab['(14,4,2,2,2)']} = {f14}; without U22's Statement 7 ({w7} for {u7128}): {f14 + w7 - u7128}; with neither that nor R14a's Fact E16 ({wn}): {f14 + wn - u7128}; at most {TARGET}: {f14 + wn - u7128 <= TARGET}")
# R20a's cases, for the referees' lines on equality
m = re.search(r"if 11 ∤ n, at most \*\*(\d+)\*\*; if 3\^5 ∤ n, at most \*\*(\d+)\*\*; if 25 ∤ n, at most \*\*(\d+)\*\*; if 7 ∤ n, at most \*\*(\d+)\*\*", r20a)
m11, m243, m25, m7 = map(int, m.groups())
lc = base[(18, 4, 2)]
print(f"(8) referee j24b's first line: R20a's Remark R24'' (5'): {m11} if 11 does not divide n, {m243} if 3^5 does not, {m25} if 25 does not, {m7} if 7 does not; "
      f"the last three are below {lc}: {max(m243, m25, m7) < lc}; so more than {lc + C2412} bad signings need 3^5*25*7 = {243 * 25 * 7} to divide the modulus; {m11} is above {lc}: {m11 > lc}")
cases = {}
cases["beta, not (16,2,2)"] = int(re.search(r"that is at most \*\*(\d+)\*\* if the 3-split of C is not \(16,2,2\)", r20a).group(1))
cases["beta, (16,2,2), given (Z1)"] = int(re.search(r"= \*\*(\d+) given \(Z1\)\*\*", r20a).group(1))
cases["beta', gamma, delta-not-equal"] = int(re.search(r"\*cases \(β′\), \(γ\), \(δ≠\):\* at most [^=]*= \*\*(\d+)\*\*", r20a).group(1))
cases["delta"] = int(re.search(r"\*case \(δ\), every placement:\* at most [^=]*= \*\*(\d+)\*\*", r20a).group(1))
x7 = int(re.search(r"\*case \(α\), X_W > 31848:\* at most \*\*(\d+)\*\* \(Lemma X7\)", r20a).group(1))
print(f"(9) referee j24b's second line: R20a's Theorem R24, the cases other than (alpha): {cases}; all below {lc}: {max(cases.values()) < lc}; "
      f"case (alpha) with X_W > 31848: at most {x7}, so more than {x7} + {C2412} = {x7 + C2412} bad signings need X_W <= 31848")
r20h_ii = int(re.search(r"other than \(6,6,4,4,4\): at most \*\*(\d+)\*\*", r20h).group(1))
r20h_i = int(re.search(r"if B is not heavy: at most \*\*(\d+)\*\*", r20h).group(1))
mx = max(m11, r20h_ii, r20h_i, lc, others_open)
print(f"(10) on a modulus that is not a multiple of 467775: max({m11}, {r20h_ii}, {r20h_i}, {lc}, {others_open}) = {mx} outside sum 0, in all {mx + C2412}")
# the rows that take H24's Statement 6 or N24 (c) for B not heavy
r1644 = flat("round24e/r1644/result.final.md")
m = re.search(r"\(i\) If B is not heavy: at most (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*(\d+)\*\*", r1644)
a, bb, c, d, v = map(int, m.groups())
print(f"(11) R1644 (i), B not heavy: {a} + {bb} + {c} + {d} = {a + bb + c + d}; with N24's {S.NP[24]} for H24's {d}: {a + bb + c + S.NP[24]} (at most {TARGET}: {a + bb + c + S.NP[24] <= TARGET}); with N24 (c)'s {nc}: {a + bb + c + nc} (at most {TARGET}: {a + bb + c + nc <= TARGET})")
r1086 = flat("round24e/r1086/result.final.md")
m = re.search(r"at most (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*(\d+)\*\* if B is not heavy", r1086)
a, bb, c, d, v = map(int, m.groups())
print(f"(12) R1086 (ii), B not heavy: {a} + {bb} + {c} + {d} = {a + bb + c + d} (the text: {v}); with N24's {S.NP[24]} for H24's {d}: {a + bb + c + S.NP[24]}; with N24 (c)'s {nc}: {a + bb + c + nc}; at most {TARGET}: {a + bb + c + S.NP[24] <= TARGET}, {a + bb + c + nc <= TARGET}")
p24 = flat("round24e/p24/result.final.md")
m = re.search(r"\(R4\) alone has (\d+) and (\d+) for these two rows", p24)
q1, q2 = map(int, m.groups())
m = re.search(r"- (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*488432\*\*, - (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = \*\*493296\*\*", p24)
g = list(map(int, m.groups()))
print(f"(13) P24, the rows (14,8,2) and (12,10,2) with (R4) alone for S' ({q1}, {q2} for {g[1]}, {g[5]}): {g[0] + q1 + g[2] + g[3]} and {g[4] + q2 + g[6] + g[7]}; at most {TARGET}: {g[0] + q1 + g[2] + g[3] <= TARGET}, {g[4] + q2 + g[6] + g[7] <= TARGET}")

# ---------------- added after the referees' second looks ----------------
# assertions for comparisons that were only printed (referee j24a's remark on check (h))
assert got == said and [g <= TARGET for g in got] == [True, True, False, True, True]
_rest = max(v for s_, v in closed_final.items() if s_ != (18, 4, 2))
assert max(_rest, r2, others_open) == others_open == max(_rest, r3, others_open)
assert max(m243, m25, m7) < lc < m11 and max(cases.values()) < lc and mx == m11
assert a8 + 4 * z_all > TARGET and a10 + 4 * z_all > TARGET
print("(14) for referee j24a's line (Theorem J24 needs none of the three joined values directly):")
m = re.search(r"\(21,3\) stays closed only while b\(19\) ≤ (\d+) and b\(18\) ≤ (\d+)", t24)
lim19, lim18 = map(int, m.groups())
b18_single = S.Z(18) + o18
assert b18_single <= lim18 and S.b[18] <= lim18
print(f"    the five rows with the single texts' own numbers: {dict(zip(['(18,6)', '(18,3,3)', '(18,4,2)', '(20,4)', '(22,2)'], got))}; four stay at most {TARGET}; (18,4,2) by Remark R1842' (iii): {r2} ({r3} without the two referees' remarks)")
print(f"    (21,3): T24's Remark B has it closed while b(18) <= {lim18}; with T18's own O(18) = {o18}, b(18) = C(18,9) + {o18} = {b18_single}, at most {lim18}: {b18_single <= lim18}")
print(f"    the largest closed row is then {second[1]} with {second[0]}")
m = re.search(r"the cruder 32626 gives (\d+);", r20a)
foot = int(m.group(1))
assert m25 < foot < lc and foot < m11
print(f"(15) referee j24a's second line: the footing of the line for 25 in (5'): without it {foot} for {m25}; below {m11}: {foot < m11}; below {lc}: {foot < lc}")
m = re.search(r"\|S\| ≤ \|N′\(A\)\| \+ \|Exc\(A\)\| ≤ (\d+) \(\(H2\), \(H3\), U22.s Statement 4, last sentence\)", r20h)
n22 = int(m.group(1))
assert n22 == s6
c1 = t6 + 4 * z6 + 2 * n22 + h6
c2 = t6 + 4 * z6 + 2 * n22 + nc
assert c1 <= TARGET < c2
print(f"(16) referee j24b's footing for case (i): |S| <= 2*{n22} = {2 * n22}; {t6} + 4*{z6} + {2 * n22} + {h6} = {c1}, at most {TARGET}: {c1 <= TARGET}; with N24 (c)'s {nc} for H24's {h6}: {c2}, at most {TARGET}: {c2 <= TARGET}")
thr = max(others_open, r20h_i, r20h_ii, m243, m25, m7)
assert thr == m243 and max(second[0], r2, r3) <= others_open and m11 > thr
print(f"(17) referee j24b's line: with Remark R1842' (iii): max({others_open} [every row but (20,2,2)], {r20h_i} [not heavy], {r20h_ii} [another heavy list], {m243} [3^5], {m25} [25], {m7} [7]) = {thr}; "
      f"so more than {thr} + {C2412} = {thr + C2412} bad signings need the row (20,2,2), the list (6,6,4,4,4) and 3^5*25*7 = {243 * 25 * 7} dividing the modulus; the number for 11 is {m11}, above {thr}: 11 is not reached")
assert foot < m243 == thr
print(f"(18) referee j24a's third line: the footing of the line for 25 and Remark E9: {foot} is below {m243}: {foot < m243}")
