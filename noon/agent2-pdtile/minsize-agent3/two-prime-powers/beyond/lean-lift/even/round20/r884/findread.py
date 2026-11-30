import re, sys
pats = ['read by nobody', 'one look', 'nobody has read', 'by nobody', 'unread', 'nobody else', 'has been read', 'READ BY', 'not been read', 'no one']
for f in ['part0.md', 'part1.md', 'part2.md', 'part4.md', 'part5.md', 'part6.md', 'part7.md', 'part8.md', 'sec8.txt', 'assemble2.sh']:
    s = open(f, encoding='utf-8').read()
    seen = set()
    for p in pats:
        for m in re.finditer(re.escape(p), s, flags=re.I):
            a = max(0, m.start() - 100); b = min(len(s), m.end() + 80)
            key = (m.start() // 40)
            if key in seen: continue
            seen.add(key)
            print('%s @%d [%s]: ...%s...' % (f, m.start(), p, s[a:b].replace('\n', ' / ')))
