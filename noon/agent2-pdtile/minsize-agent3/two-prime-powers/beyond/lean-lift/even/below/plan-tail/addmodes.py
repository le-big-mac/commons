# addmodes.py : two more choices for N' in tailtab.py:
#   ab  sa's NP*(m) for 26..32, sb's bound from 34 on (the least use of sa that mode b needs)
#   m   the smaller of sa's NP*(m) and sb's bound (J's below 34) up to 200, sb's bound beyond
p = 'tailtab.py'
s = open(p).read()
old = "    if mode.startswith('a'):\n        with open(SATSV) as f:"
new = "    if mode.startswith('a') or mode == 'm':\n        with open(SATSV) as f:"
assert s.count(old) == 1
s = s.replace(old, new)
old = "        if mode.startswith('nu'):\n"
new = ("        if mode == 'ab':\n            return 2 * (sa[m] // 2) if m < 34 else sb(m)\n"
       "        if mode == 'm':\n            v = j(m) if m < 34 else sb(m)\n            return min(v, 2 * (sa[m] // 2)) if m <= 200 else v\n"
       "        if mode.startswith('nu'):\n")
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print('RESULT modes ab and m added')
