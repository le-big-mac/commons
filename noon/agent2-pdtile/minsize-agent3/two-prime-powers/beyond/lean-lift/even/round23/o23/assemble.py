"""Role O23.  Puts result.md together from the parts in text/ and the outputs of the programs.  Markers in the parts:
@@FILE:name@@ (the file, as a block), @@TAIL:name:k@@ (its last k lines), @@TABLE@@ (the table of the rows, from
tab23.out), @@RUNTABLE@@ (one line for each run of the test program: output, version, seed, seconds, multisets,
by family), @@RUNFULL@@ (the output of the run named after FULL=, without its last line, the line of what is
asserted), @@P23LINE@@ (the line on Corollary P23 of the run named after P23=), @@MERGED@@ (over all runs: the numbers
of multisets by 3-split, and the largest values met), @@SEARCH@@ (the searches), @@DIRECTED@@, @@NDMAX@@, @@TIMES@@.
In the outputs of the test program a list of twenty-three elements is replaced by "[23 elements: in the file]".
usage: assemble.py V1=file,file V2=file,file V3=file,file FULL=file P23=file SEARCH=file,file,file"""
import sys, re, os, time, ast
args = dict(a.split('=', 1) for a in sys.argv[1:])
def names(k): return [f for f in args.get(k, '').split(',') if f]
VERS = [('first version', names('V1')), ('second version', names('V2')), ('final program', names('V3'))]
ALL = [f for v, fs in VERS for f in fs]; SEARCH = names('SEARCH')
LIST23 = re.compile(r'\[(\d+, ){22}\d+\]')
def short(s): return LIST23.sub('[23 elements: in the file]', s)
def block(s): return '```\n' + s.rstrip('\n') + '\n```'
def utc(path): return time.strftime('%H:%M UTC on %d %B %Y', time.gmtime(os.path.getmtime(path)))
tab = open('tab23.out').read().split('\n')
i_tab = next(i for i, l in enumerate(tab) if l.startswith('| 3-split'))
i_end = next(i for i, l in enumerate(tab) if l.startswith('number of 3-splits'))
table = '\n'.join(tab[i_tab:i_end]) + '\n\n' + block('\n'.join(tab[i_end:i_end + 2]))
HEAD = re.compile(r'seed (\S+), families (\S+), (\d+) s: multisets of twenty-three elements counted exactly: (\d+); by family: (\[.*?\]); by 3-split: (\[.*\])$')
runs = {}
for f in ALL:
    ls = open(f).read().rstrip('\n').split('\n'); mo = HEAD.match(ls[0]); assert mo, f
    big = [l for l in ls if l.startswith('  the largest met: ')]; assert len(big) == 1 and ls[-1].startswith('  ASSERTED in every multiset'), f
    runs[f] = dict(seed=mo.group(1), secs=int(mo.group(3)), n=int(mo.group(4)), fam=ast.literal_eval(mo.group(5)), split=ast.literal_eval(mo.group(6)), mx=ast.literal_eval(big[0][len('  the largest met: '):]), lines=ls)
def runtable():
    out = ['| output | program | seed | seconds | multisets | by family |', '|---|---|---|---|---|---|']
    for v, fs in VERS:
        for f in fs:
            r = runs[f]; out.append('| `%s` | %s | %s | %d | %d | %s |' % (f, v, r['seed'], r['secs'], r['n'], ', '.join('%s %d' % kv for kv in r['fam'])))
    out.append('| all runs | | | %d | %d | |' % (sum(r['secs'] for r in runs.values()), sum(r['n'] for r in runs.values())))
    return '\n'.join(out)
def merged():
    sp = {}; mx = {}
    for r in runs.values():
        for s, c in r['split']: sp[s] = sp.get(s, 0) + c
        for k, v in r['mx'].items():
            if k not in mx: mx[k] = v
            elif isinstance(v, tuple): mx[k] = max(mx[k], v, key=lambda t: t[0])
            else: mx[k] = max(mx[k], v)
    a = 'multisets by 3-split, all runs together: ' + ', '.join('%s %d' % (str(s).replace(' ', '').replace(',)', ')'), c) for s, c in sorted(sp.items(), key=lambda kv: -kv[1])) + ' (%d different 3-splits)' % len(sp)
    b = 'the largest met, all runs together: ' + short(str(mx))
    return block(a + '\n' + b), mx
