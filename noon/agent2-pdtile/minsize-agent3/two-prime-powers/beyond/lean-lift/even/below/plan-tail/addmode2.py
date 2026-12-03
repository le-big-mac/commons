# addmode2.py : one more choice for N' in tailtab.py:
#   bs  the smaller of J's number and sb's own even number 2*floor(tau*(m)*2^(m-1)) for 26..100 (the table of sb's part 4 (D),
#       read from sb's text by program), sb's headline bound beyond 100
p = 'tailtab.py'
s = open(p).read()
old = "    def even2(num, den):\n"
new = ("    sbt = {}\n    if mode == 'bs':\n"
       "        with open('/home/agent3/lean/lift-check/even/below/sb/result.as-returned.md', encoding='utf-8') as f:\n"
       "            for line in f:\n"
       "                c = [t.strip() for t in line.strip().strip('|').split('|')]\n"
       "                if len(c) == 10 and c[0].isdigit() and c[5].isdigit():\n"
       "                    sbt[int(c[0])] = int(c[5])\n"
       "        assert sorted(sbt) == list(range(26, 101, 2)), sorted(sbt)\n\n"
       "    def even2(num, den):\n")
assert s.count(old) == 1
s = s.replace(old, new)
old = "        if mode == 'ab':\n"
new = "        if mode == 'bs':\n            return min(j(m), sbt[m], sb(m) if m >= 34 else j(m)) if m <= 100 else sb(m)\n        if mode == 'ab':\n"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print('RESULT mode bs added')
