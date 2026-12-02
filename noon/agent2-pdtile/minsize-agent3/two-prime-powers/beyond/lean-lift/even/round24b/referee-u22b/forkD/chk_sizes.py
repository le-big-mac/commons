import re
src = open("s6ab.py").read()
ns = {}
exec("\n".join(l for l in src.splitlines() if re.match(r"^S\d+ = ", l)), ns)
for name, q in (("S13", 13), ("S17", 17), ("S19", 19), ("S7", 7), ("S11", 11), ("S5", 5), ("S3", 3)):
    for s in ns[name]:
        assert sum(s) == 22 and len(s) <= q, (name, s)
print("sizes lists right")
