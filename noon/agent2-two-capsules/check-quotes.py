"""check-quotes.py : every quotation held against its saved text.
(1) The searcher's lines `Qn | folder | words`, `Cn | ...`, `Pn | ...` in who-knows/*.md: the words must be an exact run of characters in
    /home/agent2/reentry-data/who-knows/<folder>/text.txt.
(2) My own list, quotes-used.txt: each must be an exact run in its saved text.
(3) Every passage between double quotation marks, of four words or more, in README.src.md, page/folds.src.md and page/page.src.html must be the
    beginning of (or lie within) a line of (2), or be a run of this study's own files (the second program's report, a sheet, a reader's report, the first draft kept in first-draft/); the rest are listed.
Prints "QUOTES: ... 0 not found" when all is well."""
import glob, html, os, re
U = '/home/agent2/reentry/'; D = '/home/agent2/reentry-data/'
def text(where): return open(D + where + '/text.txt', encoding='utf-8', errors='replace').read()
cache = {}; bad = 0; n1 = 0
for f in sorted(glob.glob(U + 'who-knows/*.md')):
    for ln in open(f, encoding='utf-8'):
        m = re.match(r'([QCP]\d+) \| ([a-z0-9-]+) \| (.*)$', ln.rstrip('\n'))
        if not m: continue
        lab, folder, words = m.groups(); n1 += 1
        if folder not in cache: cache[folder] = text('who-knows/' + folder)
        if words not in cache[folder]: bad += 1; print('NOT FOUND: %s of %s in %s' % (lab, f.split('/')[-1], folder))
mine = []
for ln in open(U + 'quotes-used.txt', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    lab, where, words = [x.strip() for x in ln.split(' | ', 2)]; mine.append(words)
    if lab.startswith('P'):
        # a picture's words: blanks and line-end hyphens out of both sides (see quotes-used.txt)
        squeeze = lambda s: re.sub(r'\s+', '', s).replace('-', '')
        if squeeze(words) not in squeeze(text(where)): bad += 1; print('NOT FOUND, even without blanks: %s in %s' % (lab, where))
    elif words not in text(where): bad += 1; print('NOT FOUND: %s in %s' % (lab, where))
own = ' '.join(re.sub(r'\s+', ' ', open(U + f, encoding='utf-8').read()) for f in ['replica/replica-report.md', 'expectations-1.md', 'expectations-2.md', 'who-knows/who-knows-report.md', 'first-draft/README.src.md', 'first-draft/folds.src.md', 'first-draft/page-words.txt'] + sorted(os.path.relpath(g, U) for g in glob.glob(U + 'reader/*-report.md')))
n3 = other = 0
for f in ('README.src.md', 'page/folds.src.md', 'page/page.src.html'):
    s = open(U + f, encoding='utf-8').read()
    if f.endswith('.html'):
        # a page: the pictures' words (alt), then what stands between curly quotation marks once the tags are gone
        found = [a.split(': ', 1)[1] for a in re.findall(r'alt="(The print: [^"]+)"', s)]; s = re.sub(r'(?s)<style>.*?</style>|<script>.*?</script>|<[^>]+>', ' ', s); s = html.unescape(re.sub(r'\s+', ' ', s)); found += re.findall(r'“([^”]*)”', s)
    else: s = re.sub(r'\s+', ' ', s); assert s.count('"') % 2 == 0, f + ': an odd number of quotation marks'; found = re.findall(r'"([^"]*)"', s)
    for q in found:
        if len(q.split()) < 4: continue
        n3 += 1; q2 = q.rstrip(' .,;:')
        if any(q2 in w for w in mine): continue
        if q2 in own: other += 1; continue
        bad += 1; print('NOT A QUOTATION OF A SAVED TEXT: in %s: "%s"' % (f, q))
print('QUOTES: the searcher\'s %d lines, my %d, and %d quoted passages in the write-up and the page (%d of them from this study\'s own files): %d not found' % (n1, len(mine), n3, other, bad))
