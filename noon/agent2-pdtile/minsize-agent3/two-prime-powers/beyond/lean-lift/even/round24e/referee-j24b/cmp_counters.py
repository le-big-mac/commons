# (1) the record reduced modulo 42525 (R20a's "501944 occurs on Z_42525"), by my counter;
# (2) the author's count24.py held against my counter on further multisets of my choice.
import re, sys, math, random
sys.path.insert(0, "/home/agent3/lean/lift-check/even/round24e/j24")
import cnt_ram as C
import count24 as A
src = "/home/agent3/lean/lift-check/even/round24b/brief-twenty-four-b-COMMON.md"
t = re.sub(r"\s+", " ", open(src).read())
rec = [int(x) for x in re.search(r"for the multiset \[([0-9, ]+)\]", t).group(1).split(",")]
assert len(rec) == 24
cases = []
cases.append(("the record reduced modulo 42525, on Z_42525 (R20a: 501944 = 335920 + 127392 + 7712 + 30920)", 42525, [b % 42525 for b in rec], 501944))
v = rec[:]
v[v.index(45826)] = 300976
v[v.index(159401)] = 414551
cases.append(("R20a's Theorem R24 (vii): the record with one 45826 replaced by 300976 and one 159401 by 414551, on Z_467775 (R20a: 501952)", 467775, v, 501952))
w = rec[:]
w[w.index(45826)] = 139381
cases.append(("R20a's Remark R24'': the record with one 45826 replaced by 139381, on Z_467775 (R20a: 501666)", 467775, w, 501666))
random.seed(24122)
x = [random.randrange(3465) for _ in range(12)]
x = x + [(b + 1155 * random.choice([0, 1, 2])) % 3465 for b in x]
cases.append(("a multiset of my own: twelve random elements of Z_3465 and twelve translates of them by multiples of 1155", 3465, x, None))
y = [(b * 7) % 467775 for b in rec]   # 7 is not a unit modulo 467775: another multiset
cases.append(("the record multiplied by 7 (not a unit), on Z_467775", 467775, y, None))
for name, n, B, said in cases:
    fs = C.first_split(B, n)
    t0, z, o, perd = C.count(B, n, verbose=False)
    ta, per_d = A.count(B, n, verbose=False)
    za = per_d[1]
    same_d = all(per_d[d] == c for d, c, _ in perd)
    print(name)
    print("   multiset:", sorted(B))
    print("   first split (mine): %s; (the author's function): %s" % (fs, A.first_split(B, n)))
    print("   my counter: bad %d, sum 0 %d, outside %d   |   count24.py: bad %d, sum 0 %d, outside %d   |   equal: %s; equal at every divisor (%d divisors): %s%s" % (
        t0, z, o, ta, za, ta - za, (t0, z) == (ta, za), len(perd), same_d, "" if said is None else "; the text's number outside sum 0: %d, equal: %s" % (said, said == o)))
