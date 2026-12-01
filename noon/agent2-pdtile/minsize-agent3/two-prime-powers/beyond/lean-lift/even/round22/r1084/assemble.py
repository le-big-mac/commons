"""R1084: puts result.md together from the parts; the counts of part 0, of Remark L and the tables of part 3 come from the outputs."""
import re, glob, io, contextlib, datetime, os
import mk3, mk3b


def cap(fn):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): fn()
    return buf.getvalue()


def tables():
    runs, stat = mk3.pairs_runs()
    print('**The runs of `t_pairs.py` (families tree, tree5, tree7, forced, forced5, small), `t_pairs2.py` (family oddy5) and `t_pairs3.py` (family b1).**'); print()
    print('| output file | family | seed | pairs (X, Y) | with N′(X) ≠ ∅ | largest \\|W(Y)\\| met | largest \\|Π\\| met | time |')
    print('|---|---|---|---|---|---|---|---|')
    for f, fam, seed, cnt, wn, mw, mp, secs in runs:
        print('| `%s` | %s | %d | %d | %d | %d | %d | %s |' % (f, fam, seed, cnt, wn, mw, mp, secs))
    print()
    print('In all %d pairs (X, Y), %d of them with N′(X) ≠ ∅; no assertion failed in any run.' % (sum(r[3] for r in runs), sum(r[4] for r in runs)))
    print()
    print('**Case by case, all runs with a table together.** For N′(X) = ∅ the bound is the number of the case; for N′(X) ≠ ∅ it is that number plus 24·|N′(X)| (in (C2) plus 32·|N′(X)|), taken for the pair with the largest count; (C1) and (C3′) have the bound of their formula with the counted |O\\*(X)|.'); print()
    print('(Caption completed after the first referee\'s report, its change 7: the family b1, %d pairs, the run in which 2956 was met, prints no table and is not in this one; so the columns add up to %d pairs, not %d, and the row "C2 Y=(4, 2, 2)" shows 2944 where the block of `t_pairs3.py` has 2956.)' % (sum(r[3] for r in runs if r[1] == 'b1'), sum(s[0] for s in stat.values()), sum(r[3] for r in runs))); print()
    print('| case | pairs, N′(X) = ∅ | largest \\|Π\\| met | bound | met? | pairs, N′(X) ≠ ∅ | largest \\|Π\\| met | bound |')
    print('|---|---|---|---|---|---|---|---|')
    for c in sorted(set(k[0] for k in stat)):
        a = stat.get((c, "N'(X) empty")); b = stat.get((c, "N'(X) not empty"))
        fa = '%d | %d | %d | %s' % (a[0], a[1], a[2], '**met**' if a[1] == a[2] else 'below') if a else '0 | - | - | -'
        fb = '%d | %d | %d' % (b[0], b[1], b[2]) if b else '0 | - | -'
        print('| %s | %s | %s |' % (c, fa, fb))
    print()
    met = [(k[0], s[1], s[3]) for k, s in sorted(stat.items()) if k[1] == "N'(X) empty" and s[1] == s[2] and s[1] >= 2900]
    print('**A pair (n, X, Y) for each of the three largest case numbers that are met:**'); print()
    for c, v, ex in met: print('- %s: %d at %s' % (c, v, ex))
    print()
    return runs, stat


