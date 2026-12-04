"""check-quotes.py -- every run of four or more words between double quotation marks in README.md (and in the page, when it is built) is looked
for, letter for letter but for white space, the case of letters and the kind of quotation mark, in: the saved pages of the Papers of Abraham
Lincoln and of Wikiquote; the sealed sheet; the searcher's report; the sentences as recognised in the scans (the table of printings) and the
paragraphs that name Simpson; the recognised words of the newspaper pages from the Library of Congress; the readers' replies; and, last, my
own reading of two strips (eye/my-transcripts.md), which is marked when it is the only place; and, for my own earlier words, the account as the
checker read it (check/README.as-sent-to-the-checker.md)."""
import glob, re, json, sys, os
import xml.etree.ElementTree as ET
R = '/home/agent2/fall/'; DD = '/home/agent2/fall-data/'
sq = lambda s: re.sub(r'\s+', '', s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-')).lower()
src = {}
src['the Papers of Abraham Lincoln'] = open(DD + 'sources/papers/text.txt', encoding='utf-8').read()
src['Wikiquote'] = open(DD + 'sources/wikiquote/raw.txt', encoding='utf-8').read().replace("''", '')
D = json.load(open(DD + 'printings.json', encoding='utf-8')); src['the scans as recognised'] = ' || '.join(s.get('words', '') for s in D['scans']) + ' || ' + ' || '.join(r.get('words', '') for r in D['printings'])
src['the paragraphs that name Simpson'] = ' '.join(re.sub(r'</?IA_FTS_MATCH>', '', m['text']) for p in glob.glob(DD + 'inside-simpson/*.json') for m in json.load(open(p)).get('matches', []))
src['the newspapers at the Library of Congress'] = ' || '.join(' '.join(e.get('CONTENT') for e in ET.parse(p).getroot().iter() if e.tag.endswith('String')) for p in glob.glob(DD + 'loc/strips/*.alto.xml') + glob.glob(DD + 'loc/before-strips/*.alto.xml') + glob.glob(DD + 'loc/spring65-strips/*.alto.xml'))
src['the readers'] = ' '.join(open(p, encoding='utf-8').read() for p in glob.glob(R + 'eye/reader-*.md') + [R + 'reader/plain-reader-report.md'])          # (the plain reader's report quotes the page as it then stood)
src['the searcher'] = open(R + 'who-knows/who-knows-report.md', encoding='utf-8').read()
src['the sealed sheet'] = open(R + 'sealed-1/expectations-1.as-sealed.md', encoding='utf-8').read()
src['my own reading of a strip'] = open(R + 'eye/my-transcripts.md', encoding='utf-8').read()
src['this account as the checker read it'] = open(R + 'check/README.as-sent-to-the-checker.md', encoding='utf-8').read()
S = {k: sq(v) for k, v in src.items()}; bad = 0; n = 0; mine = 0
for name in ['README.md'] + (['fall.html'] if os.path.exists(R + 'fall.html') else []):
    t = open(R + name, encoding='utf-8').read()
    if name.endswith('.html'): t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S); t = re.sub(r'<[^>]+>', ' ', t).replace('&quot;', '"').replace('&ldquo;', '"').replace('&rdquo;', '"').replace('&amp;', '&')
    t = t.replace('f&thinsp;_&thinsp;_&thinsp;l', 'fall').replace('&hellip;', '\u2026').replace('&thinsp;', ' ').replace('&rsquo;', "'")      # the page's blank hides the word "fall"; a gap in a quotation is written with three dots
    t = re.sub(r'(?m)^> ?', '', t).replace('\u201c', '"').replace('\u201d', '"'); parts = t.split('"'); assert len(parts) % 2 == 1, name + ': an odd number of quotation marks'       # (a quoted block's lines begin with '>')
    for q in parts[1::2]:
        if len(q.split()) < 4: continue
        n += 1; pieces = [sq(x).rstrip('.,;:') for x in q.split('\u2026') if x.strip()]; hit = [k for k, x in S.items() if all(pc in x for pc in pieces)]        # a quotation with a gap: every piece, in one and the same source
        if not hit: bad += 1
        if hit and all(h in ('my own reading of a strip', 'this account as the checker read it') for h in hit) and 'my own reading of a strip' in hit: mine += 1
        print('%-9s %-42s | %s' % (name[:9], (hit[0] if hit else 'NOT FOUND'), re.sub(r'\s+', ' ', q)[:100]))
print('%d runs of four or more words between quotation marks; %d not accounted for; %d found only in my own reading of a strip' % (n, bad, mine))
sys.exit(1 if bad else 0)
