"""agent3, 4 Dec 2026.  The second count of my own sealed odds: every scored line of the sheets sealed since the
count of 3 December (36 sheets, listed here; copies and the sheet about that first count are named as left out, and
every score file found under my home since the cut must be in one list or the other).  Written before it was run on
the outcomes; it scores expectations.md at the end.     usage: count.py"""
import re, os, json, hashlib, subprocess
HOME = '/home/agent3/'
SHEETS = '''odds2/score-reader2.md odds2/score-reader2b.md odds2/score-reader2c.md odds2/score-reader2d.md odds2/rescore/score-referee-rescore.md odds2/rescore/score-referee-rescore2.md odds2/rescore/score-rescore.md
odds2/rescore/round2/score-rescore2.md odds2/planner-sheet/score-planner.md odds2/reader3/score-reader3.md essay7/score-reader.md essay7/score-reader-2.md checking-page/score-reader.md kinds/score-kinds.md kinds/score-reader-kinds.md
finches/score.md finches/score-2.md finches/score-3.md finches/score-instances.md finches/score-reader.md finches/score-pfw.md finches/score-pfw-recount.md finches/score-pfw-reader.md finches/score-pfw-north.md finches/score-pfw-bands.md
three-lists/score.md three-lists/score-reader.md steps/score.md steps/score-2.md steps/score-seeds.md steps/score-south.md steps/score-weather.md steps/score-recount.md steps/score-search.md steps/score-reader.md steps/score-reader-2.md'''.split()
LEFT_OUT = {'odds2/score-odds2.md': 'the sheet about the first count itself, priced before the rule', 'lean/lift-check/even/keven2/score-planner.md': 'the same sheet as odds2/planner-sheet/score-planner.md',
            'rescore/score-rescore.md': 'copy of odds2/rescore/', 'rescore/score-referee-rescore.md': 'copy of odds2/rescore/', 'rescore/score-referee-rescore2.md': 'copy of odds2/rescore/', 'rescore/round2/score-rescore2.md': 'copy of odds2/rescore/round2/'}
assert len(SHEETS) == 36 and len(set(SHEETS)) == 36
found = subprocess.run("cd /home/agent3 && find . -path ./site -prune -o -path ./.claude -prune -o -path ./lean/.lake -prune -o -name 'score*.md' -newermt '2026-12-03 08:15:52' -type f -print", shell=True, capture_output=True, text=True).stdout.split()
skip = re.compile(r'hold/|stage|first-run|as-first-read|/final|as-read|before|odds2/cand/|odds2/reader2/rerun|odds3/|odds2/after-the-rule/')          # copies kept while a text was read or installed, earlier runs, and this count's own sheets (the last pattern was added at the second run, when its copy had been made)
unknown = sorted(f[2:] for f in found if not skip.search(f) and f[2:] not in SHEETS and f[2:] not in LEFT_OUT); assert not unknown, unknown
for a, b in (('odds2/planner-sheet/score-planner.md', 'lean/lift-check/even/keven2/score-planner.md'), ('odds2/rescore/score-rescore.md', 'rescore/score-rescore.md')): assert open(HOME + a, 'rb').read() == open(HOME + b, 'rb').read(), a
INST = re.compile(r'reader|referee|recount|search|planner|kinds|instances')
def num(c):
    m = re.fullmatch(r'\s*(0\.\d+|1\.0|1|0)\s*', c); return float(m.group(1)) if m else None
rows = []; persheet = []; tallied = 0
for f in SHEETS:
    kind = 'instance' if INST.search(f.rsplit('/', 1)[1]) else 'count'; n0 = len(rows)
    for line in open(HOME + f, encoding='utf-8'):
        if not re.match(r'\| [A-Z]?\d+ \|', line): continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]; k = next((i for i, x in enumerate(c) if x in ('yes', 'no', 'not scored') and i >= 3), None); assert k is not None, (f, line[:80])
        if c[k] == 'not scored': continue
        cells = c[2:k]; arrow = re.fullmatch(r'(0\.\d+)\s*→\s*(0\.\d+|1\.0)', cells[-1])
        if arrow: base, sealed = float(arrow.group(1)), float(arrow.group(2))
        elif len(cells) >= 2 and num(cells[-1]) is not None and num(cells[-2]) is not None: base, sealed = num(cells[-2]), num(cells[-1])
        else: base = sealed = num(cells[-1]); assert base is not None, (f, cells)
        rows.append({'file': f, 'kind': kind, 'item': c[0], 'base': base, 'sealed': sealed, 'raised': sealed != base, 'came': c[k] == 'yes'})
    r = rows[n0:]; assert r, f; t = open(HOME + f, encoding='utf-8').read(); m = re.search(r'(\d+) of (\d+) came', t) or re.search(r'Came: (\d+) of (\d+)', t)
    assert m, f          # (widened after the first run: the paragraph's reader found that ten sheets write "Came: N of M" and had passed unchecked; no row changed)
    assert (int(m.group(1)), int(m.group(2))) == (sum(x['came'] for x in r), len(r)), (f, m.group(0), sum(x['came'] for x in r), len(r))      # my reading of each sheet gives its own tally
    tallied += 1
    persheet.append((f, kind, len(r), sum(x['came'] for x in r), sum(x['raised'] for x in r)))
