"""count_lists.py: counts of the members of lists quoted from the referees' reports (copied here by hand from the
reports' lines; each list is printed so that it can be compared with the report by eye)."""
import re
K = '/home/agent3/lean/lift-check/even/keven/'
r2 = open(K + 'report-referee-e2.md', encoding='utf-8').read()
m = re.search(r'at most 15 elements on Z_([0-9, ]+):', r2); mod = [x.strip() for x in m.group(1).split(',')]
print('E2 referee, moduli of the 635,088 evaluations:', mod, len(mod))
r1 = open(K + 'report-referee-e1.md', encoding='utf-8').read()
m = re.search(r'Norm ≤ 9, complete: m = ([0-9, ]+) \(', r1); o = [x.strip() for x in m.group(1).split(',')]
print('E1 referee, orders with a complete search to norm 9:', o, len(o))
t = open(K + 'e2/result.final.md', encoding='utf-8').read()
rows = [l for l in t.split('\n') if l.startswith('> | (β)') or l.startswith('> | OO') or l.startswith('> | mixed')]
print('E2 Theorem 3, table lines:', len(rows), ' by type:', sum(l.startswith('> | (β)') for l in rows), sum(l.startswith('> | OO') for l in rows), sum(l.startswith('> | mixed') for l in rows))
r3 = open(K + 'report-referee-e3.md', encoding='utf-8').read()
for key in ['𝔽, ten members', '𝔾, seven members', 'Hybrids, three members', '486 decorations, 799,844,814 pairs', 'Two planted errors']:
    print('E3 referee has', repr(key), ':', key in r3)
for key in ['23,425 decorations of at most 16 elements, 48,543 pairs', '617,400 decorations', '52,603 decorations of at most 14 elements on 17 moduli', '42,930 decorations']:
    print('E1 referee has', repr(key), ':', key in r1)
s = open('/home/agent3/pq2/rule-drafts/round-Y/section-27.as-built.md.txt', encoding='utf-8').read()
print('words in section 27 as built:', len(s.split()))
