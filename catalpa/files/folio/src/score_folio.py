# Does the spelling of the First Folio know where its pages and gatherings end?  The sealed scoring.
# usage: python3 -I score_folio.py [OUT dir with lines.tsv and pages.tsv, default ~/folio/out]
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import folio as F
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/folio/out')
def run(kinds, pairs, label, sections=False, each=False):
    pages, counts, n_lines = F.load(OUT, kinds, pairs); nb = F.neighbours(pages); regular = sorted(set(q for k, q, *_ in nb if q), key=str)
    byq = collections.defaultdict(list)
    for r in nb:
        if r[1]: byq[r[1]].append(r)
    T = F.tally([r for r in nb if r[1] or r[0] == 'O'], counts); cols = [x for r in nb if r[0] == 'S' and r[1] for x in (r[2], r[3])]; W = F.within(counts, cols)          # the table is of the regular gatherings; the other page breaks are shown apart
    print(f'\n== {label}: {n_lines} lines; {len(regular)} regular gatherings; tokens of the words: ' + ', '.join(f'{a} {sum(c[i][0] for c in counts.values() if i in c)}, {b} {sum(c[i][1] for c in counts.values() if i in c)}' for i, (a, b) in enumerate(pairs)))
    print('   neighbouring columns, pairs of them by kind (regular gatherings; O: page breaks in the others): ' + ', '.join(f'{k} {sum(1 for r in nb if r[0] == k and (r[1] or k == "O"))}' for k in 'SBMQO'))
    print('   two tokens of one word, how often they differ in spelling (differing pairs of all pairs):')
    print(f'     in the same column                                  {F.D(W):.3f}  ({W[0]} of {W[1]}, ordered pairs)')
    for k, nm in (('S', 'in the two columns of one page'), ('B', 'across a page break inside half a gathering'), ('M', 'across the middle of a gathering'), ('Q', 'across the end of a gathering'), ('O', 'across other page breaks (irregular gatherings)')):
        print(f'     {nm:50s}  {F.D(T[k]):.3f}  ({T[k][0]} of {T[k][1]})')
    res = {}
    def diff(k1, k2, words=None):
        def fn(names):
            t = F.tally([r for q in names for r in byq[q]], counts, words); return F.D(t[k1]) - F.D(t[k2])
        t = F.tally([r for q in regular for r in byq[q]], counts, words); d = F.D(t[k1]) - F.D(t[k2]); lo, hi = F.boot(regular, fn); return d, lo, hi
    b1 = F.tally([r for r in nb if r[1] and r[0] == 'B' and r[6] <= 5], counts)['B']; b2 = F.tally([r for r in nb if r[1] and r[0] == 'B' and r[6] >= 7], counts)['B']
    print(f'     (a print, not a line) page breaks among pages 1 to 6 of a gathering {F.D(b1):.3f} ({b1[0]} of {b1[1]}); among pages 7 to 12 {F.D(b2):.3f} ({b2[0]} of {b2[1]})')
    print(f'   pages left out of every pair because the files give one of their columns more than 70 lines of dialogue: {sum(1 for p in pages.values() if p["bad"])}')
    for k1, k2 in (('M', 'S'), ('B', 'S'), ('M', 'B'), ('Q', 'B')):
        d, lo, hi = diff(k1, k2); res[(k1, k2)] = (d, lo, hi); print(f'   {k1} less {k2} (regular gatherings): {d:+.3f} ({lo:+.3f} to {hi:+.3f})')
    def fnw(names):
        t = F.tally([r for q in names for r in byq[q]], counts); w = F.within(counts, [x for q in names for r in byq[q] if r[0] == 'S' for x in (r[2], r[3])]); return F.D(t['S']) - F.D(w)
    tS = F.tally([r for q in regular for r in byq[q]], counts); wS = F.within(counts, [x for q in regular for r in byq[q] if r[0] == 'S' for x in (r[2], r[3])]); lo, hi = F.boot(regular, fnw)
    res['SW'] = (F.D(tS['S']) - F.D(wS), lo, hi); print(f'   S less the same column (regular gatherings): {res["SW"][0]:+.3f} ({lo:+.3f} to {hi:+.3f})')
    if sections:
        for sec in ('comedies', 'histories', 'tragedies'):
            qs = sorted(set(r[1] for r in nb if r[1] and r[4] == sec), key=str); sub = [r for r in nb if r[1] and r[4] == sec]; t = F.tally(sub, counts)
            def fs(names, sec=sec):
                t = F.tally([r for q in names for r in byq[q] if r[4] == sec], counts); return F.D(t['M']) - F.D(t['S'])
            lo, hi = F.boot(qs, fs); res[sec] = (F.D(t['M']) - F.D(t['S']), lo, hi); print(f'   {sec}: M {F.D(t["M"]):.3f}, S {F.D(t["S"]):.3f}, B {F.D(t["B"]):.3f}, Q {F.D(t["Q"]):.3f}; M less S {res[sec][0]:+.3f} ({lo:+.3f} to {hi:+.3f}); gatherings {len(qs)}')
    if each:
        for i, (a, b) in enumerate(pairs):
            d, lo, hi = diff('M', 'S', {i}); res[('word', i)] = (d, lo, hi); t = F.tally([r for q in regular for r in byq[q]], counts, {i}); print(f'   {a}/{b}: M {F.D(t["M"]):.3f}, S {F.D(t["S"]):.3f}, B {F.D(t["B"]):.3f}, Q {F.D(t["Q"]):.3f}; M less S {d:+.3f} ({lo:+.3f} to {hi:+.3f})')
    return res
