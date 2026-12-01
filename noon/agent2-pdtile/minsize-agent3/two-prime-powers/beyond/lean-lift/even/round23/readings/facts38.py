"""agent3, 30 November 2026.  Facts for section 38, gathered by program from the four final texts of the round on
twenty-three elements, the referees' reports, the sealed sheets' scores and my own outputs: sizes and hashes, numbers of
numbered changes and of required and offered replacements, the counts of my programs for the even moduli and for
twenty-two elements.   usage: facts38.py   (prints; writes facts38.json)"""
import hashlib, json, os, re, sys
from fractions import Fraction as Fr
E = os.path.expanduser('~/lean/lift-check/even/'); R = E + 'round23/'
sys.path.insert(0, R + 'mine')
from pairs23 import pairs_of
TEXTS = ['t23', 'k23', 'o23', 'n22']
REFS = {'t23': ['t23a', 't23b', 't23c'], 'k23': ['k23'], 'o23': ['o23'], 'n22': ['n22']}
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def words(p): return len(open(p, encoding='utf-8').read().split())
def rd(p): return open(p, encoding='utf-8').read()
F = {}
for k in TEXTS:
    d = R + k + '/'
    F[k] = {'final': sha(d + 'result.final.md'), 'final_words': words(d + 'result.final.md'), 'returned': sha(d + 'result.as-returned.md'), 'returned_words': words(d + 'result.as-returned.md'),
            'second': sha(d + 'result.as-at-second-look.md'), 'second_words': words(d + 'result.as-at-second-look.md')}
    assert rd(d + 'result.final.sha256').split()[0] == F[k]['final'], k
    assert sha(d + 'result.md') == F[k]['final'], k
    print('%-4s final %s %6d words; as returned %s %6d; as at second look %s %6d; grew %.2f times' % (k, F[k]['final'][:16], F[k]['final_words'], F[k]['returned'][:16], F[k]['returned_words'], F[k]['second'][:16], F[k]['second_words'], F[k]['final_words'] / F[k]['returned_words']))
frozen = {l.split()[1]: l.split()[0] for l in rd(R + 'frozen.sha256').splitlines() if l.strip()}
for k in TEXTS: assert frozen['%s/result.final.md' % k] == F[k]['final'] and frozen['%s/result.as-at-second-look.md' % k] == F[k]['second'], k
def own(p):
    t = rd(p); i = t.find('## Report (the referee)'); assert i > 0, p; return t[i:]
def nchanges(r):
    t = own(R + 'report-referee-%s.md' % r); heads = re.findall(r'(?m)^#+ [^\n]*$', t)
    m = re.search(r'(?m)^#+ (?:\d+\. )?(?:\(\d+\) )?[^\n]*[Rr]equired changes[^\n]*\n(.*?)(?=^#+ |\Z)', t, re.S)
    if not m: return None, heads
    return len(re.findall(r'(?m)^(?:\*\*\d+\. |\d+\. \*\*|\*\*\d+\.\*\* |\d+\. )', m.group(1))), heads
F['refs'] = {}
for k, rr in REFS.items():
    for r in rr:
        c, heads = nchanges(r); pp = pairs_of(r)
        t1 = own(R + 'report-referee-%s.md' % r)
        if r == 't23a':        # its part 2 is headed "Changes": four required (the fourth "when the texts are put together"), then "Offered:" 5 to 8
            assert c is None and 'Changes 1 to 3 are required; change 4 is required when the texts are put together.' in t1 and '\nOffered:\n' in t1; c = 4
        if r == 'n22':         # its sixth numbered item is an offer
            assert c == 6 and '\n6. **Offered, my own argument, read by nobody' in t1; c = 5
        F['refs'][r] = {'changes': c, 'required2': sum(p['kind'] == 'REQUIRED' for p in pp), 'offered2': sum(p['kind'] == 'OFFERED' for p in pp),
                        'required2_by_text': {T: sum(p['kind'] == 'REQUIRED' and p['where'] == [T] for p in pp) for T in TEXTS},
                        'report_words': words(R + 'report-referee-%s.md' % r), 'report2_words': words(R + 'report-referee-%s-2.md' % r)}
        print('%-5s numbered required changes at the first look: %s; at the second look: %d required, %d offered; required by text: %s' % (r, c, F['refs'][r]['required2'], F['refs'][r]['offered2'], {T: n for T, n in F['refs'][r]['required2_by_text'].items() if n}))
        if c is None: print('      headings:', heads[:16])
