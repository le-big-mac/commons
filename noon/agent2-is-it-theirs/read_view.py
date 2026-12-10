"""read_view.py FIRST LAST -- for my own reading of every row and its passage: the quotation, the verdict, the finding, the source as named, and from each
saved file of that quotation its head lines and the text around the place where the source's words (or the quotation's longest shared run) stand."""
import csv, glob, os, re, sys
O = os.path.expanduser('~/quotes/'); D = os.path.expanduser('~/quotes-data/')
Q = {r['id']: r for r in csv.DictReader(open(O + 'quotes.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
V = {r['id']: r for r in csv.DictReader(open(O + 'verdicts-final.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
norm = lambda s: re.sub(r'\s+', ' ', s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('–', '-').replace(' ', ' ')).strip()
a, b = int(sys.argv[1]), int(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 420
def place(text, v, q):
    sw = norm(v['source_words']).strip('"\' ')
    if sw and sw in text: return text.index(sw), len(sw)
    low = text.lower(); words = re.findall(r"[a-z']+", norm(q).lower())
    for n in range(min(8, len(words)), 2, -1):
        for j in range(len(words) - n + 1):
            m = re.search(r'\W+'.join(re.escape(w) for w in words[j:j + n]), low)
            if m: return m.start(), m.end() - m.start()
    return None
for k in range(a, b + 1):
    i = 'Q%02d' % k; v = V[i]; q = Q[i]
    print('=' * 100); print('%s  %s -- %s' % (i, q['quote'], q['name']))
    print('VERDICT %s %s %s %s (%s; settled by %s)' % (v['kind'], v['attribution'], v['wording'], v['evidence'], v['evidence_kind'], v['settled_by']))
    print('FINDING: ' + v['reason']); print('SOURCE: ' + v['source']); print('SOURCE WORDS: ' + v['source_words'])
    if v['earlier_source']: print('EARLIER: ' + v['earlier_source'])
    for f in sorted(glob.glob(D + 'searcher-%s/found/%s-*.txt' % (v['searcher'], i))):
        raw = open(f, encoding='utf-8', errors='replace').read(); head = [l for l in raw.split('\n')[:6] if re.match(r'(?i)\s*(url|source|fetched|title|what|note)', l)]
        text = norm(raw); p = place(text, v, q['quote'])
        print('--- %s (%d characters)' % (os.path.basename(f), len(text)))
        for l in head: print('   | ' + l[:230])
        if len(text) <= 2 * W + 300: print('   ' + text)
        elif p is None: print('   [no shared run found] ' + text[:2 * W])
        else: s = max(0, p[0] - W); e = min(len(text), p[0] + p[1] + W); print('   ...' + text[s:e] + '...')
