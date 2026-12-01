s = open("chk20.py").read()
old = '                if not ok: bad("S2(P): form or sum", idx, e, s, Dl)\n'
new = old + '                if e % 13 == 0 and e % 11 == 0: bad("E1 (referee): 13^c 7^l 11^a with its top levels live occurs", idx, e, Dl)\n'
assert old in s; s = s.replace(old, new)
open("chk20.py", "w").write(s)
