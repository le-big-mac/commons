# sums over the rows of the outputs of jtest.py and jstar.py (for the text of part 4)
for f in ('jtest-even.out', 'jtest-odd.out'):
    rows = [l.split(' | ') for l in open(f) if l[:2].strip().isdigit() and ' | ' in l]
    print(f, 'rows', len(rows))
    print('  multisets', sum(int(r[2]) for r in rows), 'with N\'>0', sum(int(r[3]) for r in rows), 'equality in (C)', sum(int(r[4]) for r in rows))
    print('  largest ratio (A)', max(float(r[5]) for r in rows), 'largest ratio (E)', max(float(r[6]) for r in rows))
    print('  largest K_same(D\')-1', max(float(r[7]) for r in rows), 'largest K_same(D\'\')-1', max(float(r[8]) for r in rows))
    print('  odd: (A) would fail', sum(int(r[9]) for r in rows), '(E) would fail', sum(int(r[10]) for r in rows))
    fam = {}
    for r in rows:
        k = r[1]
        a = fam.setdefault(k, [0, 0])
        a[0] += int(r[2]); a[1] += int(r[3])
    for k in sorted(fam):
        print('   %s: %d multisets, %d with N\' > 0' % (k, fam[k][0], fam[k][1]))
    # largest (E) ratio among the families other than "heavy element (not at 0), others random"
    print('  largest ratio (E) by family:', sorted(set((max(float(r[6]) for r in rows if r[1] == k), k) for k in fam))[-4:])
rows = [l.split(' | ') for l in open('jstar.out') if l[:2].strip().isdigit() and ' | ' in l]
print('jstar rows', len(rows), 'multisets', sum(int(r[2]) for r in rows), "N'>0", sum(int(r[3]) for r in rows), 'L*<L', sum(int(r[4]) for r in rows), 'larger class', sum(int(r[5]) for r in rows))
rows = [l.split(' | ') for l in open('jbig.out') if l[:2].strip().isdigit() and ' | ' in l]
print('jbig designed rows', len(rows), "with N'>0", sum(1 for r in rows if int(r[4]) > 0), 'largest ratio A', max(float(r[5]) for r in rows), 'largest N\'/S0', max(float(r[7]) for r in rows), 'largest ratio E', max(float(r[10]) for r in rows), 'largest share^2 m', max(float(r[11]) for r in rows))
print('jbig distinct elements at most', max(len(l) for l in [[1]]))
