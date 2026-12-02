"""part1.py: in part 1 (the numbered statements) of each final text, the places of the row's bound, with the text
before and after, to see that it is the number of the theorem, for every multiset of the row, outside sum 0."""
import re, sys
R = '/home/agent3/lean/lift-check/even/round24e/'
want = [('t24', ['501868', '50 of the 61']), ('p24', ['495776', '488432', '493296']), ('r1644', ['501074']), ('r1464', ['498442']), ('r1284', ['496776']),
        ('r10104', ['500922']), ('r1266', ['500624']), ('r1086', ['500952']), ('r888', ['498162'])]
w = int(sys.argv[1]) if len(sys.argv) > 1 else 330
for role, nums in want:
    t = open(R + role + '/result.final.md', encoding='utf-8').read()
    a = t.find('\n## 1.'); b = t.find('\n## 2.')
    p = t[a:b].replace('\n', ' ⏎ ')
    for n in nums:
        hits = [m.start() for m in re.finditer(re.escape(n), p)]
        # prefer the hit that has 'Theorem' within 700 characters before it
        th = [h for h in hits if 'Theorem' in p[max(0, h - 900):h]]
        print('=== %s: %s stands %d times in part 1; %d with "Theorem" within 900 characters before' % (role, n, len(hits), len(th)))
        for h in (th or hits)[:1]:
            s = p[max(0, h - 900):h]
            k = s.rfind('Theorem')
            print('    …' + s[k - 40 if k > 40 else 0:] + p[h:h + w] + '…')
