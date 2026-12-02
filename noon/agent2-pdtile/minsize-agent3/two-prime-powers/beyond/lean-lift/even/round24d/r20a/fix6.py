s = open('mkpart3b.py', encoding='utf-8').read()
a = "outputs `r2-fam-a.txt.out` to `r2-fam-h.txt.out`, one line a multiset"
assert s.count(a) == 1; s = s.replace(a, "outputs `r2-fam-a.txt.out` to `r2-fam-i.txt.out`, one line a multiset")
i0 = s.index("fi = [r for r in rows if r['fam'] == 'I']"); i1 = s.index("al = [r for r in lst if r.get('case') == 'alpha']")
new = '''fi = [r for r in rows if r['fam'] == 'I']
if fi:
    pairs = sorted(set([(r['AA'], r['V22A'][1]) for r in fi if 'V22A' in r and r['V22A'][1] > 0] + [(r['AAb'], r['V22Ab'][1]) for r in fi if 'V22Ab' in r and r['V22Ab'][1] > 0]), reverse=True)
    P('**Family I** (forty-five of referee r20aa\\'s multisets, on Z_5775 and Z_17325, recounted): %d multisets, by case %s; |S| in %s, |S_5| in %s. Where A or A′ has a list of Lemma V22 and signings of N′ outside A(·), the pairs (|A(·)|, number of those signings) met are: %s. So signings of N′(A) outside A(A) stand beside a full A(A): the like of R18a\\'s Remark V20′ fails one size up, as the referee says.' % (
        len(fi), ', '.join('%s: %d' % (NAME.get(c, str(c)), sum(1 for r in fi if r.get('case') == c)) for c in ('alpha', 'beta', "beta'", 'gamma', 'delta', 'delta=') if any(r.get('case') == c for r in fi)), rng(r['S'] for r in fi), rng(r.get('S5', 0) for r in fi), ', '.join(str(p) for p in pairs)))
    P('')
'''
s = s[:i0] + new + s[i1:]
open('mkpart3b.py', 'w', encoding='utf-8').write(s)
t = open('part3a.md', encoding='utf-8').read()
a = "(outputs `r2-fam-a.txt.out` to `r2-fam-h.txt.out`, `r2-rec.txt.out`)"
assert t.count(a) == 1; t = t.replace(a, "(outputs `r2-fam-a.txt.out` to `r2-fam-i.txt.out`, `r2-rec.txt.out`)")
open('part3a.md', 'w', encoding='utf-8').write(t)
print('RESULT: fixed')