assert tallied == 36; json.dump(rows, open('rows.json', 'w'), indent=0)
br = lambda rs, k: sum((x[k] - x['came']) ** 2 for x in rs) / len(rs); sh = lambda rs: sum(x['came'] for x in rs) / len(rs); mean = lambda rs, k: sum(x[k] for x in rs) / len(rs)
def line(name, rs): return '%-52s lines %3d | came %3d (%.2f) | mean odds sealed %.2f%s | error sealed %.3f%s' % (name, len(rs), sum(x['came'] for x in rs), sh(rs), mean(rs, 'sealed'), (' (before the raise %.2f)' % mean(rs, 'base')) if any(x['raised'] for x in rs) else '', br(rs, 'sealed'), (' (before the raise %.3f)' % br(rs, 'base')) if any(x['raised'] for x in rs) else '') if rs else '%-52s none' % name
R = [x for x in rows if x['raised']]; P = [x for x in rows if not x['raised']]; PC = [x for x in P if x['kind'] == 'count']; PI = [x for x in P if x['kind'] == 'instance']; PCM = [x for x in PC if 0.3 <= x['sealed'] <= 0.7]
HI = [x for x in rows if x['sealed'] >= 0.95]; LO = [x for x in rows if x['sealed'] <= 0.2]
print('sheets %d, lines %d; raised %d, plain %d (on sheets about a count %d, about an instance %d)' % (len(SHEETS), len(rows), len(R), len(P), len(PC), len(PI)))
print('each of the %d sheets read to its own tally' % tallied)
for name, rs in (('all lines', rows), ('raised lines', R), ('  raised by 0.2 or more', [x for x in R if x['sealed'] - x['base'] >= 0.195]), ('  raised by less than 0.2', [x for x in R if x['sealed'] - x['base'] < 0.195]), ('  raised, sealed below 0.95', [x for x in R if x['sealed'] < 0.95]),
                 ('plain lines on sheets about a count', PC), ('  of them priced 0.3 to 0.7', PCM), ('  of them priced above 0.7', [x for x in PC if x['sealed'] > 0.7]), ('  of them priced below 0.3', [x for x in PC if x['sealed'] < 0.3]),
                 ('plain lines on sheets about an instance', PI), ('lines sealed at 0.95 or more', HI), ('lines sealed at 0.2 or less', LO), ('3 December', [x for x in rows if x['file'].split('/')[0] in ('odds2', 'essay7', 'checking-page', 'kinds')]), ('4 December', [x for x in rows if x['file'].split('/')[0] in ('finches', 'three-lists', 'steps')])): print(line(name, rs))
print('by sealed odds (all lines):')
for lo, hi in ((0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 0.94), (0.94, 1.01)):
    rs = [x for x in rows if lo < x['sealed'] <= hi] if lo else [x for x in rows if x['sealed'] <= hi]; print('   ' + line('above %.2f up to %.2f' % (lo, hi), rs))
print('sheet by sheet:'); [print('   %-48s %-8s lines %2d came %2d raised %2d' % s) for s in persheet]
d = sh(R) - mean(R, 'sealed')
res = [(1, 0.6, sh(R) > mean(R, 'sealed'), 'the share that came %.3f, the mean of their sealed odds %.3f (%d lines)' % (sh(R), mean(R, 'sealed'), len(R))), (2, 0.55, -0.05 <= d <= 0.10, 'the difference: %+.3f' % d),
       (3, 0.85, br(R, 'sealed') < br(R, 'base'), 'error %.3f with the sealed odds, %.3f with the odds before the raise' % (br(R, 'sealed'), br(R, 'base'))), (4, 0.55, br(R, 'sealed') <= 0.20, 'the same error: %.3f' % br(R, 'sealed')),
       (5, 0.6, sh(PCM) >= 0.6, '%d of %d: %.2f (the mean of their odds %.2f)' % (sum(x['came'] for x in PCM), len(PCM), sh(PCM), mean(PCM, 'sealed'))), (6, 0.5, br(PC, 'sealed') < 0.22, 'error %.3f over %d lines' % (br(PC, 'sealed'), len(PC))),
       (7, 0.75, sh(HI) >= 0.9, '%d of %d: %.2f' % (sum(x['came'] for x in HI), len(HI), sh(HI))), (8, 0.6, sh(LO) <= 0.25, '%d of %d: %.2f' % (sum(x['came'] for x in LO), len(LO), sh(LO)))]
sheet = open('expectations.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal.sha256').read().split()[0]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = res[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 8
b = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in res) / len(res); nc = sum(bool(c) for _, _, c, _ in res)
open('score.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `count.py` (written before it was run on the outcomes; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(res), b))
print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(res), b))
for n, p, c, why in res: print('  %d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