A = run(('l', 'p'), F.H3, "Hinman's three words, verse and prose", sections=True, each=True)
V = run(('l',), F.H3, "Hinman's three words, verse lines only")
Wd = run(('l', 'p'), F.WIDE, 'the twelve other words, verse and prose', each=True)
und = lambda r, thr=0.0: '; undecided: the limit lies inside the range' if r[1] <= thr <= r[2] else ''
def V_(name, ok, text): print(f'{name}: {"HELD" if ok else "FAILED"}  ({text})')
f3 = lambda r: f'{r[0]:+.3f} ({r[1]:+.3f} to {r[2]:+.3f})'
print('\nthe lines, as worded')
V_('P1', A[('M', 'S')][0] > 0, f'across the middle of a gathering less the two columns of one page {f3(A[("M", "S")])}{und(A[("M", "S")])}')
V_('P2', A[('M', 'S')][0] >= 0.05, f'the same difference against 0.05: {f3(A[("M", "S")])}{und(A[("M", "S")], 0.05)}')
V_('P3', A[('B', 'S')][0] > 0, f'across an ordinary page break less the two columns of one page {f3(A[("B", "S")])}{und(A[("B", "S")])}')
V_('P4', A[('M', 'B')][0] > 0, f'across the middle less across an ordinary page break {f3(A[("M", "B")])}{und(A[("M", "B")])}')
V_('P5', A[('Q', 'B')][0] > 0, f'across the end of a gathering less across an ordinary page break {f3(A[("Q", "B")])}{und(A[("Q", "B")])}')
V_('P6', Wd[('M', 'S')][0] > 0, f'the twelve other words: across the middle less the two columns of one page {f3(Wd[("M", "S")])}{und(Wd[("M", "S")])}')
V_('P7', V[('M', 'S')][0] > 0, f'verse lines only: across the middle less the two columns of one page {f3(V[("M", "S")])}{und(V[("M", "S")])}')
V_('P8', all(A[s][0] > 0 for s in ('comedies', 'histories', 'tragedies')), '; '.join(f'{s} {f3(A[s])}' for s in ('comedies', 'histories', 'tragedies')))
V_('P9', abs(A['SW'][0]) < 0.03, f'the two columns of one page less the same column {f3(A["SW"])}' + ('; undecided: a limit of 0.03 lies inside the range' if (A['SW'][1] < -0.03 < A['SW'][2] or A['SW'][1] < 0.03 < A['SW'][2]) else ''))
V_('P10', all(A[('word', i)][0] > 0 for i in range(3)), '; '.join(f'{a}/{b} {f3(A[("word", i)])}' for i, (a, b) in enumerate(F.H3)))
V_('P11', Wd[('M', 'B')][0] > 0, f'the twelve other words: across the middle less across an ordinary page break {f3(Wd[("M", "B")])}{und(Wd[("M", "B")])}')
