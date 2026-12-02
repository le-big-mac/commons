"""Third map: takes the tables of plan24-third.src.md from table3.out (the program's own lines, nothing typed), fills
them and the time into the source and writes /home/agent3/lean/lift-check/even/round24e/plan24-third.md.
usage: maketables3.py [show]"""
import re, sys, time
lines = open('table3.out').read().split('\n')
# table B: the eleven rows
head = '| row | E | S′ by the Rules | III by the Rules or an existing lemma | left for S′ + III under (6,6,4,4,4) (N′ at 30928) | above (+) | left if B is not heavy (17440) | then | the tree\'s number for III | best multiset known: total; S′ + III + N′; its lists at 5 and 7 | below 3206110 |'
B = [head, '|' + '---|' * 11]
for l in lines:
    if l.startswith('   | ('): B.append(l.strip().replace("S'", 'S′').replace("N'", 'N′'))
assert len(B) == 13
# table C: what each row text must reach
C = ['| row | III outside N′ may have, if S′ stays at the Rules\' number | the tree\'s number, and the room | S′ may have, if III is at the tree\'s number | S′ by the Rules | S′ + N′ may have with III at the tree; the best multiset has |', '|---|---|---|---|---|---|']
for l in lines:
    m = re.match(r"   (\(\d+,\d+,\d+\)): III may have (\d+) \(tree (\d+): ([+-]\d+)\); S' may have (\d+) \(Rules (\d+)\); S' \+ N' may have (\d+) with III at the tree \(the best multiset has (\d+)\)", l)
    if m: C.append('| %s | %s | %s (%s) | %s | %s | %s; %s |' % m.groups())
assert len(C) == 13
# table E: (16,4,4) by list
E = ['| list of B at 5 | S′ outside N′ at the multiples of 5^i, by hand (where) | sum with 36·2226, 768 and N24\'s number | against 501954 | with 36·2208 |', '|---|---|---|---|---|']
for l in lines:
    m = re.match(r"   (\([\d,]+\)): (\d+) \((.*)\); sum (\d+) \(([+-]\d+)\); with 36\*2208: (\d+) \(([+-]\d+)\)", l)
    if m: E.append('| %s | %s (%s) | %s | %s | %s (%s) |' % m.groups())
assert len(E) == 15
tabs = {'@@TABLEB@@': '\n'.join(B), '@@TABLEC@@': '\n'.join(C), '@@TABLEE@@': '\n'.join(E), '@@NOW@@': time.strftime('%H:%M', time.gmtime())}
if len(sys.argv) > 1 and sys.argv[1] == 'show':
    for k, v in tabs.items(): print(k); print(v[:1500])
    sys.exit()
src = open('plan24-third.src.md').read()
for k, v in tabs.items():
    assert src.count(k) == 1, k
    src = src.replace(k, v)
assert '@@' not in src
open('/home/agent3/lean/lift-check/even/round24e/plan24-third.md', 'w').write(src)
print('written: %d characters' % len(src))
