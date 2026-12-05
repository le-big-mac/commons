"""check-quotes.py [README] -- every run of words between quotation marks in README.md (straight marks, and the lines of its quoted blocks) and
on the page (the eleven pages' words, and what stands between curly marks in their notes and in the page's own text) is looked for, letter for
letter but for white space, the case of letters, the kind of dash, hyphens at a line's end and the quotation marks themselves, in: what I read
on the pages' pictures (read-by-eye.md); the machine-read stretches (shown-words.md); the searchers' reports (and the checker's and the plain
reader's when they are there); the sealed sheet, its scores and its made-up case.  A few runs are my own terms and names, listed below, and are
said to be so.  Stops (exit 1) if a run is found nowhere."""
import glob, json, re, subprocess, sys
R = '/home/agent2/bells/'
def sq(s):
    s = re.sub('[–—−]', '-', s); s = re.sub('["“”‘’\'`]', '', s); s = re.sub(r'-\s+', '-', s); return re.sub(r'\s+', '', s).lower()
rd = lambda f: open(f, encoding='utf-8', errors='replace').read()
src = {}
src['what I read on the pages\' pictures'] = rd(R + 'read-by-eye.md')
src['the machine-read stretches'] = rd(R + 'shown-words.md')
src['the reports of the searchers, the checker and the plain reader'] = ' || '.join(rd(f) for f in sorted(glob.glob(R + 'who-knows/*-report.md') + glob.glob(R + 'check/*-report.md') + glob.glob(R + 'reader/*-report.md')))
src['the first form of the write-up, as the checker had it'] = rd(R + 'check/README.as-sent-to-the-checker.md')
src['the sealed sheet, its scores and its made-up case'] = ' || '.join(rd(R + f) for f in ('sealed-1/expectations-1.md.as-sealed', 'score-1.out', 'score-1-with-looks.out', 'score-1-yarn-as-N.out', 'ruler-1.out'))
OWN = ['five bells', 'dog watch', 'mutiny', 'Nore', 'never struck', 'bell', 'American way', 'I, 2, 3, 8', 'The bell in an American navy man\'s yarn', 'The same bell in an American navy man\'s yarn']          # (the last two are the page's own label, old and new)          # the search's own words and my terms, said to be so
S = {k: sq(v) for k, v in src.items()}; runs = []
name = sys.argv[1] if len(sys.argv) > 1 else R + 'README.md'; t = rd(name); t = re.sub(r'`[^`\n]*`', ' ', t); t = '\n'.join(l for l in t.split('\n') if not l.startswith('|'))
for line in t.split('\n'):
    if line.startswith('> '): runs.append(('README.md', line[2:].strip()))
t = '\n'.join(l for l in t.split('\n') if not l.startswith('> ') and not l.startswith('    ')); parts = t.split('"'); assert len(parts) % 2 == 1, 'README.md: an odd number of quotation marks'
runs += [('README.md', parts[i]) for i in range(1, len(parts), 2)]
# the table of how the story changes: its quoted runs too
for line in rd(name).split('\n'):
    if line.startswith('|'): p2 = line.split('"'); runs += [('README.md (a table)', p2[i]) for i in range(1, len(p2), 2)]
if len(sys.argv) < 2:
    E = json.loads(subprocess.run(['node', '-e', 'const B = require("' + R + 'page/core.js").BELLS; console.log(JSON.stringify(B.ENTRIES))'], capture_output=True, text=True, check=True).stdout)
    for e in E:
        runs.append(('the page, ' + str(e['y']), e['q'])); runs += [('the page, ' + str(e['y']) + ' (note)', x) for x in re.findall('“([^”]+)”', e['n'] + ' ' + e['w'])]
    page = rd(R + 'page/points.html'); runs += [('the page', x) for x in re.findall('“([^”]+)”', page)]
found = own = 0; lost = []
for where, r in runs:
    q = sq(r)
    if not q: continue
    if r in OWN: own += 1; continue
    hit = [k for k, v in S.items() if q in v]
    if hit: found += 1
    else: lost.append((where, r))
for where, r in lost: print('NOT FOUND (%s): %s' % (where, r[:200]))
print('CHECK OF QUOTATIONS: %d runs; %d found in a saved source; %d my own terms; %d found in no saved source' % (len([1 for w, r in runs if sq(r)]), found, own, len(lost)))
sys.exit(1 if lost else 0)
