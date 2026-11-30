"""agent3, 30 November 2026.  Facts for section 37, gathered by program from the three final texts on twenty-one elements,
the referees' reports and my own outputs: sizes and hashes, numbers of numbered changes and of required and offered
replacements, the counts of my even-modulus programs.   usage: facts37.py   (prints; writes facts37.json)"""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round20/mine'))
from pairs2 import read_pairs
from fractions import Fraction as Fr
E = os.path.expanduser('~/lean/lift-check/even/'); R = E + 'round21/'
TEXTS = ['t21', 'k21', 'o21']
REFS = {'t21': ['t21a', 't21b', 't21c'], 'k21': ['k21'], 'o21': ['o21']}
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def words(p): return len(open(p, encoding='utf-8').read().split())
F = {}
for k in TEXTS:
    d = R + k + '/'
    F[k] = {'final': sha(d + 'result.final.md'), 'final_words': words(d + 'result.final.md'), 'returned': sha(d + 'result.as-returned.md'), 'returned_words': words(d + 'result.as-returned.md'),
            'second': sha(d + 'result.as-at-second-look.md'), 'second_words': words(d + 'result.as-at-second-look.md')}
    assert open(d + 'result.final.sha256').read().split()[0] == F[k]['final'], k
    print('%-4s final %s %6d words; as returned %s %6d; as at second look %s %6d' % (k, F[k]['final'][:16], F[k]['final_words'], F[k]['returned'][:16], F[k]['returned_words'], F[k]['second'][:16], F[k]['second_words']))
def nchanges(k):
    t = open(R + 'report-referee-%s.md' % k, encoding='utf-8').read(); i = t.find('## Report (the referee)'); t = t[i:]
    heads = re.findall(r'(?m)^#+ [^\n]*$', t)
    m = re.search(r'(?m)^#+ (?:\d+\. )?(?:\(\d+\) )?[^\n]*[Rr]equired changes[^\n]*\n(.*?)(?=^#+ )', t, re.S)
    if not m: return None, heads
    return len(re.findall(r'(?m)^(?:\*\*\d+\. |\d+\. \*\*|\*\*\d+\.\*\* |\d+\. )', m.group(1))), heads
F['refs'] = {}
for k, rr in REFS.items():
    for r in rr:
        c, heads = nchanges(r); looks = [x for x in ('-2', '-3') if os.path.exists(R + 'report-referee-%s%s.md' % (r, x))]
        req = {x: sum(1 for p in read_pairs(R + 'report-referee-%s%s.md' % (r, x)) if p[1] == 'REQUIRED') for x in looks}
        off = {x: sum(1 for p in read_pairs(R + 'report-referee-%s%s.md' % (r, x)) if p[1] == 'OFFERED') for x in looks}
        F['refs'][r] = {'changes': c, 'required': req, 'offered': off, 'report_words': words(R + 'report-referee-%s.md' % r)}
        print('%-5s numbered changes at the first look: %s; required at later looks: %s; offered: %s' % (r, c, req, off))
        if c is None: print('      headings:', heads[:14])
# my own outputs on even moduli
core = open(R + 'mine/even_core21.out', encoding='utf-8').read()
types = re.findall(r'(?m)^type \(Y in S7: (\d), Z in S7: (\d)\): the core has (\d+) signings; least overlap with its twist over the patterns that are not constant: (\d+)', core)
assert len(types) == 21 and all(t[2] == '248436' for t in types); least = min(int(t[3]) for t in types); assert ('the least over all types: %d;' % least) in core
look = open(R + 'mine/look21.out', encoding='utf-8').read(); m = re.search(r'least overlap of the bad set with a twist of itself, over the parity patterns other than the two constant ones: (\d+) .*? a lift to Z_(\d+) by it would have (\d+)', look)
c4 = open(R + 'mine/count21_4.out', encoding='utf-8').read(); ms4 = re.search(r'the multiset on Z_19399380: (\[[0-9, ]+\])', c4).group(1)
assert 'modulo L = 4849845: 248462 bad signings of 2097152' in c4 and 'modulo 2L = 9699690: 471184 bad signings of 2097152' in c4 and 'on Z_4L = Z_19399380: 496924 bad signings of 2097152' in c4 and c4.count('EQUAL') == 3
F['even'] = {'types': len(types), 'core': 248436, 'least_overlap': least, 'look_overlap': int(m.group(1)), 'look_mod': int(m.group(2)), 'look_count': int(m.group(3)), 'lift4': ms4}
print('even moduli: %d types, core 248436, least overlap %d; the brief\'s multiset: least overlap %s, lift to Z_%s has %s; on Z_19399380: %s' % (len(types), least, m.group(1), m.group(2), m.group(3), ms4))
assert 2 * 248462 == 496924 and 496924 - least == 496908 and 2 * 248460 == 496920 and 496924 - int(m.group(1)) == int(m.group(3)) and 2 * 4849845 == int(m.group(2)) and 4 * 4849845 == 19399380 and 3 * 5 * 7 * 11 * 13 * 17 * 19 == 4849845
assert Fr(248462, 2097152) == Fr(124231, 1048576) and 1 - 2 * Fr(124231, 1048576) == Fr(400057, 524288) and 2 ** 21 == 2097152
assert 184756 + 48620 + 12870 + 924 + 924 + 70 + 252 + 20 + 20 + 6 == 248462 and 248462 - 26 == 248436 and 248462 - 245760 == 2702
assert Fr(108221, 524288) * 2097152 == 432884
# after the reading: the reader's multiset with 496908 counted by my own test, and the reader's count for the family with j = 1 redone
c2 = open(R + 'mine/count21_2-reader.out', encoding='utf-8').read()
assert 'modulo L = 4849845: 248462 bad signings of 2097152' in c2 and 'on Z_2L = Z_9699690: 496908 bad signings of 2097152' in c2 and c2.count('EQUAL') == 2
ca = open(R + 'mine/even_core21a.out', encoding='utf-8').read()
assert 'types: 29; the least over all types: 52; so a lift of a multiset of this family to twice an odd modulus has at most 2*248460 - 52 = 496868 bad signings' in ca
assert 2 * 248460 - 16 == 496904 and 2 * 248458 == 496916 and 496924 - 16 == 496908
F['even'].update({'reader_lift': 496908, 'family_a_types': 29, 'family_a_least': 52})
print('after the reading: 496908 by my test (count21_2-reader.out); 29 types with j = 1, least overlap 52 (even_core21a.out)')
json.dump(F, open('facts37.json', 'w'), indent=1); print('written facts37.json')