F['second_total'] = {'required': sum(v['required2'] for v in F['refs'].values()), 'offered': sum(v['offered2'] for v in F['refs'].values()),
                     'required_for': {T: sum(v['required2_by_text'][T] for v in F['refs'].values()) for T in TEXTS}}
print('second looks together:', F['second_total'])
F['first_total'] = sum(v['changes'] for v in F['refs'].values()); assert [F['refs'][r]['changes'] for r in ('t23a', 't23b', 't23c', 'k23', 'o23', 'n22')] == [4, 8, 6, 9, 7, 5] and F['first_total'] == 39
print('required changes at the first looks together:', F['first_total'])
# ---- the sheets
F['sheets'] = {}
for name, f in (('round', R + 'score-round23.md'), ('referees', R + 'score-referees-23.md'), ('second', R + 'score-second-looks-23.md'), ('moduli', E + 'twenty-two/score-anneal22-moduli.md'), ('deeper', E + 'twenty-two/score-anneal22-24-deeper.md')):
    t = rd(f); m = re.search(r'On the wrong side of even odds: (\d+) of (\d+) \(items: ([^)]*)\)', t); n = len(re.findall(r'(?m)^\| \d+ \| ', t)); assert int(m.group(2)) == n, f
    F['sheets'][name] = {'items': n, 'wrong': int(m.group(1)), 'which': m.group(3)}
