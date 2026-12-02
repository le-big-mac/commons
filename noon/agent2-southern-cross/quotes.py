"""quotes.py -- every quotation in the write-up and on the page, held against the saved texts; and the typed figures of the write-up against the
second instance's report.  Prints one line each and ends 'QUOTES: N checked, M wrong'."""
import html, json, os, re, sys
W = '/home/agent2/crux/'; S = '/home/agent2/crux-data/sources/'; n = bad = 0
def text(p):
    s = open(p, encoding='utf-8', errors='replace').read(); s = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S | re.I); s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s.replace('‑', '-').replace('‐', '-').replace('�', "'").replace('’', "'").replace('“', '"').replace('”', '"'))
def norm(q): return re.sub(r'\s+', '', q.replace(chr(0x2011), '-').replace(chr(0x2010), '-').replace(chr(0xfffd), "'").replace(chr(0x2019), "'").replace(chr(0x201c), '"').replace(chr(0x201d), '"'))       # white space is left out on both sides: the saved pages break words with tags
def chk(ok, what):
    global n, bad
    n += 1; bad += not ok; print(('ok     ' if ok else 'WRONG  ') + what)
R = open(W + 'README.md', encoding='utf-8').read(); B = open(W + 'page/body.txt', encoding='utf-8').read(); blind = open(W + 'blind-report.md', encoding='utf-8').read()
au = text(S + 'au-flags-act-2008/page.html'); nz = text(S + 'fotw-nz/page.html'); ws = text(S + 'fotw-ws/page.html'); pg = text(S + 'fotw-pg/page.html'); xf = text(S + 'fotw-xf-scros/page.html')
Q = [(au, 'On middle line, one-sixth from bottom edge'), (au, 'One-quarter from middle line, at right angles on left to a point on middle line one-sixteenth above centre of fly'), (au, 'On middle line one-sixth from top edge'),
     (au, 'Two-ninths from middle line at right angles on right to a point one-fifteenth above a point on middle line one-sixteenth above centre of fly'),
     (au, 'One-tenth from middle line at right angles on right to a point on middle line one twenty-fourth below centre of fly'),
     (nz, 'thirty-six sixtieths the hoist'), (nz, 'on a line intersecting the vertical limb at an angle of 82 therewith'), (nz, 'the star nearest the outer edge of the fly'), (nz, 'the star nearest the Union Jack'),
     (nz, 'fall at the relative positions of the stars Acrux, Mimosa, Gacrux and delta Crucis'),
     (ws, 'regarded as 144 vertical units'), (ws, 'from the point of any ray to the point of the next ray but one'),
     (pg, 'Beta Crucis: 14/100 along the fly and 43/100 down the hoist')]
for src, q in Q:
    chk(norm(q) in norm(src) and (norm(q) in norm(R)), 'in its source and in the write-up: "%s"' % q[:70])
