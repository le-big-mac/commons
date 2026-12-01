"""Role T23: puts the text together (text/0.md, 1.md, 2a.md, 2b.md, 2c.md, 3.md, 4567.md) and fills the places @@NAME@@
with lines of the programs' output files.  Writes result.md.  Fails if a place is left or an output file is missing."""
import re, sys
def lines(f): return open(f).read().rstrip('\n').split('\n')
def last(f, k=1): return '\n'.join(lines(f)[-k:])
def zq():
    out = []; L = lines('zq23.out'); i = 0
    while i < len(L):
        if L[i].startswith('q = '):
            out.append(L[i]); seen = []; j = i + 1
            while j < len(L) and not L[j].startswith('q = '):
                s = L[j]
                m = re.match(r'   (\d+) = ', s)
                if m:
                    if m.group(1) not in seen:
                        seen.append(m.group(1))
                        if len(seen) <= 2: out.append(s)
                elif s.startswith('   without'):
                    out.append(s.split("', '")[0] + "'")
                j += 1
            i = j
        else: i += 1
    return '\n'.join(out)
def pick(f, starts): 
    out = []
    for s in starts:
        hit = [l for l in lines(f) if l.startswith(s)]
        assert len(hit) == 1, (f, s, len(hit)); out.append(hit[0])
    return '\n'.join(out)
T = {
 'ZQ23': zq(),
 'TOP23': last('top23.out', 2),
 'FURTHER': pick('tab23.out', ['level of 7, the further level', '   the patterns on K']),
 'TAB23A': pick('tab23.out', ['twenty-three, pure powers of 5', 'twenty-three, level of 7, from the top', 'level of 7, the full groups without a single element, first level alone', 'level of 7, without a single element, both levels together', 'twenty-three, level of 11', '   level of 11 without', 'twenty-three, level of 13', 'twenty-three, level of 17', 'twenty-three, level of 19', 'twenty-three, level of 23', 'largest and second', 'N23 =', '3-split (21,1,1), not heavy at 5', '3-split (21,1,1), heavy at 5, not at 7']),
 'TAB22': '\n'.join(lines('tab22.out')),
 'ROWS': pick('tab23.out', ['(23): ']) + '\n\n(' + pick('tab23.out', ['number of 3-splits']) + ')',
 'TIME23': lines('time23.out')[0],
 'NAMED23': '\n'.join(lines('named23.out')),
 'T_RANDOM': 'random, seed 11: ' + last('test-m23-random-11.out'),
 'T_LOOSE': 'loose, seed 4: ' + last('test-m23-loose-4.out'),
 'T_SPECIAL': 'special, seed 2: ' + last('test-m23-special-2.out'),
 'T_SPECIAL_TRIAL': 'special, a first short run, seed 1: ' + last('test-m23-special-trial.out'),
 'T_TOP': last('test-top23-7.out'),
 'T_BYMOD': last('bymod23.out'),
 'T_C23': last('test-c23-21.out', 3),
 'T_C23B': last('test-c23b-31.out', 3),
 'T_LOOK': lines('look23-3.out')[0],
 'ZQ23B': '\n'.join(l for l in lines('zq23b.out') if l.startswith('q = ')),
 'T_DEEP': 'deep, seed 6: ' + last('test-m23-deep-6.out'),
 'T_LOW': '\n'.join(lines('lower22.out')),
 'T_AFTER': '\n'.join(lines('after23.out')),
 'T_ADD': '\n'.join(lab + last(f) for lab, f in (('', 'test-add23-lev7.out'), ('first version: ', 'test-add23-one7.out'), ('second version: ', 'test-add23-one7b.out'), ('', 'test-add23-d.out'), ('', 'test-add23-d2.out'), ('', 'test-add23-e3.out'), ('', 'test-add23-pi.out'), ('', 'test-add23-x.out'), ('', 'test-add23-s0.out'))),
 'T_LOW2': '\n'.join(lines('lower22b.out')),
 'T_X3': '\n'.join(lines('x3-23.out')),
 'T_CHK': '\n'.join(lines('chk-numbers.out')),
 'TIMES': open('times.txt').read().strip(),
}
for f in ('zq23.err', 'top23.err', 'tab23.err', 'tab22.err', 'time23.err', 'named23.err', 'test-m23-random-11.err', 'test-m23-loose-4.err', 'test-m23-special-2.err', 'test-top23-7.err', 'bymod23.err', 'test-c23-21.err', 'test-c23b-31.err', 'look23-3.err', 'chk-numbers.err', 'zq23b.err', 'test-m23-deep-6.err', 'lower22.err', 'after23.err', 'lower22b.err', 'x3-23.err', 'test-add23-lev7.err', 'test-add23-one7.err', 'test-add23-one7b.err', 'test-add23-d.err', 'test-add23-d2.err', 'test-add23-e3.err', 'test-add23-pi.err', 'test-add23-x.err', 'test-add23-s0.err'):
    assert open(f).read().strip() == '', ('error output in', f)
for k in ('T_RANDOM', 'T_LOOSE', 'T_SPECIAL', 'T_TOP', 'T_BYMOD'): assert 'DONE' in T[k], k
assert 'DONE' in T['T_C23'] and 'DONE' in T['T_C23B'] and 'DONE' in T['T_DEEP']
# the counts that the text states in words
assert '16522' in T['TOP23'] and T['T_LOOK'].startswith('counts: 46 (starts included); of multisets outside the setting M: 25, their largest count 894866;') and 'DONE: 32 moduli' in T['T_BYMOD'] and 'number of 3-splits: 56' in T['ROWS'] and '1280' in T['FURTHER'] and 'nonzero bound: 9;' in T['FURTHER']
text = ''.join(open('text/%s.md' % p).read() for p in ('0', '1', '1add', '2a', '2b', '2c', '2d', '3', '3b', '4567', '8'))
def sub(m):
    return T[m.group(1)]
text2 = re.sub(r'@@([A-Z0-9_]+)@@', sub, text)
assert '@@' not in text2
assert T['T_ADD'].count('DONE') == 9 and 'all assertions hold' in T['T_AFTER'] and '8206' in T['T_LOW2']
open('result.md', 'w').write(text2)
print('result.md written: %d characters, %d lines' % (len(text2), text2.count('\n') + 1))
