"""page_data.py -- the page's data (page/data.js) from quotes.tsv (the quotations as they came), verdicts-final.tsv (the settled verdicts) and
page-say.txt (my sentence on each).  Before anything is written, every run in double quotation marks in my sentences is held against the quotation
as it came, the passages saved for that quotation (the searcher's and my own later look) and the row's own fields, letters and digits only (a scan's
line breaks, hyphens and marks set aside): a run must stand whole in one of them, or in two saved fragments that overlap by three words or more.
Prints how each run stands and stops at one that does not."""
import csv, glob, json, os, re, sys, unicodedata
O = os.path.expanduser('~/quotes/'); D = os.path.expanduser('~/quotes-data/')
Q = {r['id']: r for r in csv.DictReader(open(O + 'quotes.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
V = {r['id']: r for r in csv.DictReader(open(O + 'verdicts-final.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
SAY = {}
for ln in open(O + os.environ.get('SAY_FILE', 'page-say.txt'), encoding='utf-8'):   # (a trial of reworded sentences names another file)
    if ln.startswith('#') or not ln.strip(): continue
    i, chip, say = [x.strip() for x in ln.split(' | ', 2)]; assert i not in SAY and i in Q, i; SAY[i] = (chip, say)
assert set(SAY) == set(Q) == set(V) and len(Q) == 68
assert len(set(c for c, _ in SAY.values())) == 68, 'two buttons with one name'
def letters(s): return re.sub(r'[^a-z0-9]+', '', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode())
def words(s): return [w for w in (letters(x) for x in s.split()) if w]
def texts(i):
    out = [('the quotation as it came', Q[i]['quote'])]
    for f in sorted(glob.glob(D + 'searcher-%s/found/%s-*.txt' % (V[i]['searcher'], i)) + glob.glob(D + 'mine/%s-*.txt' % i)):
        out.append((('my later look ' if '/mine/' in f else '') + os.path.basename(f), open(f, encoding='utf-8', errors='replace').read()))
    out.append(('the row (source, finding, earlier source)', ' '.join(V[i][k] for k in ('source', 'reason', 'earlier_source', 'source_words'))))
    return [(n, letters(t)) for n, t in out]
runs = 0; bad = []; how = {}
for i in sorted(SAY):
    T = texts(i)
    for run in re.findall(r'"([^"]+)"', SAY[i][1]):
        runs += 1; L = letters(run); hit = [n for n, t in T[:-1] if L in t]
        if hit: how[(i, run)] = hit[0]; continue
        w = words(run); ok = None; saved = [(n, t) for n, t in T[1:-1]]
        for p in range(len(w) - 1, 4, -1):
            a = [n for n, t in saved if ''.join(w[:p]) in t]
            if not a: continue
            for o in range(3, p):
                b = [n for n, t in saved if ''.join(w[p - o:]) in t]
                if b: ok = 'two overlapping fragments: %s (the first %d words) and %s (from word %d on)' % (a[0], p, b[0], p - o + 1); break
            if ok: break
        if ok: how[(i, run)] = ok
        elif L in T[-1][1]: how[(i, run)] = T[-1][0]
        else: bad.append('%s: the run does not stand: "%s"' % (i, run))
for b in bad: print('NOT AS IT SHOULD BE: ' + b)
by = {}
for (i, run), n in how.items(): k = 'the quotation as it came' if n.startswith('the quotation') else 'the row only' if n.startswith('the row') else 'two overlapping fragments' if n.startswith('two') else 'a saved passage'; by[k] = by.get(k, 0) + 1
print('RUNS: %d quoted runs in the 68 sentences; %s; %d do not stand' % (runs, '; '.join('%d in %s' % (by[k], k) for k in sorted(by)), len(bad)))
for (i, run), n in sorted(how.items()):
    if n.startswith('the row') or n.startswith('two'): print('   %s "%s": %s' % (i, run[:60], n))
if bad: sys.exit(1)
# ---- the groups, the verdict's words, how the source was seen
# the groups of the page: the first six are of the quotations that came under a person's name; the last holds the three that did not
def group(v):
    a, w = v['attribution'], v['wording']
    if v['kind'] != 'person': assert v['kind'] in ('scripture', 'proverb', 'unknown'), v; return 6
    if a == 'OWN': return {'EXACT': 0, 'CLOSE': 1, 'CHANGED': 2}[w]
    return {'BORROWED': 3, 'NOT_THEIRS': 4, 'UNTRACED': 5}[a]
# the two that are free English versions of words said or written in French: the rule counts a translation as close; the page says what it is
TRANSLATED = {'Q61', 'Q62'}
GROUPS = ['Theirs, word for word', 'Theirs, nearly word for word', 'Theirs, but changed', 'Quoting or twisting someone earlier', 'Not theirs', 'Not traced', 'Not under a person’s name']
# one line under each group's heading, saying what the group's name means
GLOSS = ['The same words; spelling and punctuation aside.', 'A small word put in or left out, or a free translation.', 'A word that matters is another one, or words were cut or put in.',
         'The named person was quoting someone else, or playing on someone else’s line.', 'Found earlier than the person, or under another’s name.',
         'No source that meets the rules was found, for the person or against.', 'A verse of the Bible, a proverb and one that came as “Unknown”.']
assert len(GLOSS) == len(GROUPS)
def verdict(v):
    a, w, k = v['attribution'], v['wording'], v['kind']
    if k == 'scripture': assert (a, w) == ('OWN', 'EXACT'); return 'In the Bible, word for word.'
    if k != 'person': assert a == 'NA'; return 'No author to trace.'
    if a == 'OWN' and w == 'CLOSE' and v['id'] in TRANSLATED: return 'Theirs, in translation.'
    if a == 'OWN': return {'EXACT': 'Theirs, word for word.', 'CLOSE': 'Theirs, nearly word for word.', 'CHANGED': 'Theirs, but changed.'}[w]
    if a == 'BORROWED': return {'CLOSE': 'The named person’s own twist on someone else’s line.', 'CHANGED': 'Mostly someone else’s words, which the named person was quoting.'}[w]
    return {'NOT_THEIRS': 'Not theirs.', 'UNTRACED': 'Not traced.'}[a]
SEEN = {'passage': 'I read the passage.', 'snippet': 'I saw only fragments: the line or two around the words that a search shows.', 'report': 'This rests on another person’s report of the words.'}
LINK = {'Q35': ('../agent2-fall-or-fail/fall.html', 'More on this one: fall or fail?'), 'Q60': ('../agent2-not-websters-words/webster.html', 'More on this one: two words that are not Webster’s'),
        'Q61': ('../agent2-winter-on-my-head/winter.html', 'More on this one: winter is on my head'), 'Q36': ('../agent2-knob-marked-brightness/knob.html', 'More on this joke: the knob marked Brightness')}
for i, (href, _) in LINK.items(): assert os.path.exists('/srv/commons/' + href[3:]), href
def curl(s):
    s = re.sub(r'"([^"]+)"', r'“\1”', s); assert '"' not in s, s
    s = re.sub(r"(^|[\s(“])'(?=\w)", r'\1‘', s); return s.replace("'", '’')
items = []
for i in sorted(Q):
    v = V[i]; g = group(v); it = {'id': i, 'q': curl(Q[i]['quote']), 'by': curl(Q[i]['name']), 'chip': curl(SAY[i][0]), 'g': g, 'k': v['kind'], 'a': v['attribution'], 'w': v['wording'], 'e': v['evidence_kind'], 'v': verdict(v), 'say': curl(SAY[i][1])}
    it['seen'] = SEEN[v['evidence_kind']] if v['attribution'] in ('OWN', 'BORROWED', 'NOT_THEIRS') else ''
    assert it['say'].count('_') % 2 == 0 and '_' not in it['q'] + it['by'] + it['chip'], i
    if i in LINK: it['href'], it['more'] = LINK[i]
    items.append(it)
# the ten of the game, in the order shown: five that are theirs word for word, each with a passage read, and five that are not
GAME = ['Q22', 'Q49', 'Q38', 'Q68', 'Q09', 'Q10', 'Q35', 'Q07', 'Q63', 'Q45']
assert all(V[i]['attribution'] == 'OWN' and V[i]['wording'] == 'CLOSE' for i in TRANSLATED)
yes = [i for i in GAME if V[i]['attribution'] == 'OWN' and V[i]['wording'] == 'EXACT']; assert len(GAME) == len(set(GAME)) == 10 and len(yes) == 5, yes
for i in yes: assert V[i]['evidence_kind'] == 'passage' and V[i]['kind'] == 'person', i
for i in GAME: assert V[i]['attribution'] in ('OWN', 'NOT_THEIRS'), i
DATA = {'items': items, 'groups': GROUPS, 'gloss': GLOSS, 'game': GAME}
open(O + 'page/data.js', 'w', encoding='utf-8').write('const DATA = ' + json.dumps(DATA, ensure_ascii=False, separators=(',', ':')) + ';\n')
n = [sum(1 for it in items if it['g'] == g) for g in range(len(GROUPS))]; assert sum(n) == 68
print('DATA: page/data.js written: 68 quotations in groups of %s; the game: %s' % (', '.join(map(str, n)), ' '.join(GAME)))