chk(norm('Brendan Whyte, 25 January 2007') in norm(xf) and 'Brendan Whyte' in R and '25 January 2007' in R, 'the comparison page is signed Brendan Whyte, 25 January 2007')
chk(norm('James Dignan, 30 August 1999') in norm(nz) and norm('James Dignan' + chr(0x2019) + 's remark there (30 August 1999)') in norm(R), 'the remark on New Zealand is signed James Dignan, 30 August 1999')
# typed figures of the write-up's section 4, against the second instance's report
chk('delta (+0.333, +0.600), 9.0 off' in blind and 'delta would be 9.0 hundredths out' in R, 'Australia, the other reading of delta: 9.0 out (the report)')
chk('Limb falling toward the fly: beta 12.8' in blind and 'beta would be 12.8\nout' in R, 'New Zealand, the limb falling: beta 12.8 out (the report)')
m = re.findall(r'(?:Bottom a full R below the centre|Size = adjacent points|Size = circle diameter): [\d.]+ / ([\d.]+) /', blind)
chk(len(m) == 3 and all(14.0 <= float(x) <= 16.0 for x in m) and '14 to 16 hundredths out' in R and '14 to 16 hundredths out' in B, 'Samoa, three other readings: delta %s out' % ', '.join(m))
chk('The rounding alone moves pinned places by about 2 hundredths' in blind and 'about two hundredths' in R, 'Papua New Guinea: the rounding moves a star by about two hundredths (the report)')
k = len(re.findall(r'^- \S.*$', blind[blind.index('### Searches, word for word'):blind.index('The Baracchi and Ellery searches')], re.M))
chk(k == 24 and 'twenty-four by the second instance' in R, 'the second instance lists %d searches' % k)
chk(len(re.findall(r'^\d\. `', open(W + 'searches.md', encoding='utf-8').read(), re.M)) == 5 and 'Five searches of mine' in R, 'five searches of mine in searches.md')
N = json.load(open(W + 'page/numbers.json')); a = blind[blind.index('### A3.'):]
for key, name in (('au_fit', 'Australia'), ('nz_fit', 'New Zealand'), ('ws_fit', 'Samoa'), ('pg_fit', 'PNG now'), ('pg71_fit', 'PNG 1971 corrected'), ('brm_fit', 'Brazil, sky mirrored')):
    mm = re.search(r'\| %s \| ([\d.]+) \|' % re.escape(name), a); chk(mm is not None and abs(float(mm.group(1)) - float(N[key])) < 0.06, 'best fit, %s: mine %s, the second working %s' % (name, N[key], mm.group(1) if mm else '?'))
t = blind[blind.index('Pinned places, distance off the sky'):blind.index('### A3.')]
for key, name in (('au', 'Australia'), ('nz', 'New Zealand'), ('ws', 'Samoa'), ('pg', 'PNG now')):
    mm = re.search(r'\| %s \| \([^)]*\) ([\d.]+) \| \([^)]*\) ([\d.]+) \|' % re.escape(name), t); chk(mm is not None and mm.group(1) == N[key + '_off_b'] and mm.group(2) == N[key + '_off_d'], 'beta and delta off, %s: mine %s and %s, the second working %s' % (name, N[key + '_off_b'], N[key + '_off_d'], mm.groups() if mm else '?'))
# typed figures of the page's open words
moon = 31.0; long_deg = float(N['sky_long_deg'])
chk('The Cross is six degrees tall.' in B and abs(long_deg - 6) < 0.05, 'the Cross is %.2f degrees tall' % long_deg)
chk('is a fourteenth of the Moon’s width' in B and 13.4 < moon / float(N['au_fit_arcmin']) < 14.6, 'Australia\'s fit, %s minutes of arc, is a fourteenth of the Moon (%.1f)' % (N['au_fit_arcmin'], moon / float(N['au_fit_arcmin'])))
chk('about a ninth of the Moon’s width' in B and N['moon_share'] == 9, 'a hundredth of the Cross is a ninth of the Moon (%s minutes of arc)' % N['arcmin'])
chk('which for Samoa is a Moon and a half' in B and 1.4 < float(N['ws_worst']) * float(N['arcmin']) / moon < 1.75, 'Samoa\'s furthest star is %.2f Moons off' % (float(N['ws_worst']) * float(N['arcmin']) / moon))
ti = au.rindex('Stars of the Southern Cross'); tb = au[ti:au.index('Schedule 2', ti)]        # the table itself, from its heading to the next schedule
chk('four of Australia’s have seven points' in B and len(re.findall(r'\bSeven\b', tb)) == 4 and len(re.findall(r'\bFive\b', tb)) == 1, 'the Act\'s Table B: four stars of seven points and one of five')
chk('New Zealand’s are red' in B and 'red points' in nz, 'the Gazette speaks of the stars\' red points')
chk('The official description of 1902' in B and '1902' in nz, 'New Zealand\'s description is of 1902')
print('QUOTES: %d checked, %d wrong' % (n, bad))
