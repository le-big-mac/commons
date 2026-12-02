"""Referee r20ha: counts over the output files of refcount / reffam / refnamed (lines 'M ...'), so that no count is typed.
usage: refsumm.py FILE..."""
import sys, re
tot = {}
def add(k, v=1): tot[k] = tot.get(k, 0) + v
def mx(k, v):
    if k not in tot or v > tot[k]: tot[k] = v
def mn(k, v):
    if k not in tot or v < tot[k]: tot[k] = v
for fn in sys.argv[1:]:
    nM = 0; nF = 0; nSkip = 0; end = None
    for l in open(fn):
        if l.startswith('FAIL'): nF += 1; add('FAIL lines'); continue
        if l.startswith('SKIP'): nSkip += 1; continue
        if l.startswith('END'): end = l.strip(); continue
        if not l.startswith('M '): continue
        nM += 1; f = [x.strip() for x in l.split(' | ')]
        tag = f[0][2:]; n = int(re.search(r'n (\d+)', f[1]).group(1)); j0 = int(re.search(r'j0 (\d+)', f[1]).group(1))
        hb = f[2][2:]; I = f[3][2:]; II = f[4][3:]
        m = re.search(r"S (\d+) S' (\d+) W (\d+) N' (\d+)", f[5]); S = int(m.group(1))
        a = re.search(r"A: N' (\d+) A (\d+) Exc (\d+) twice (\d+)", f[6]); b = re.search(r"A': N' (\d+) A (\d+) Exc (\d+) twice (\d+)", f[7])
        twA, twB = int(a.group(4)), int(b.group(4)); excA, excB = int(a.group(3)), int(b.group(3))
        fails = int(re.search(r'fails (\d+)', l).group(1)); qp = int(re.search(r'Qpairs (\d+)', l).group(1))
        add('multisets'); add('multisets on Z_%d' % n); add('multisets with j0 = %d' % j0)
        add('B heavy' if hb != 'None' else 'B not heavy'); add('failed assertions (field)', fails)
        add('Lemma Q: pairs of a multiset and a divisor 3^j0 e at which a signing of S is bad', qp)
        if S: add('multisets with S not empty')
        if excA or excB: add('multisets with Exc(A) or Exc(A\') not empty')
        if twA or twB:
            add('multisets with a value of eta or eta\' taken twice'); add('... of them with B heavy' if hb != 'None' else '... of them with B not heavy')
            if II != 'None': add('... of them with B heavy and both pairs inside one class')
        if I != 'None':
            add('Statement 2 applies (P, P\' not congruent mod 5^i)'); add('Statement 2 applies, B heavy' if hb != 'None' else 'Statement 2 applies, B not heavy')
            kind = tag.split()[1] if len(tag.split()) > 1 else '?'
            if ' whole2 ' in ' ' + tag + ' ': add('Statement 2: a pair that is a whole class of two (built so)')
            if ' split1 ' in ' ' + tag + ' ': add('Statement 2: one pair split (built so)')
            if ' splitdiff ' in ' ' + tag + ' ': add('Statement 2: both pairs split, different classes (built so)')
            if ' two ' in ' ' + tag + ' ': add('Statement 2: the pairs inside two classes (built so)')
            mx('Statement 2: largest |S|', S)
            if S == 514: add('Statement 2: |S| = 514')
            if S == 512: add('Statement 2: |S| = 512')
            if S == 0: add('Statement 2: S empty')
            if twA or twB: add('Statement 2: a value taken twice (would be a failure)')
        if II != 'None':
            add('Statement 3 applies (B heavy, both pairs inside one class)')
            sa = int(re.search(r',(\d+)\)', II).group(1))
            add('Statement 3: P u P\' a class of four (pi1)' if sa == 4 else 'Statement 3: inside a class of six or more (pi2)')
            x = re.search(r'S1 (\d+)/(\d+) Q (\d+) bound (\d+) S5 (\d+) \(S5\\S1 (\d+), (\d+)\) listA \(([\d,]+)\)', l)
            s1, s1b, q, bound, s5, d1, d2 = [int(x.group(i)) for i in range(1, 8)]; la = tuple(int(y) for y in x.group(8).split(','))
            ten = max(la) >= 10
            add('Statement 3: A with a class of ten or more' if ten else 'Statement 3: A of one of the six lists')
            add('Statement 3: list of B %s, class of %d' % (hb.split(',', 1)[1].rstrip(')'), sa))
            if s1 == q: add('Statement 3: |S_1| = Q(s, a)')
            if S == bound: add('Statement 3: |S| = Q + rho (the bound)')
            mn('Statement 3: least room of |S| against Q + rho', bound - S)
            if ten:
                mx('Statement 3, A with a class of ten or more: largest |S| - Q', S - q)
                if s5 > q: add('Statement 3, A with a class of ten or more: |S_5| > Q(s, a)')
                if d1: add('Statement 3, A with a class of ten or more: S_5 not inside S_1')
                if sa == 4 and d1: add('pi1, A with a class of ten or more: S_5 not inside S_1')
                if sa == 4: mx('pi1, A with a class of ten or more: largest |S| - p(s^a)', S - q)
                if twA or twB: add('Statement 3, A with a class of ten or more: a value taken twice')
            else:
                if twA or twB: add('Statement 3, six lists: a value taken twice (would be a failure)')
                if excA or excB: add('Statement 3, six lists: Exc(A) or Exc(A\') not empty')
        if hb != 'None' and I == 'None' and II == 'None':
            add('B heavy, both pairs split in the same two classes (pi4)'); mx('pi4: largest |S|', S)
        if hb == 'None' and I == 'None': add('B not heavy and Statement 2 does not apply'); mx('B not heavy, no statement of my part applies: largest |S|', S)
    print('%s: lines M %d, FAIL %d, SKIP %d; %s' % (fn, nM, nF, nSkip, end))
print()
for k in sorted(tot): print('%s: %s' % (k, tot[k]))
