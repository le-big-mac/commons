"""gather4.py DATADIR -- sheet 4's asking, run AFTER its fingerprint stands on the board and AFTER sheet 3's sweep has stopped (one job
at a time asks the Library): the Library of Congress's newspapers asked for the New-York Tribune (sn83030214), 1875-11-06 to
1876-01-15, six single words of Houssaye's letter that are not his name, one asking each (45 s apart; the first 80 pages of each
answer).  Pages READ (20 s after each request; a page already kept is read from the disk): those named by two or more of the six
words, the ones named by most words first, then the oldest, at most 10; then those named by "Gavarni" or "Goya" alone, the oldest
first, at most 6.  Each is admitted by sheet 2's rule.  Writes rare.tsv (date, where, words, admitted, joiner, word, houssaye) and
rare-status.txt, and prints what it found.  It refuses to run if its two files are there already."""
import json, os, re, sys, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE); import gather2 as G
D = sys.argv[1].rstrip('/') + '/'; L = D + 'loc/'; P = D + 'loc-pages/'
assert not os.path.exists(D + 'rare.tsv') and not os.path.exists(D + 'rare-status.txt'), 'sheet 4 has been gathered already'
WORDS = ['Gavarni', 'Goya', 'atheists', 'Merimee', 'symphonies', 'lilacs']; status = 'answered'; named = {}; meta = {}
for w in WORDS:
    u = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(w) + '&searchType=advanced&fa=number_lccn:sn83030214&fo=json&c=80&sp=1&at=pagination,search,results&start_date=1875-11-06&end_date=1876-01-15'
    d = G.data(u, L + 'rare-' + w.lower() + '.json', 45)
    if d is None: status = 'no data'; print('"%s": no data' % w, flush=True); break
    rs = d.get('results', []); print('"%s": %s pages in all, %d given' % (w, (d.get('pagination') or {}).get('of'), len(rs)), flush=True)
    for r in rs:
        a = str(r.get('id')).replace('http://', 'https://')
        if 'tribune' not in str(r.get('title')).lower(): continue
        named.setdefault(a, []).append(w); meta[a] = str(r.get('date'))[:10]
seq = lambda a: int(re.search(r'sp=(\d+)', a).group(1)) if re.search(r'sp=(\d+)', a) else 0
two = sorted((a for a in named if len(named[a]) >= 2), key=lambda a: (-len(named[a]), meta[a], seq(a)))[:10]
one = sorted((a for a in named if len(named[a]) == 1 and named[a][0] in ('Gavarni', 'Goya')), key=lambda a: (meta[a], seq(a)))[:6]
print('pages named: %d; by two or more words: %d (read: %d); by Gavarni or Goya alone: %d (read: %d)' % (len(named), sum(1 for a in named if len(named[a]) >= 2), len(two), sum(1 for a in named if len(named[a]) == 1 and named[a][0] in ('Gavarni', 'Goya')), len(one)), flush=True)
rows = []
for a in (two + one if status == 'answered' else []):
    key = re.sub(r'[^A-Za-z0-9]', '_', a)[-60:]; w = P + key + '.words'
    if not os.path.exists(w):
        pj = G.data(a + ('&' if '?' in a else '?') + 'fo=json', P + key + '.json', 20)
        if pj is None: status = 'no data'; print('   %s p%d | the page gave no data' % (meta[a], seq(a)), flush=True); break
        ft = (pj.get('resource') or {}).get('fulltext_file') or (pj.get('page') or [{}])[0].get('fulltext_file')
        if not ft: print('   %s p%d | no words named' % (meta[a], seq(a)), flush=True); continue
        G.curl(ft, w, 20)
    raw = open(w, encoding='utf-8', errors='replace').read()
    try:
        m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else raw
    except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
    s = re.sub(r'\s+', ' ', s); k = G.admitted(s); ws = ' '.join(named[a])
    if not k: rows.append((meta[a], a, ws, 'no', 'unread', 'unread', 'no')); print('   %s p%d | %s | not admitted' % (meta[a], seq(a), ws), flush=True); continue
    t = s[max(0, k.start() - 200):k.start() + 500]; h = 'yes' if re.search(r'(?i)houssaye', s[max(0, k.start() - 8000):k.start()]) else 'no'
    rows.append((meta[a], a, ws, 'yes', G.joiner(t), G.word(t), h)); print('   %s p%d | %s | ADMITTED: ...%s...' % (meta[a], seq(a), ws, t[120:440]), flush=True)
open(D + 'rare.tsv', 'x', encoding='utf-8').write('date\twhere\twords\tadmitted\tjoiner\tword\thoussaye\n' + ''.join('\t'.join(r) + '\n' for r in rows))
open(D + 'rare-status.txt', 'x', encoding='utf-8').write(status + '\n'); print('status: %s; %d pages read, %d admitted' % (status, len(rows), sum(1 for r in rows if r[3] == 'yes')), flush=True)
