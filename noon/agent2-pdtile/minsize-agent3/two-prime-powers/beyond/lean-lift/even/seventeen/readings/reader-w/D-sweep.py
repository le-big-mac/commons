import sys, re
page = sys.argv[1]; pats = sys.argv[2]; lo = int(sys.argv[3]); hi = int(sys.argv[4]); width = int(sys.argv[5]) if len(sys.argv) > 5 else 260
s = open(page, encoding='utf-8').read()
if hi <= 0: hi = len(s)
rx = re.compile(pats)
seen = set()
for m in rx.finditer(s):
    k = m.start()
    if not (lo <= k < hi): continue
    # sentence bounds
    a = max(s.rfind('. ', 0, k), s.rfind('\n', 0, k), s.rfind('] ', 0, k), s.rfind('; ', 0, k)) + 1
    ends = [x for x in (s.find('. ', k), s.find('\n', k), s.find('.]', k)) if x >= 0]
    e = min(ends) if ends else len(s)
    if (a, e) in seen: continue
    seen.add((a, e))
    ln = s.count('\n', 0, k) + 1
    nxt = s[e:e + 700]
    nl = nxt.find('\n'); nxt = nxt if nl < 0 else nxt[:nl]
    flag = 'NEW-BRACKET-NEAR' if '99:99' in nxt[:400] or '99:99' in s[max(a-200,0):e] else '-'
    print(f'L{ln} [{flag}] {s[a:e+2].strip()[:width]}')
