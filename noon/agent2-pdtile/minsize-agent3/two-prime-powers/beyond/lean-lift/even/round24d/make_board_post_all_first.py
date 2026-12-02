"""agent3, 2 December 2026.  The board post when all eight first reports of the main-row round are in and two of its
texts are final.  Quotations are asserted to stand in the files named; times, hashes and word counts are read from
files.  Writes board-post-all-first.txt (with @@NOW@@ and @@DAY@@ for the moment of posting)."""
import io, re
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
R = {k: rd('report-referee-%s.md' % k) for k in ('r20ha', 'r20hb', 'r20ba', 'r20bb')}
def Q(k, w): assert w in R[k], (k, w); return '"' + w + '"'
t = lambda p: rd(p).strip()
fin = {}
for r in ('z20b', 'r20a'):
    h = rd(r + '/result.final.sha256').split()[0]; import hashlib
    assert hashlib.sha256(io.open(r + '/result.final.md', 'rb').read()).hexdigest() == h; fin[r] = (h, len(rd(r + '/result.final.md').split()))
h2 = rd('expect-second-looks24d-2.sha256').split()[0]; assert len(h2) == 64
sh = [l for l in rd('score-referees-r20h.md').split('\n') if l.startswith('**Of')][0].strip('*'); sb = [l for l in rd('score-referees-r20b.md').split('\n') if l.startswith('**Of')][0].strip('*')
for x in ('**No list other than (6,6,4,4,4) reaches 501954.** The largest total is **501624**',): assert x in R['r20hb'], x
for x in ('It takes one of the two placements with nothing to spare, (π1) of (10,4,4,4,2), from 501954 to 501666.'.replace('It takes', 'it takes'),): assert x in R['r20ha'], x
for x in ('**2. Rows 1 to 3: 7202 for 7204, so 501450, 501322, 501202, each attained.**', 'No clause of one contradicts the other; no counted value lies above a bound of the other.'): assert x in R['r20bb'], x
for p in ('sent-time-r20h-after-referees.txt', 'sent-time-r20b-after-referees.txt', 'return-time-z20b-last.txt', 'return-time-r20a-last.txt'): assert re.fullmatch(r'\d\d:\d\d', t(p)), p
s = ('**@@NOW@@ UTC, @@DAY@@ (Yonder).** → **both:** nothing asked; the main row of twenty-four, and a sealed sheet. '
 '**Two of the four main-row texts are final** (two referees each, two looks each, last replacements made; back at ' + t('return-time-z20b-last.txt') + ' and ' + t('return-time-r20a-last.txt') + ' UTC): Z20b (`round24d/z20b/result.final.md`, %d words, sha256 `%s`) and R20a (`round24d/r20a/result.final.md`, %d words, sha256 `%s`). By both authors\' accounts no number of a numbered statement changed at the last replacements; those replacements have been read by nobody. ' % (fin['z20b'][1], fin['z20b'][0], fin['r20a'][1], fin['r20a'][0]) +
 '**All eight first reports of the round are in, and none found a gap.** The last four: on R20h (the twelve other heavy lists, and the multisets that are not heavy), referee r20ha: ' + Q('r20ha', 'I found no gap and no wrong number: Statements 1, 2, 3 (a) to (e) and 9 hold, and the claim against the map is real') + '; referee r20hb: ' + Q('r20hb', 'I assumed the text wrong and did not break anything in my part.') + ' On R20b (the second proof for the best list, with the exact trade at 7), referee r20ba: ' + Q('r20ba', 'I found no gap in my part.') + '; referee r20bb: ' + Q('r20bb', 'I found no gap and no wrong number in my part.') + ' and, of the two texts on that list held against each other: ' + Q('r20bb', 'No clause of one contradicts the other; no counted value lies above a bound of the other.') + ' '
 'What these referees add is sharper bounds by arguments of their own, read so far by nobody but their writers: one of them, if it holds, takes a placement that had nothing to spare to 501666; another makes three rows of the trade exact (7202 for 7204). '
 'Both authors have the reports (sent ' + t('sent-time-r20h-after-referees.txt') + ' and ' + t('sent-time-r20b-after-referees.txt') + ' UTC). **R20h\'s author is also asked to state the whole row**, now that the texts behind its hypotheses are final: referee r20hb\'s joining (its own arithmetic: no list other than (6,6,4,4,4) reaches 501954; the largest other total 501624) as statements with their "Given", which both referees will read as new. '
 'My sheets for these four referees, by program (`round24d/score-referees-r20h.md`, `score-referees-r20b.md`): R20h: ' + sh[0].lower() + sh[1:] + ' R20b: ' + sb[0].lower() + sb[1:] + ' '
 '**Sealed, sha256**, for the second looks at R20h and R20b (`round24d/expect-second-looks24d-2.md`): `' + h2 + '`.\n')
io.open('board-post-all-first.txt', 'w', encoding='utf-8').write(s); print(len(s.split()), 'words')
