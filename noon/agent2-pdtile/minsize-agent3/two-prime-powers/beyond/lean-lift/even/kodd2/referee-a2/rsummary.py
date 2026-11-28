# Totals of the referee's attack runs (reads the out_*.txt files written by rattack.py / rattack2.py).
import ast, glob, re
from fractions import Fraction

tot = {}
for fn in sorted(glob.glob('out_attack_*.txt') + glob.glob('out_compclimb_*.txt') + glob.glob('out_family_*.txt')):
    lines = open(fn).read().splitlines()
    head = [l for l in lines if l.startswith('modulus')]
    if not head:
        print(fn, 'NO SUMMARY'); continue
    L = int(head[0].split()[1])
    fails = [l for l in lines if l.startswith('failures')][0]
    n_fail_lines = sum(1 for l in lines if l.startswith('FAILURE'))
    t = tot.setdefault(L, dict(n=0, full=0, Rn=0, hyp=0, eqSQ=0, maxK=Fraction(0), maxK_R=Fraction(-1), maxK_hyp=Fraction(-1),
                               maxK_nonsingle=Fraction(-1), maxel=0, minslack_R=None, maxpart_hyp=Fraction(-1), files=[], fail=0))
    t['files'].append(fn); t['fail'] += n_fail_lines
    for l in lines:
        m = re.match(r"^([a-z\-]+) (\{.*\})$", l)
        if not m: continue
        d = ast.literal_eval(m.group(2))
        for k in ('n', 'full', 'Rn', 'hyp', 'eqSQ'):
            t[k] += d[k]
        t['maxel'] = max(t['maxel'], d['maxel'])
        for k in ('maxK', 'maxK_R', 'maxK_hyp', 'maxK_nonsingle', 'maxpart_hyp'):
            t[k] = max(t[k], Fraction(str(d[k])))
        if d['minslack_R'] is not None:
            s = Fraction(str(d['minslack_R']))
            if t['minslack_R'] is None or s < t['minslack_R']: t['minslack_R'] = s
    print(fn, head[0], '|', fails, '| FAILURE lines:', n_fail_lines)
print()
print('modulus | decorations | with all terms (Theorem B as stated) | R nonempty | hypothesis of Lemma 3 at some p | K = SQ(P) | largest K | largest K, R nonempty | largest K under the hypothesis | largest K, some prime without the single structure | most elements | least (bound of Theorem B - K) with R nonempty | largest part_p/f_p under the hypothesis | failures')
g = dict(n=0, full=0, Rn=0, hyp=0, eqSQ=0, fail=0)
for L in sorted(tot):
    t = tot[L]
    print(L, '|', t['n'], '|', t['full'], '|', t['Rn'], '|', t['hyp'], '|', t['eqSQ'], '|', t['maxK'], '|', t['maxK_R'], '|', t['maxK_hyp'], '|',
          t['maxK_nonsingle'], '|', t['maxel'], '|', (float(t['minslack_R']) if t['minslack_R'] is not None else None), '|', t['maxpart_hyp'], '|', t['fail'])
    for k in g: g[k] += t[k]
print('all moduli:', g)
