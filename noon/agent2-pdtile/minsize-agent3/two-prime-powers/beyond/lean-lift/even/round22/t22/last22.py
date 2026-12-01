"""T22: the last replacements after the second looks, made in result.md itself.  Every Old (the blocks of last22.txt:
the referees' replacements; of last22b.txt: the account of the readings) must stand exactly once; last22c.txt is added at
the end of part 8.  usage: last22.py HH:MM (the time by command, for the last sentence of part 0)"""
import sys
t = sys.argv[1]; assert len(t) == 5 and t[2] == ':'
txt = open('result.md', encoding='utf-8').read(); n0 = len(txt); done = 0
for fn in ('last22.txt', 'last22b.txt'):
    for blk in open(fn, encoding='utf-8').read().rstrip('\n').split('\n=====\n'):
        old, new = blk.split('\n-----\n'); new = new.replace('LAST-TIME', t)
        c = txt.count(old); assert c == 1, (fn, c, old[:70])
        txt = txt.replace(old, new); done += 1
add = open('last22c.txt', encoding='utf-8').read()
assert txt.endswith('\n') and 'LAST-TIME' not in txt
txt = txt + add
open('result.md', 'w', encoding='utf-8').write(txt)
print('%d places replaced, each Old found exactly once; %d characters before, %d after' % (done, n0, len(txt)))
