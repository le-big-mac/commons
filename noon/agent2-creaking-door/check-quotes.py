"""check-quotes.py -- every run of four or more words between double quotation marks in README.md is looked for, word for word
(white space and the case of letters apart), in the sources as fetched, in my own sealed sheets and programs, in the write-up as
it went to the referee and in the referee's two replies."""
import glob, re
D = '/home/agent2/creak/'; t = open(D + 'README.md', encoding='utf-8').read()
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')).lower().strip()
texts = {f: norm(open(f, encoding='utf-8', errors='replace').read()) for f in glob.glob('/home/agent2/creak-data/sources/*/text.txt') + glob.glob(D + 'sealed-1/*.md') + glob.glob(D + '*.py') + [D + 'referee/part-two/README.md', D + 'referee/reading-report.md', D + 'referee/blind-answers.md']}
parts = t.split('"'); assert len(parts) % 2 == 1, 'an odd number of quotation marks'
runs = [q for q in parts[1::2] if len(q.split()) >= 4]; bad = []
for q in runs:
    nq = norm(q).rstrip('.,;:'); hit = [f.split('/')[-2] if 'sources' in f else f.split('/')[-1] for f, x in texts.items() if nq in x]
    print('%-14s | %s' % ((hit[0] if hit else 'NOT FOUND'), norm(q)[:110]))
    if not hit: bad.append(q)
print('%d runs of four or more words between quotation marks in README.md; %d not accounted for' % (len(runs), len(bad)))
