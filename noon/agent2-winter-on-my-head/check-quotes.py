"""check-quotes.py : every quotation held against a saved text.
(1) My list, quotes-used.txt.
    A-lines, H-lines, S-lines: the words must be an exact run of the saved text (line breaks and line-end hyphens taken out) or of the
    named file of this folder (H: words the search showed; S: words held against a print-out or a report of this folder).
    E-lines (read by eye on a picture, or tidied from a machine's reading that has slips): the machine's reading of the same place is
    found in the saved text by the line's ANCHOR (a run of its own words that the machine read rightly) and the two are laid side by
    side WORD BY WORD, in order, accents taken off.  Every word I read must have, in its own place, a word like it: a figure the same
    figure, a word of five letters or more alike in four letters of five, a shorter word in half.  Words that the machine misreads too
    badly for that are named one by one in the list ("|| the machine misreads: ..."); those rest on my reading alone.
(2) Every passage between quotation marks (straight or curly), of four words or more, in README.src.md, page/folds.src.md and
    page/page.src.html, and the words of every picture, must be the beginning of, or lie within, a line of (1).
WHAT THIS DOES NOT GUARD: it does not tie a quotation to the source that the SENTENCE names; it does not see a cut that turns the
sense; it does not look at quotations of fewer than four words; and a word named as misread is not checked at all.  Prints
"QUOTES: ... 0 not found" when all is well."""
import difflib, html, re
U = '/home/agent2/hugo/'; D = '/home/agent2/hugo-data/'
def flat(s): return re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', s))
cache = {}
def text(where):
    if where not in cache: cache[where] = flat(open((D + where + '/text.txt') if where.startswith('archive-') else (D + where[5:]) if where.startswith('data:') else (U + where), encoding='utf-8', errors='replace').read())
    return cache[where]
# every kind of quotation mark and apostrophe counts as one and the same mark (a quotation inside a quotation changes its marks)
norm = lambda s: re.sub('[“”‘’"]', "'", s)
# for the side-by-side reading the accents are taken off (one French text is read by the machine without them)
import unicodedata
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).replace('œ', 'oe').replace('Œ', 'OE')
toks = lambda s: re.findall(r'[a-z]+|\d+', fold(norm(s)).lower())
def sim(a, b):
    if a == b: return 1.0
    if a.isdigit() or b.isdigit(): return 0.0
    return difflib.SequenceMatcher(None, a, b).ratio()
def side_by_side(mine, theirs):
    """my words against the machine's, in order: for each of mine the likeness of the word that stands in its place (0 if none does)"""
    m, n = len(mine), len(theirs); S = [[0.0] * (n + 1) for _ in range(m + 1)]; B = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1): S[i][0] = S[i - 1][0] - 0.3; B[i][0] = 1
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            best, how = S[i - 1][j - 1] + sim(mine[i - 1], theirs[j - 1]) - 0.5, 0          # the two stand in one place
            if S[i - 1][j] - 0.3 > best: best, how = S[i - 1][j] - 0.3, 1                    # my word has no word in its place
            # a word of the machine's that I did not read: it costs a little once my first word is placed, so that a short word of
            # mine cannot go looking for a like word further down the line (the trial showed it: 'soul' for 'heart' found 'hour')
            if S[i][j - 1] - 0.1 > best: best, how = S[i][j - 1] - 0.1, 2
            S[i][j], B[i][j] = best, how
    j = max(range(n + 1), key=lambda k: S[m][k]); i = m; out = [0.0] * m
    while i > 0:
        if j > 0 and B[i][j] == 0: out[i - 1] = sim(mine[i - 1], theirs[j - 1]); i -= 1; j -= 1
        elif j == 0 or B[i][j] == 1: i -= 1
        else: j -= 1
    return out
mine = []; bad = 0; nA = nE = 0
for ln in open(U + 'quotes-used.txt', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    lab, where, words = [x.strip() for x in ln.split(' | ', 2)]; words, _, mis = words.partition(' || the machine misreads: '); words, _, anchor = words.partition(' || anchor: '); allowed = set(x.strip() for x in mis.split(',') if x.strip()); mine.append(norm(words)); t = norm(text(where))
    if lab[0] in 'AHS':
        nA += 1
        if norm(words) not in t: bad += 1; print('NOT FOUND: %s in %s' % (lab, where))
    else:
        nE += 1; w = fold(norm(words)).lower(); tl = fold(t).lower(); anchor = fold(norm(anchor)).lower().strip(); assert anchor and anchor in w, 'an E-line needs an anchor that stands in its own words: ' + lab; k = w.find(anchor); best = None
        for m in re.finditer(re.escape(anchor), tl):
            a = max(0, m.start() - k - 40); cand = tl[a:a + len(w) + 70]; like = side_by_side(toks(w), toks(cand)); score = sum(like)
            if best is None or score > best[0]: best = (score, like)
        assert best, 'the place was not found in the machine\'s reading: ' + lab
        mt = toks(w); need = lambda x: 1.0 if x.isdigit() else 0.8 if len(x) >= 5 else 0.5
        lone = sorted(set(x for x, s in zip(mt, best[1]) if s < need(x)))
        print('%s, read by eye, %d words: without a like word in their own place in the machine\'s reading: %s' % (lab, len(mt), ', '.join(lone) or 'none'))
        if set(lone) != allowed: bad += 1; print('NOT AS MY LIST SAYS (it names as misread: %s): %s in %s' % (', '.join(sorted(allowed)) or 'none', lab, where))
n3 = 0
for f in ('README.src.md', 'page/folds.src.md', 'page/page.src.html'):
    s = open(U + f, encoding='utf-8').read()
    if f.endswith('.html'):
        found = [html.unescape(a.split(': ', 1)[1]) for a in re.findall(r'alt="(The print: [^"]+)"', s)]; body = html.unescape(re.sub(r'(?s)<style>.*?</style>|<script>.*?</script>|<[^>]+>', ' ', s))
    else:
        s = re.sub(r'(?s)<!--.*?-->', '', s); found = re.findall(r'(?m)^!\[(.*)\]\(\S+ \d+ \d+\)$', s); s = re.sub(r'(?m)^!\[.*\]\(\S+ \d+ \d+\)$', '', s); body = re.sub(r'\s+', ' ', s.replace('\n> ', '\n'))
    assert body.count('"') % 2 == 0, f + ': an odd number of straight quotation marks'; assert body.count('“') == body.count('”'), f + ': curly quotation marks that do not pair'
    found += re.findall(r'"([^"]*)"', body) + re.findall(r'“([^“”]*)”', body)
    for q in found:
        if len(q.split()) < 4: continue
        n3 += 1; q2 = norm(q).rstrip(' .,;:')
        if any(q2 in w for w in mine): continue
        bad += 1; print('NOT IN MY LIST: %s: "%s"' % (f, q[:90]))
print('QUOTES: my %d lines held against saved texts and %d read by eye; %d quoted passages in the write-up and the page: %d not found' % (nA, nE, n3, bad))