MERGED, MX = merged()
nd = MX['ND']; ndfiles = [f for f in ALL if runs[f]['mx']['ND'] == nd]
outs = [f for f in os.listdir('.') if f.endswith('.out') and f.startswith(('test-', 'srch', 'cand', 'least', 'time'))]
last = max(outs, key=os.path.getmtime)
times = 'The first program of this folder (`time23.py`) was written at %s, the last output of a test or search (`%s`) at %s, and this text was put together at %s. One instance, one sitting.' % (utc('time23.py'), last, utc(last), time.strftime('%H:%M UTC on %d %B %Y', time.gmtime()))
directed = []
for f in ('srch153-5.out', 'srch153-6.out'):
    mo = re.search(r'the largest count met: (\d+) \(start (\d+)\)', open(f).read()); assert mo, f
    directed.append(mo.group(1) == mo.group(2))
DIRECTED = '(The two runs of the directed search inside this structure met nothing above their start: part 3.)' if all(directed) else '(The directed search inside this structure: part 3.)'
assert 'EQUAL to the count given, 936346' in open('least23-x.out').read()
COUNT_PATTERNS = [
 ('in the setting M', r'in the setting M: (\d+)'), ('heavy at 5', r'; heavy at 5: (\d+), heavy at 7'), ('heavy at 7', r', heavy at 7: (\d+);'), ('moduli prime to 3', r'moduli prime to 3: (\d+); 3-split'),
 ('3-split (21,1,1)', r'3-split \(21,1,1\): (\d+) \(not heavy'), ('of them not heavy at 5', r'\(not heavy at 5: (\d+); heavy at 5 and not at 7'), ('heavy at 5 and not at 7', r'heavy at 5 and not at 7: (\d+), of them'),
 ('of them with ((15,3,1^5); 0) at 7', r'of them with \(\(15,3,1\^5\); 0\) at 7: (\d+), with another'), ('with another structure of 7', r'with another structure of 7: (\d+)\); the twenty-two'),
 ('multisets D of twenty-two elements counted', r'the twenty-two elements D counted: (\d+) \('), ('of them with B heavy at 5', r'\(with B heavy at 5: (\d+), of them with u_2'), ('of these with u_2 in S_5', r'of them with u_2 in S_5: (\d+)\)'),
 ('7: a full group without a single element at the first live level', r'7: a full group without a single element at the first live level: (\d+)'), ('7: two full groups at the first live level', r'two full groups at the first live level: (\d+);'),
 ('7: two live levels', r'; two live levels: (\d+); a second live level'), ('7: a second live level with signings', r'a second live level with signings: (\d+) '), ('two live levels of 5', r'two live levels of 5: (\d+)'),
 ('11: a full group without a single element', r'11: a full group without a single element: (\d+);'), ('11: two full groups at one level', r'two full groups at one level: (\d+);'), ('11: two live levels', r'; two live levels: (\d+); 23 live'), ('23 live', r'23 live: (\d+)'),
 ('(B7) N_7 = E_7', r'the modulus prime to 5\)\): (\d+) multisets; Lemma C23'), ('Lemma C23 (a)', r'N_7 = seven equal sums\): (\d+) multisets \('), ('of them with (15,3,1^5)', r'multisets \((\d+) with \(15,3,1\^5\),'), ('with (13,5,1^5)', r', (\d+) with \(13,5,1\^5\)\)'), ('the row (17,3,3)', r'the row \(17,3,3\): (\d+) multisets'),
 ('D with two levels of 5 with signings outside sum 0 (second version on)', r'two levels of 5 with signings outside sum 0: (\d+) multisets D'), ('D with a level of 7 with signings where no full group has a single element (second version on)', r'where no full group has a single element: (\d+) \(of them'), ('of them (4,3^6)', r'\(of them \(4,3\^6\): (\d+)\)'),
 ('Lemma E23 for every b (final program): multisets', r'heavy at 5, not at 7\): (\d+) multisets \(asserted for each b'), ('of them with ((15,3,1^5); 0) at 7', r'; of them with \(\(15,3,1\^5\); 0\) at 7: (\d+) \(asserted for each b'), ('sets D = B less b with N_7(D) not empty', r'sets D with N_7\(D\) not empty met: (\d+)\)'),
 ('moduli prime to 5 (final program)', r'Corollary P23: moduli prime to 5: (\d+) multisets'), ('of them (21,1,1) and heavy at 7', r'heavy at 7 \((\d+) multisets\)'), ('(21,1,1) and not heavy at 7', r'not heavy at 7 \((\d+)\): '), ('moduli prime to 7 (final program)', r'prime to 7: (\d+) multisets, the largest'), ('of them (21,1,1) and heavy at 5', r'under \(21,1,1\): heavy at 5 \((\d+)\)'), ('(21,1,1) and not heavy at 5', r'; not heavy at 5 \((\d+)\): '),
]
def counts():
    out = []
    for label, pat in COUNT_PATTERNS:
        tot = 0; found = 0
        for r in runs.values():
            mo = re.search(pat, '\n'.join(r['lines'][:-1]))
            if mo: tot += int(mo.group(1)); found += 1
        assert found, label
        out.append('%s: %d' % (label, tot))
    c0 = {}; deep = {}
    for r in runs.values():
        t = '\n'.join(r['lines'][:-1])
        for k, v in ast.literal_eval(re.search(r'shapes without a subclass of two: (\{.*?\})\)', t).group(1)).items(): c0[k] = c0.get(k, 0) + v
        for k, v in ast.literal_eval(re.search(r'by the structure of the first level: (\{.*?\})\)', t).group(1)).items(): deep[k] = max(deep.get(k, 0), v)
    out.append('7: the shapes without a subclass of two met at the first live level (structure: multisets): %s' % c0)
    out.append('7: a second live level with signings, by the structure of the first level, with the largest number of such signings met: %s' % deep)
    return block('numbers of multisets by kind, all runs together: ' + '; '.join(out))
