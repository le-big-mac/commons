# rec_ref.py -- second look: the record multiset (cut from the common brief of round24b) and its reduction modulo 42525,
# counted with my own counter cnt_ref.py; and the search of its elements in P24's final text.
import re
import cnt_ref as c
EVEN = c.EVEN
b = c.flat(EVEN + "round24b/brief-twenty-four-b-COMMON.md")
m = re.search(r"on Z_467775 = Z_\(3\^5·5\^2·7·11\), that is 501954 outside \"sum 0\", for the multiset \[((?:\d+, ){23}\d+)\]", b)
B = [int(x) for x in m.group(1).split(", ")]
assert len(B) == 24
print(f"the record from the brief of round24b: {len(B)} elements, {len(set(B))} different values")
for n in (467775, 42525):
    Bn = sorted(x % n for x in B)
    fs, lev = c.first_split(Bn, n)
    tot, per = c.count(Bn, n)
    print(f"Z_{n} ({len(per)} divisors): first split {fs} at level {lev}; bad {tot}; sum 0: {per[1]}; outside: {tot - per[1]}")
p24 = c.flat(EVEN + "round24e/p24/result.final.md")
hits = {v: len(re.findall(r"(?<!\d)%d(?!\d)" % v, p24)) for v in sorted(set(B))}
print(f"P24's final text: different values of the record found: {sum(1 for v in hits.values() if v)} of {len(hits)}; hits in all: {sum(hits.values())}; least hits of a value: {min(hits.values())}")
raw = open(EVEN + "round24e/p24/result.final.md", encoding="utf-8").read().split("\n")
i0 = next(i for i, l in enumerate(raw) if "How the record lies at 25" in l)
el = []
for l in raw[i0: i0 + 45]:
    mm = re.match(r"\s*(\d{5,6})\b", l)
    if mm: el.append(int(mm.group(1)))
print(f"lines after 'How the record lies at 25' (line {i0+1}) that begin with an element: {len(el)}; as a multiset equal to the record: {sorted(el) == sorted(B)}")
for name, sub in [("R20a", "round24d/r20a"), ("R20h", "round24d/r20h")]:
    t = c.flat(EVEN + sub + "/result.final.md")
    print(f"{name}: different values of the record found: {sum(1 for v in set(B) if re.search(r'(?<!\d)%d(?!\d)' % v, t))} of {len(set(B))}")