if __name__ == '__main__':
    tb = io.StringIO()
    with contextlib.redirect_stdout(tb): runs, stat = tables()
    tot = sum(r[3] for r in runs); totN = sum(r[4] for r in runs)
    for (c, st), v in stat.items():
        if c.startswith('C3 ') and st == "N'(X) not empty": assert v[1] <= v[2] - 48, (c, v[:3])     # N'(X) not empty has two signings, so the bound is the number of the case plus 48: no pair of (C3) above the number of its case
    maxN = max([s[1] for k, s in stat.items() if k[1] == "N'(X) not empty"] + [r[6] for r in runs if r[1] == 'b1'])
    rowtot = 0; maxS = 0
    for f in glob.glob('t_row-*.out') + glob.glob('t_s-vec-*.out'):
        s = open(f).read()
        m = re.search(r': (\d+) multisets of twenty-two elements', s); rowtot += int(m.group(1))
        m = re.search(r'largest S met: (\d+)', s); maxS = max(maxS, int(m.group(1)))
    for f in ('lift-105.out', 'lift-105b.out', 't_s-named.out'):
        for m in re.finditer(r"S' (\d+) =", open(f).read()): maxS = max(maxS, int(m.group(1)))
    best = set(re.findall(r'best lift: (\d+) on Z_8505', open('lift-105.out').read()))
    assert len(best) == 1
    b3 = open(sorted(glob.glob('build3*.out'))[-1]).read().split('== ')
    b11 = {}
    for chunk in b3[1:]:
        b11[chunk[:3]] = re.search(r'bad signings: (\d+) of', chunk).group(1)
    rep = {'{PAIRS_TOTAL}': str(tot), '{PAIRS_N}': str(totN), '{PAIRS_MAXN}': str(maxN), '{ROW_TOTAL}': str(rowtot), '{ROW_MAXS}': str(maxS),
           '{T_START}': open('started.txt').read().strip().split(' UTC')[0], '{T_END}': datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M'),
           '{MINUS_TOTAL}': str(sum(int(re.search(r': (\d+) pairs \(X, Y\) counted exactly', open(f).read()).group(1)) for f in glob.glob('t_minus-*.out'))),
           '{Q3_N}': str(len(re.findall(r'^e = \d+: ', open('t_q3.out').read(), flags=re.M))),
           '{Z15_N}': re.search(r'^(\d+) structures', open('t_z15.out').read(), flags=re.M).group(1),
           '{T_START2}': open('started-after-referees.txt').read().strip().split(' UTC')[0],
           '{T_END0}': re.search(r'and (\d\d:\d\d) UTC \(by command, when this text was put together\)', open('result.as-returned.md').read()).group(1),
           '{BEST8505}': best.pop(), '{B11A}': b11['(a)'], '{B11B}': b11['(b)'],
           '{MORE_SEARCH}': ('A second run of the same search, on the moduli 525, 735 and 1155 (level 1 with 25, with 49, with 11), is in the block after it.' if os.path.exists('a-other-72.out') else '')}
    p0 = open('part0.tpl').read(); p1 = open('part1.md').read()
    for k, v in rep.items():
        p0 = p0.replace(k, v); p1 = p1.replace(k, v)
    assert '{' not in p0 and '{B' not in p1 and '{P' not in p1
    # numbers typed in the parts, held against the outputs in which they stand
    for num, f in (('2214, 2440, 2675, 3651, 3890, 5103, 5106, 6580, 6805, 7587, 8020', 'build5-93555.out'), ('36234, 61975, 2675, 20661, 37910, 30618, 22116, 74620, 57835, 58617, 93070', 'build5-93555.out'), ('|N\'| = 6850', 'build5-93555.out'), ('832474', 'build5-93555.out'), ('832474', 'count2b-93555c.out'), ('832472', 'lift-105b.out'), ('832472', 'count2-c.out'), ("S' 1800 = 1800 + 0 + 0", 'lift-105b.out'), ('N\' 6848', 'lift-105b.out'), ('814880', 'a-other-72.out'), ('15: 1792, 21: 8', 'count2-c.out'), ('832466', 'build3-93555.out'), ('832318', 'build3-93555.out'), ('832464', 'count2.out'), ('832466', 'count2b-93555b.out'), ('832318', 'count2b-93555a.out'), ('832316', 'count2.out'), ('832316', 'build2.out'), ('832220', 'build2.out'), ('814872', 'a105-71.out'), ('814724', 'lvl1.out'), ('6848', 'lift-105.out'), ('1792', 'lift-105.out'), ('6336', 't_s-named.out'), ('6006', 't_s-named.out'), ('1680', 't_s-named.out'), ('131154', 'hc.out'), ('836586', 'hc.out'), ('131490', 'hc.out'), ('130794', 'hc.out'), ('130874', 'hc.out'), ('130622', 'hc.out'), ('3916', 'hc.out'), ('3664', 'hc.out'), ('5984', 'hc.out')):
        assert num in open(f).read(), (num, f)
    def addblocks():
        cl = lambda x: re.sub(r'np\.int64\((\d+)\)', r'\1', x)
        mk3b.block('`t_added.py` (output `t_added.out`):', mk3b.lines('t_added.out', 460))
        mk3b.block('`t_q3.py` (output `t_q3.out`; its first two lines, its last line prime to 3, the control and the last line):', [x for x in mk3b.lines('t_q3.out', 200) if x.startswith('e = 5:') or x.startswith('e = 7:') or x.startswith('e = 175:') or x.startswith('control') or x.startswith('Fact')])
        mk3b.block('`t_minus.py` (outputs `t_minus-b1-81.out`, `t_minus-gen-82.out`):', sum([mk3b.lines(f, 560)[:2] for f in sorted(glob.glob('t_minus-*.out'))], []))
        mk3b.block('`t_z15.py` (output `t_z15.out`):', [cl(x)[:330] for x in mk3b.lines('t_z15.out', 900)])
        mk3b.block('`t_more.py` (output `t_more.out`):', mk3b.lines('t_more.out', 520))
    part3b = open('part3b.md').read().replace('@@BLOCKS@@', cap(addblocks).rstrip())
    part3 = open('part3-head.md').read() + '\n' + open('part3-first.md').read() + '\n' + cap(mk3b.first_blocks) + open('part3-clauses.md').read() + '\n' + tb.getvalue() + cap(mk3b.other_blocks) + open('part3-notreached.md').read()
    for k, v in rep.items(): part3 = part3.replace(k, v)
    out = p0.rstrip() + '\n\n' + p1.rstrip() + '\n\n' + open('part1b.md').read().rstrip() + '\n\n' + open('part2.md').read().rstrip() + '\n\n' + open('part2b.md').read().rstrip() + '\n\n' + part3.rstrip() + '\n\n' + part3b.rstrip() + '\n\n' + '\n\n'.join(open('part%d.md' % i).read().rstrip() for i in (4, 5, 6, 7, 8)) + '\n'
    for num, f in (('2992', 't_added.out'), ('17712', 't_added.out'), ('823944', 't_added.out'), ('|W(Y)| = 24', 't_added.out'), ('|W(Y)| = 16', 't_added.out'), ('807376', 't_more.out'), ('|E n N\'| 486', 't_more.out'), ('Wt 1848', 't_more.out'), ('W_Y 1680', 't_more.out'), ('8128', 't_z15.out'), ('336', 't_z15.out'), ('512', 't_z15.out'), ('largest |Pi^-| met 2952', 't_minus-b1-81.out'), ('130914', 'hc.out'), ('131250', 'hc.out'), ('130634', 'hc.out'), ('130382', 'hc.out'), ('832312', 'hc.out'), ('836346', 'hc.out')):
        assert num in open(f).read(), (num, f)
    for k, v in rep.items(): out = out.replace(k, v)
    assert not re.search(r'[{][A-Z_0-9]+[}]', out)
    open('result.md', 'w').write(out)
    print('result.md written: %d characters, %d lines; placeholders: %s' % (len(out), out.count('\n'), rep))
