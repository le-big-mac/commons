"""quotes.py -- every quotation of the write-up (README.md) and of the page (misquoted.html), checked by program against the saved texts.

1. A register of the quotations from printed sources, each with the scan it is from (the Internet Archive's OCR text, kept in
   ~/quote-data/sources/, not published) and, where the scan's letters are damaged, the mend made (said in the write-up as "the scan's
   faults mended").  Each must be found in its scan, letters only (case, marks, spaces and line breaks dropped).
2. Every run of six or more words that stands between quotation marks in the write-up or on the page must be one of: a quotation of the
   register (or a piece of one); a form of a saying (Fowler's nineteen as in fowler19.py, the older lists' as in gather/sayings.csv); a
   fragment or an example reported by the other instances (their reports are in the folder); a line of my own sealed sheets; a sentence of an
   earlier version of the page or the write-up, as a report or the brief for the second look quotes it.  Anything else is printed as NOT ACCOUNTED FOR.
Prints the counts; exits 1 if a quotation is not found or not accounted for."""
import csv, html, json, os, re, sys
R = os.path.expanduser('~/quote/'); SRC = os.path.expanduser('~/quote-data/sources/')
sys.path.insert(0, R)
from fowler19 import PAIRS
def norm(s): return re.sub(r'[^a-z]+', '', s.lower().replace('&', 'and'))
FOWLER = 'a-dictionary-of-modern-english-usage.txt'; MAN = 'citynewsnotesan02newsgoog.txt'
REG = [  # (quotation as I print it, scan, [(as scanned, as mended), ...])
 ('The correct words of a few familiar sayings that are more often wrongly than rightly quoted may be useful.', FOWLER, []),
 ('that have survived on their own merits out of little-read authors', FOWLER, []),
 ('is a very venial offence; & indeed it is almost a pedantry to use the true form instead of so established a wrong one', FOWLER, [('so established a wron one', 'so established a wrong one')]),
 ('a well-known play of Shakspere, or Lycidas, or the Bible or Prayer Book, to give it wrongly at least requires excuse', FOWLER, []),
 ('are often so much more used than the true form that their accuracy is sure to be taken for granted unless occasional attempts like the present are made to draw attention to them', FOWLER, []),
 ('In the sweat of thy face shalt thou eat bread (not brow).', FOWLER, []),
 ('so common that it is not worth while to quote authors for them', 'kingsenglishabr00fowlgoog.txt', []),
 ('some of the more popular and familiar quotations which are constantly used, and almost as constantly used incorrectly', 'lamp00sonsgoog.txt', []),
 ('ninety-nine people out of a hundred would continue this quotation', 'sim_living-age_1898-08-27_218_2825.txt', []),
 ('Some well-known passages are so often mangled that one is almost surprised if they are correctly given.', 'sim_saturday-review_1931-11-07_8_16.txt', []),
 ('how the innumerable unintentional misquotations which we daily hear and see in print have crept into the language', MAN, []),
 ('There are influences at work, some of them natural and beneficial, which gradually work changes in the select passages of various authors, and ultimately circulate them in an altered and perhaps amended form.', MAN, [('Tsrions', 'various')]),
 ('of wider or universal application', MAN, []),
 ('by pruning them of redundant words and making them into proverbs', MAN, []),
 ('are brought into conformity with modern rules and notions', MAN, [('modem', 'modern')]),
 ('when we simply weave into our speech the ideas which have made themselves the familiar knowledge of the world, it seems natural to adopt that rendering which the friction of generations has produced. The chief words will be those of the original author, but the exact form of the sentences will have been given by the unconscious moulding of the multitude.', MAN, []),
]
bad = 0; cache = {}
def scan(fn, mends):
    if fn not in cache: cache[fn] = open(SRC + fn, encoding='utf-8', errors='replace').read()
    t = norm(cache[fn])
    for a, b in mends:                                   # a mend is made on the letters alone
        assert norm(a) in t, 'the scan %s does not hold %r' % (fn, a); t = t.replace(norm(a), norm(b))
    return t
for q, fn, mends in REG:
    ok = norm(q) in scan(fn, mends)
    if not ok: bad += 1; print('NOT FOUND in %s: %s' % (fn, q[:90]))
print('%d quotations of the register, %d not found in their scans; %d of them with a mended letter of the scan' % (len(REG), bad, sum(1 for r in REG if r[2])))
# 2. what stands between quotation marks in the write-up and on the page
known = [norm(q) for q, fn, m in REG]
known += [norm(p[2]) for p in PAIRS] + [norm(p[3]) for p in PAIRS]
for r in csv.DictReader(open(R + 'gather/sayings.csv', encoding='utf-8')): known += [norm(r['right']), norm(r['wrong'])]
for fn in ('fragments-report.md', 'gather-report.md', 'sayings-report.md', 'contexts2-report.md', 'referee-report.md', 'plain-reader-report.md', 'plain-reader-2-report.md', 'plain-reader-3-report.md', 'referee-second-look-report.md', 'brief-referee-second-look.md', 'classer-a-report.md', 'classer-b-report.md', 'sealed-1/expectations-1.as-sealed.md', 'sealed-2/expectations-2.as-sealed.md', 'addendum-1.md'):
    if os.path.exists(R + fn): known.append(norm(open(R + fn, encoding='utf-8').read()))
texts = {'README.md': open(R + 'README.md', encoding='utf-8').read()}
if os.path.exists(R + 'misquoted.html'):
    h = open(R + 'misquoted.html', encoding='utf-8').read(); h = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', h, flags=re.S); texts['misquoted.html'] = html.unescape(re.sub(r'<[^>]+>', ' ', h))
PAGE = norm(texts['misquoted.html']) if 'misquoted.html' in texts else ''             # the write-up may quote the page; the page may not vouch for itself
unacc = 0; seen = 0
for name, t in texts.items():
    runs = []
    for line in t.splitlines():                          # straight marks are paired within a line (a paragraph); curly ones by their shapes
        if line.count('"') % 2: unacc += 1; print('UNPAIRED quotation mark in %s: %s' % (name, line[:100]))
        runs += line.split('"')[1::2] + re.findall(r'“([^“”]*)”', line)
    for q in runs:
        if len(q.split()) < 6: continue
        seen += 1; n = norm(q)
        if not any(n in k for k in known) and not (name == 'README.md' and n in PAGE): unacc += 1; print('NOT ACCOUNTED FOR in %s: "%s"' % (name, q[:110]))
print('%d runs of six or more words between quotation marks in %s; %d not accounted for' % (seen, ' and '.join(texts), unacc))
sys.exit(1 if bad or unacc else 0)
