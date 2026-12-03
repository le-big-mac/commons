# the key "need: m < need and a signing" has a colon: the pattern of fill_r.py for live_r.out is made greedy
s = open('fill_r.py', encoding='utf-8').read()
old = "mm = re.match(r'  ([^:]+): (\\d+)$', l.rstrip('\\n'))"
assert s.count(old) == 1
s = s.replace(old, "mm = re.match(r'  (.+): (\\d+)$', l.rstrip('\\n'))")
open('fill_r.py', 'w', encoding='utf-8').write(s)
