# edit10.py : core26.build gets a parameter `start` (the first size whose b and os the table forms itself; 25 as before)
# and two more readings of os below the start (run once; the default behaviour is unchanged, which rerunning table26.py shows)
p = 'core26.py'
s = open(p, encoding='utf-8').read()
reps = [
 ("def build(inp, upto=38, opt=None, osvariant='smaller', np_over=None, b24=None, nu_over=None, keep_rows=True, check_exact=True):",
  "def build(inp, upto=38, opt=None, osvariant='smaller', np_over=None, b24=None, nu_over=None, keep_rows=True, check_exact=True, start=25):"),
 ("        if m % 2 == 0 and m < 24:\n            continue\n",
  "        if m % 2 == 0 and m < min(24, start):\n            continue\n"),
 ("            if m <= 23:\n                assert big >= env.bd[m] or not check_exact   # the rules are not below the exact value of the \"Given\"\n"
  "                if m <= 21:\n                    env.osd[m] = min(inp['os'][m], osr) if osvariant == 'smaller' else inp['os'][m]\n"
  "                else:\n                    env.osd[m] = min(osr, env.bd[m])\n",
  "            if m < start:\n                assert big >= env.bd[m] or not check_exact   # the rules are not below the exact value of the \"Given\"\n"
  "                if osvariant == 'rule' or (osvariant == 'given13' and m >= 15):\n"
  "                    env.osd[m] = min(osr, env.bd[m])     # the rule's number beside the b(m) of the \"Given\"\n"
  "                elif m <= 21:\n                    env.osd[m] = min(inp['os'][m], osr) if osvariant == 'smaller' else inp['os'][m]\n"
  "                else:\n                    env.osd[m] = min(osr, env.bd[m])\n"),
 ("            if m >= 26:\n                env.bd[m] = r['X']\n", "            if m >= start:\n                env.bd[m] = r['X']\n"),
]
for a, b in reps:
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
