"""Second run of the referee's exact counts: designed multisets for what the first run did not exercise
(Remark O7 with a signing; (R5) for even m; S' for three even classes; larger rows of three odd classes).
Uses the functions of brute_ra.py (its text without the last line, which starts its own run)."""
src = open("brute_ra.py", encoding="utf-8").read()
assert src.rstrip().endswith("main()")
exec(src.rstrip()[:-len("main()")])

def crt(mods, res):
    n = 1
    for q in mods: n *= q
    return next(b for b in range(n) if all(b % q == r for q, r in zip(mods, res)))

cases = []
full = [0, 1, 2, 3, 4]
def mk15(cl): return [crt((3, 5), (t, r)) for t in range(3) for r in cl[t]]
# Remark O7: a class of nine elements (3,3,3) at the next level and a class of two / four equal elements, on Z_9
A9 = [0, 0, 0, 3, 3, 3, 6, 6, 6]
cases.append((9, A9 + [1, 1], "O7 c=2 (9,2) on Z_9"))
cases.append((9, A9 + [1, 1, 1, 1], "O7 c=4 (9,4) on Z_9"))
cases.append((9, A9 + [1, 1, 4, 4], "O7 c=4 (9,4) on Z_9, two pairs"))
cases.append((9, [0, 0, 0, 3, 3, 3, 6, 6, 6, 0, 3] + [1, 1], "O7 c=2 (11,2) on Z_9"))
cases.append((9, [0, 3, 6] + [1, 1], "O7 c=2 (3,2) on Z_9"))
cases.append((9, [0, 3, 6, 0, 0] + [1, 1, 1, 1], "O7 c=4 (5,4) on Z_9"))
cases.append((27, [0, 9, 18, 3, 12, 21, 6, 15, 24] + [1, 1], "O7 c=2 (9,2) on Z_27, class (3,3,3) with (1,1,1) below"))
cases.append((45, [crt((9, 5), (r9, r5)) for r9 in (0, 3, 6) for r5 in (0, 0, 0)] + [crt((9, 5), (1, 0))] * 2, "O7 c=2 (9,2) on Z_45"))
# (R5) for even m with a signing of II: (4,1,1), (6,1,1), (4,3,1), (9,5,1)... on Z_15
cases.append((15, mk15([[1, 2, 3, 4], [0], [0]]), "(4,1,1) even m"))
cases.append((15, mk15([[1, 2, 3, 4, 2, 2], [0], [0]]), "(6,1,1) even m"))
cases.append((15, mk15([[1, 2, 3, 4], [0, 3, 3], [0]]), "(4,3,1) even m"))
cases.append((15, mk15([[1, 2, 3, 4], [1, 2, 3, 4], [0]]), "(4,4,1) odd m"))
cases.append((15, mk15([[1, 2, 3, 4, 0, 0], [1, 2, 3, 4], [0]]), "(6,4,1) odd m"))
cases.append((15, mk15([[1, 2, 3, 4], [0, 1, 1], [0, 2, 2]]), "(4,3,3) even m"))
cases.append((15, mk15([[1, 2, 3, 4, 1, 1], [0, 1, 1], [0, 2, 2]]), "(6,3,3) even m"))
# S' for three even classes: (10,2,2), (10,4,2), (12,2,2)
cases.append((15, mk15([full + full, [1, 1], [2, 2]]), "(10,2,2)"))
cases.append((15, mk15([full + full, [1, 1, 3, 3], [2, 2]]), "(10,4,2)"))
cases.append((15, mk15([full + full + [0, 0], [1, 1], [2, 2]]), "(12,2,2)"))
cases.append((15, mk15([full + full, [1, 2], [1, 2]]), "(10,2,2) b"))
# three odd classes with S': (11,3,3), (11,3,1), (7,5,3), (3,7,3), (7,7,3)
cases.append((15, mk15([full + full + [0], [0, 4, 4], [0, 1, 1]]), "(11,3,3)"))
cases.append((15, mk15([[3, 4] + full, [0, 1, 2], [0, 1, 2, 3, 3]]), "(7,3,5)"))
cases.append((15, mk15([[3, 4] + full, [3, 4] + full, [0, 1, 2]]), "(7,7,3)"))
cases.append((15, mk15([[3, 4] + full, [0, 1, 2], [0, 1, 2]]), "(7,3,3)"))
cases.append((15, mk15([[3, 4] + full, [3, 4] + full, [0]]), "(7,7,1)"))
# one odd and two even with D: (5,6,6)?, (1,6,6) again with seven: on Z_21
def mk21(cl): return [crt((3, 7), (t, r)) for t in range(3) for r in cl[t]]
f7 = list(range(7))
cases.append((21, mk21([f7 + [0], f7 + [0], [0]]), "(8,8,1) on Z_21"))
cases.append((21, mk21([f7, f7, [1, 1]]), "(7,7,2) on Z_21"))
cases.append((21, mk21([f7, [1, 1, 2, 2], [1, 1]]), "(7,4,2) on Z_21"))
for n, B, lab in cases:
    assert len(B) <= 17
    before = len(viol)
    run(n, B, lab)
    print("ran %-60s m=%d  violations: %d" % (lab, len(B), len(viol) - before))
print("multisets: %d" % len(cases))
print("%-100s %8s %8s %8s  %s" % ("check", "cases", "nonempty", "equal", "largest count/bound"))
for k in sorted(stat):
    s = stat[k]
    print("%-100s %8d %8d %8d  %s" % (k, s[0], s[1], s[2], "-" if s[3] is None else "%s / %s" % s[3]))
print("VIOLATIONS: %d" % len(viol))
for v in viol[:40]: print("  ", v)
assert not viol
