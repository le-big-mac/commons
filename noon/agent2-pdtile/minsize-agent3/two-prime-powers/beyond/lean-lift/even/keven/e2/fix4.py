import subprocess, re
p1 = open('part1.md').read(); p2 = open('part2.md').read()
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p1 = rep(p1, "(today's texts have K_odd = 0.660887…; this is a second, cruder road to a bound, and it shares nothing with them but the first text's Lemma C).",
 "(by the brief, today's texts have K_odd = 0.660887…; this is a second, cruder road to a bound, which does not use them).")
p1 = rep(p1, "(The binding case is OO with single elements in the classes 1, 2, where the texts on K_odd have their supremum.)",
 "(The binding case is OO with single elements in the classes 1, 2; there K_other is 1/2 for {1, 2} on Z_3 and 337/512 for the twelve elements on Z_105.)")
p2 = rep(p2, "the bound P_van ≤ b₇ is Theorem Q's and these do not come near it by construction only up to 5/32;",
 "the bound P_van ≤ b₇ is Theorem Q's, and the planted classes do not come near it (by hand their largest probability of vanishing is 5/32, for (5,1,1));")
p2 = rep(p2, "`fix1.py`, `fix2.py`, `fix3.py` (wording; Lemma 7 put in)", "`fix1.py`, `fix2.py`, `fix3.py`, `fix3b.py`, `fix4.py` (wording; Lemma 7 put in)")
now = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()
p1, k = re.subn(r"this text closed at \d\d:\d\d UTC", f"this text closed at {now} UTC", p1); assert k == 1
open('part1.md', 'w').write(p1); open('part2.md', 'w').write(p2); open('result.md', 'w').write(p1 + "\n" + p2); print("ok", now)