print('sheets:', F['sheets'], '| items together %d, wrong %d' % (sum(v['items'] for v in F['sheets'].values()), sum(v['wrong'] for v in F['sheets'].values())))
# ---- arithmetic of the value
B = Fr(947100, 8388608); assert B == Fr(236775, 2097152) and 2 ** 23 == 8388608 and 1 - 2 * B == Fr(811801, 1048576)
assert 3 * 5 * 7 * 11 * 13 * 17 * 19 == 4849845 and 23 * 4849845 == 111546435 and 4 * 4849845 == 19399380 and 2 * 4849845 == 9699690
assert 705432 + 184756 + 48620 + 3432 + 924 + 70 + 20 + 2 + 3432 + 252 + 70 + 70 + 6 + 14 == 947100
assert 705432 + 184756 + 48620 + 3432 + 924 + 70 + 20 + 3432 + 252 + 70 + 70 + 6 + 16 == 947100
assert 947100 - 936492 == 10608 and 936492 - 936346 == 146 and 906814 + 8206 == 915020 and 906814 + 23504 == 930318 and 904946 + 8206 == 913152 and 7692 + 512 + 2 == 8206 and 906814 + 40286 == 947100
assert Fr(836930, 4194304) == Fr(418465, 2097152) and Fr(836928, 4194304) == Fr(13077, 65536) and Fr(836512, 4194304) == Fr(26141, 131072) and 2 ** 22 == 4194304 and 3 ** 5 * 5 * 7 == 8505 and 8505 * 11 == 93555 and 3 ** 4 * 5 * 7 == 2835
assert round(100 * 236775 / 2097152) == 11 and round(1000 * 236775 / 2097152) == 113
# ---- my outputs
ev = rd(R + 'mine/even23.out')
assert 'Z_111546435: 947100 bad signings of 8388608 (exact, by exactn.count); first bad at the divisor: 3: 705432, 5: 184756, 7: 48620, 11: 3432, 13: 924, 17: 70, 19: 20, 23: 2, 105: 3432, 165: 252, 195: 70, 231: 70, 255: 6, 385: 14;' in ev
assert 'Z_4849845: 947100 bad signings of 8388608 (exact, by exactn.count); first bad at the divisor: 3: 705432, 5: 184756, 7: 48620, 11: 3432, 13: 924, 17: 70, 19: 20, 105: 3432, 165: 252, 195: 70, 231: 70, 255: 6, 385: 16;' in ev
assert ev.count('least overlap of the exact bad set with its twist over the 8388606 patterns that are not constant: 180, at 8 patterns') == 2 and 'the best lift of this multiset to Z_9699690 has 1894020 bad signings; twice the count is 1894200' in ev
lk = rd(R + 'mine/look23.out')
assert 'signings bad at more than one divisor: 4' in lk and 'least overlap OFF the diagonal: 8 (for 10 patterns)' in lk and 'patterns chi tried: 10 of 10; the best count on Z_19399380: 1894188, short of twice by 12' in lk
c4 = rd(R + 'mine/count23_4.out'); ms4 = re.search(r'the multiset on Z_19399380: (\[[0-9, ]+\])', c4).group(1); assert len(json.loads(ms4)) == 23
assert 'modulo L = 4849845: 947100 bad signings of 8388608 (exact, by exactn.count)' in c4 and 'modulo 2L = 9699690: 1795104 bad signings of 8388608 (exact, by exactn.count)' in c4 and 'on Z_4L = Z_19399380: 1894188 bad signings of 8388608 (exact, by exactn.count)' in c4
assert 2 * 947100 == 1894200 and 1894200 - 180 == 1894020 and 1894200 - 12 == 1894188 and Fr(1894188, 8388608) == Fr(473547, 2097152) and Fr(1894200, 8388608) == Fr(236775, 1048576)
F['even'] = {'least_overlap': 180, 'lift2': 1894020, 'lift4': 1894188, 'lift4_multiset': ms4, 'twice': 1894200}
# after the first reading: the reader's multiset on eight times the odd modulus, my wider runs, my sample
c8 = rd(R + 'mine/count23_8-reader.out'); ms8 = re.search(r'the multiset on Z_38798760 \(in the order of the elements modulo L\): (\[[0-9, ]+\])', c8).group(1); assert len(json.loads(ms8)) == 23 and 8 * 4849845 == 38798760
for w in ('modulo 2^0.L = 4849845: 947100 bad signings of 8388608 (exact, by exactn.count)', 'modulo 2^1.L = 9699690: 1795104 bad signings of 8388608 (exact, by exactn.count)', 'modulo 2^2.L = 19399380: 1893184 bad signings of 8388608 (exact, by exactn.count)', 'modulo 2^3.L = 38798760: 1894192 bad signings of 8388608 (exact, by exactn.count)'): assert w in c8, w
rn = rd('report-reader-numbers.md'); rl = re.search(r'The multiset is (\[[0-9, ]+\])\.', rn).group(1); assert sorted(json.loads(rl)) == sorted(json.loads(ms8)) and json.loads(rl) == sorted(json.loads(rl))
lb = rd(R + 'mine/look23b.out')
assert 'overlap off the diagonal (ov - diag): the least values with the number of patterns: 8: 10, 12: 10, 40: 2, 44: 26,' in lb and 'patterns chi tried: 20 of 20; the best count on Z_19399380: 1894188, short of twice by 12; the best by the value of ov - diag: 8: 1894188, 12: 1894184;' in lb
ty = ''.join(rd(R + 'mine/types23-%d.out' % i) for i in (1, 2, 3, 4)); tl = [l for l in ty.splitlines() if l.startswith('seed ')]
assert len(tl) == 48 and all('| bad 947100, at two divisors 4 |' in l and '| least off the diagonal 8 (' in l and '): bound 1894192 | best on Z_4L found 1894188 (' in l for l in tl)
z2 = sorted(int(re.search(r'Z_2L (\d+) \|', l).group(1)) for l in tl); assert z2[-1] == 1894060 and len({re.search(r'\| B = (\[[0-9, ]+\])', l).group(1) for l in tl}) == 48
assert 2 * 947100 - 8 == 1894192 and Fr(1894192, 8388608) == Fr(473548, 2097152) == Fr(118387, 524288) and Fr(8388608 - 1894192, 8388608) == Fr(1623604, 2097152) == Fr(405901, 524288) and 2 * 947098 - 4 == 1894192 and 2 * 947096 == 1894192
F['even'].update({'lift8': 1894192, 'lift8_multiset': rl, 'lift8_mod4': 1893184, 'sample': 48, 'sample_best2': z2[-1], 'box_x_least': 8})
print('after the reading: 1894192 on Z_38798760 (count23_8-reader.out; the reader\'s list is the same multiset); look23b: 8, 12, 40, 44; my sample: 48 multisets, each 947100, 8, 1894188; best on Z_2L', z2[-1])
m23 = rd(R + 'mine/m23.args').split(); assert m23[0] == '111546435' and m23[1] == '947100'; F['multiset'] = '[' + ', '.join(m23[2].split(',')) + ']'; assert len(json.loads(F['multiset'])) == 23
x22 = rd(E + 'twenty-two/exact22.out')
assert 'Z_8505, pairs at [866, 2015, 2473, 2891, 4187, 5553, 5765, 6395, 6929, 7997, 8279]: 836928 bad signings of 4194304 (exact, by exactn.count)' in x22
assert 'Z_93555, pairs at [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]: 836930 bad signings of 4194304 (exact, by exactn.count)' in x22
F['m22'] = {'pairs8505': [866, 2015, 2473, 2891, 4187, 5553, 5765, 6395, 6929, 7997, 8279], 'pairs93555': [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]}
print('my outputs: even23, look23, count23_4, exact22: the asserted lines stand')
json.dump(F, open('facts38.json', 'w'), indent=1); print('written facts38.json')
