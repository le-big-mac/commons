s = open('tabh24.py').read()
a = "            bound = p + t + t2 + A24\n"
b = "            bound = p + t + t2 + A24; E24PARTS[(H, R)] = (p, t, t2, bound)\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "case = {}; best = defaultdict(list); INFO = {}\n"
b = "case = {}; best = defaultdict(list); INFO = {}; E24PARTS = {}\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "say('all assertions hold')\n"
b = '''# ---- the rule-E lines of N24's own table output, held against the numbers computed here ----
import re
def n24sizes(txt):
    out = []
    for part in txt.split(','):
        if '^' in part:
            x, k = part.split('^'); out += [int(x)] * int(k)
        else: out.append(int(part))
    return tuple(out)
seen24 = 0
for line in open('/home/agent3/lean/lift-check/even/round-n24/n24/tab24.out'):
    m = re.match(r"^\\s+\\(\\((.*)\\); (\\d+)\\): (\\d+) \\+ (\\d+) \\+ (\\d+) \\+ 2056 = (\\d+)\\s*$", line)
    if m:
        key = (n24sizes(m.group(1)), int(m.group(2)))
        assert E24PARTS[key] == tuple(int(m.group(j)) for j in (3, 4, 5, 6)), (key, E24PARTS[key], line)
        seen24 += 1
assert seen24 == 14 and len(E24PARTS) == 22
say("N24's table output (tab24.out): its %d printed lines of rule E (p + t + t'' + 2056 = sum) agree with the numbers computed here; structures under rule E: %d" % (seen24, len(E24PARTS)))
say('all assertions hold')
'''
assert s.count(a) == 1; s = s.replace(a, b)
open('tabh24.py', 'w').write(s)
print('edit 18 made')