def search_text(fs):
    out = []
    for f in fs:
        s = open(f).read().rstrip('\n').split('\n'); keep = ([s[0]] if s[0].startswith('the brief') else []) + s[-2:]
        out.append('`%s`:\n\n%s' % (f, block('\n'.join(keep))))
    return '\n\n'.join(out)
text = '\n\n'.join(open('text/p%d.md' % k).read().rstrip('\n') for k in range(9)) + '\n'
def fill(mo):
    parts = mo.group(1).split(':'); kind = parts[0]
    if kind == 'FILE': return block(open(parts[1]).read())
    if kind == 'TAIL': return block('\n'.join(open(parts[1]).read().rstrip('\n').split('\n')[-int(parts[2]):]))
    if kind == 'TABLE': return table
    if kind == 'RUNTABLE': return runtable()
    if kind == 'RUNFULL': return '`%s`:\n\n%s' % (args['FULL'], block(short('\n'.join(runs[args['FULL']]['lines'][:-1]))))
    if kind == 'P23LINE': return '`%s`:\n\n%s' % (args['P23'], block('\n'.join(l for l in runs[args['P23']]['lines'] if l.startswith('  Corollary P23'))))
    if kind == 'MERGED': return MERGED
    if kind == 'IIINOTE':
        r3 = MX['III_ratio']
        return ('The column III of the rows was never met with a signing: III(B) was empty in every multiset of the runs (`III_ratio`), so these runs do not test the bounds of that column; `test_iii.py` does (above, under "The column III of the rows").' if r3[0] == 0 else 'The column III of the rows was met with signings; the largest quotient by its bound is in `III_ratio`: %s.' % (r3,))
    if kind == 'COUNTS': return counts()
    if kind == 'SEARCH': return search_text(SEARCH)
    if kind == 'DIRECTED': return DIRECTED
    if kind == 'NDMAX': return '%d (`%s`)' % (nd, '`, `'.join(ndfiles))
    if kind == 'TIMES2': return 'The second sitting, after the referee\'s report: its first program (`tab23r.py`) was written at %s, its last test output (`test-o23r-41.out`) at %s, and the text was put together again at %s.' % (utc('tab23r.py'), utc('test-o23r-41.out'), time.strftime('%H:%M UTC on %d %B %Y', time.gmtime()))
    if kind == 'RLINES':
        ls = short(open(parts[1]).read()).rstrip('\n').split('\n')
        return block('\n'.join([ls[0]] + [l for l in ls if l.startswith(('  ADDED AFTER THE REPORT', '  the largest met'))]))
    if kind == 'METR': return open('text/metr.md').read().rstrip('\n')
    raise ValueError(mo.group(0))
text = re.sub(r'@@([A-Z0-9]+(?::[^@]+)?)@@', fill, text)
assert '@@' not in text
open('result.md', 'w').write(text)
print('result.md written: %d characters, %d bytes, %d lines; the largest |N\'(D)| met: %d (%s)' % (len(text), len(text.encode()), text.count('\n'), nd, ndfiles))
