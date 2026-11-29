import subprocess, re
p1 = open('part1.md').read(); p2 = open('part2.md').read()
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p2 = rep(p2, "(the generator of T1, on the same moduli and Z_3, 15, 21, 105, and variants", "(the generator of T1, on the same moduli and Z_3, 15, 21, 35, 105, and variants")
p2 = rep(p2, "In shape (1c) the first text's weights are attained one at a time with the parity of r:", "In the shapes (1c) and (1a) the first text's weights are attained one at a time with the parity of r:")
p2 = rep(p2, "`fix3b.py`, `fix4.py` (wording; Lemma 7 put in)", "`fix3b.py`, `fix4.py`, `fix5.py` (wording; Lemma 7 put in)")
now = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()
p1, k = re.subn(r"this text closed at \d\d:\d\d UTC", f"this text closed at {now} UTC", p1); assert k == 1
open('part1.md', 'w').write(p1); open('part2.md', 'w').write(p2); open('result.md', 'w').write(p1 + "\n" + p2); print("ok", now)
