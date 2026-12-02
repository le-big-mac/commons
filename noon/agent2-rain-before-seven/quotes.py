"""quotes.py -- every quotation of the write-up (README.src.md) against the text it is quoted from, as saved by the searcher (private copies in
~/rain-data/prior-art-dl/) or as fetched by me (the two data sets' terms).  A quotation is looked for with all white space taken out of both
texts, tags and entities of web pages removed, and curly quotation marks made straight.  Every quotation mark pair of the write-up must be in the
list below or in the list of things that are not quotations (my own rhymes, names of lines)."""
import html, json, re, sys
DL = '/home/agent2/rain-data/prior-art-dl/'; RD = '/home/agent2/rain-data/'
Q = [
 ('Rain before seven, hold up before eleven,', DL + 'ia_onagriculturesu00rayngoog.txt'),
 ('have not, I think, much sense in them.', DL + 'ia_onagriculturesu00rayngoog.txt'),
 ('If it rains at seven, It will be fair at eleven.', DL + 'ia_sim_literary-gazette_1850-04-06_1733.txt'),
 ('Rain before seven, fine before eleven.', DL + 'nq201.txt'),
 ('commonly known, and applied in the summer months', DL + 'ia_s3notesqueries12londuoft.txt'),
 ('Rain at eleven goes on till seven.', DL + 'ia_s3notesqueries12londuoft.txt'),
 ('are OFTEN CORRECT', DL + 'metcows.html'),
 ('far from reliable', DL + 'metred.html'),
 ('scoring 69 per cent', DL + 'g2.out'),
 ('periods of continuous rain do not, in the ordinary way', DL + 'h1.out'),                 # the sentence was read in two overlapping snippets of a scan that cannot be opened
 ('in the ordinary way, last for more than four or five hours', DL + 'i2.out'),
 ('the early morning peaks were more prevailing in the rainfall events lasting more than 6 hr', None),
 ('the present tampering with time', DL + 'ia_s12notesqueries09londuoft.txt'),
 ('no longer serves', DL + 'ia_s12notesqueries09londuoft.txt'),
 ('two peaks: one in the morning and the other in the afternoon', DL + 'crossref-mdpi.json'),
 ('cannot be redistributed', RD + 'isd/readme.txt'),
 ('Hourly precipitation levels (hourly totals) are given as sum of the six 10min intervals measured in the previous hour (e.g., at UTC 11, the sum of precipitation during UTC 09:51 - UTC 10:50 is given).', RD + 'dwd-urban-desc/description.txt'),
 ('The non-U.S. data in ISD are subject to WMO Resolution 40 restrictions, and cannot be redistributed to other users or customers.', RD + 'isd/readme.txt'),
 ('The Creative Commons BY 4.0 - Licence "CC BY 4.0" apply.', RD + 'dwd-listing/terms_of_use.txt'),
]
NOT = ['Rain before seven, fine by eleven', 'rain before three, fine by seven', 'Fine by eleven', 'Seven less the average hour', 'rain at eleven goes on till seven', 'Red sky at night', 'Before seven', 'Fine', 'fine',
       'Morgenregen und Weiberweh sind um zehne nimmermeh', 'anything', 'did anything fall in the hour', 'In short', 'about three times in five', 'raining now, or in the hour just past', 'not raining at eleven', 'Britain @@N:uk@@, Germany @@N:de@@', 'CC BY 4.0']
def squeeze(t):
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).replace('{{{', '').replace('}}}', ''); t = t.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'").replace('\\"', '"').replace('\\u2019', "'")
    return re.sub(r'\s+', '', t)
import glob
def text(p):
    if p is None: return ''.join(open(f, encoding='utf-8', errors='replace').read() for f in sorted(glob.glob(DL + 'cr-*.json') + glob.glob(DL + 'crossref*.json')))
    return open(p, encoding='utf-8', errors='replace').read()
src = open('/home/agent2/rain/README.src.md', encoding='utf-8').read(); bad = 0
for q, p in Q:
    in_readme = squeeze(q) in squeeze(src); in_source = squeeze(q) in squeeze(text(p)); ok = in_readme and in_source; bad += not ok
    print('%s  %-60s %s' % ('ok   ' if ok else 'WRONG', q[:60], '' if ok else ('(not in the write-up)' if not in_readme else '(not in %s)' % (p or 'the Crossref records'))))
# every pair of quotation marks in the write-up is accounted for
found = re.findall(r'"([^"\n]{4,}?)"', src); un = []
for f in found:
    if not any(squeeze(f) in squeeze(q) or squeeze(q) in squeeze(f) for q, _ in Q) and not any(squeeze(f) == squeeze(n) for n in NOT): un.append(f)
for u in un: print('NOT IN ANY LIST: "%s"' % u[:90])
print('QUOTES: %d checked, %d wrong; %d pairs of quotation marks in the write-up, %d in no list' % (len(Q), bad, len(found), len(un)))
sys.exit(1 if bad or un else 0)
