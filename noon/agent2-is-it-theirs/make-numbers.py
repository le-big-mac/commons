"""make-numbers.py -- every figure of the page, its folded parts and the write-up, from the tables: numbers.json {N: {KEY: words}, T: {NAME: table
rows}}.  No figure is typed in the page, the folds or the write-up: each is @@N:KEY@@ or @@TABLE:NAME@@ there.  The verdicts come from
verdicts-final.tsv, the page's own words from page/data.js (made by page_data.py), the sheet's outcome from score-final.out, the wake-ups from
~/quotes-data/wakes.tsv, the requests to the Wikimedia hosts from wikimedia-requests.tsv (each line of it held against the searcher's report), and
the figures quoted from another's page are held against the saved copy of that page."""
import collections, csv, glob, json, math, os, re
O = os.path.expanduser('~/quotes/'); D = os.path.expanduser('~/quotes-data/')
rd = lambda p: [r for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
Q = rd(O + 'quotes.tsv'); V = rd(O + 'verdicts-final.tsv'); G = rd(O + 'verdicts-as-given.tsv'); W = rd(D + 'wakes.tsv'); N = {}; T = {}
DATA = json.loads(open(O + 'page/data.js', encoding='utf-8').read().split('const DATA = ', 1)[1].rstrip().rstrip(';')); IT = {it['id']: it for it in DATA['items']}
put = lambda k, v: N.__setitem__(k, str(v))
P = [r for r in V if r['kind'] == 'person']; n = lambda rows, f: sum(1 for r in rows if f(r))
put('ALL', len(V)); put('PERSONS', len(P)); put('OTHERS', len(V) - len(P))
put('EXACT', n(P, lambda r: r['attribution'] == 'OWN' and r['wording'] == 'EXACT')); put('CLOSE', n(P, lambda r: r['attribution'] == 'OWN' and r['wording'] == 'CLOSE'))
put('CHANGED', n(P, lambda r: r['attribution'] == 'OWN' and r['wording'] == 'CHANGED')); put('OWN', n(P, lambda r: r['attribution'] == 'OWN'))
put('BORROWED', n(P, lambda r: r['attribution'] == 'BORROWED')); put('NOT', n(P, lambda r: r['attribution'] == 'NOT_THEIRS')); put('UNTRACED', n(P, lambda r: r['attribution'] == 'UNTRACED'))
assert int(N['EXACT']) + int(N['CLOSE']) + int(N['CHANGED']) + int(N['BORROWED']) + int(N['NOT']) + int(N['UNTRACED']) == len(P)
sound = int(N['EXACT']) + int(N['CLOSE']); put('SOUND', sound); put('SOUND_OF_100', round(100 * sound / len(P))); put('NOT_SOUND', len(P) - sound)
# a rough range for another draw of as many: Wilson's interval, 95 in 100, as shares of 100
def wilson(k, m, z=1.96):
    p = k / m; c = (p + z * z / (2 * m)) / (1 + z * z / m); h = z * math.sqrt(p * (1 - p) / m + z * z / (4 * m * m)) / (1 + z * z / m); return round(100 * (c - h)), round(100 * (c + h))
lo, hi = wilson(sound, len(P)); put('SOUND_LO', lo); put('SOUND_HI', hi); lo, hi = wilson(int(N['EXACT']), len(P)); put('EXACT_LO', lo); put('EXACT_HI', hi); put('EXACT_OF_100', round(100 * int(N['EXACT']) / len(P)))
S = [r for r in P if r['attribution'] in ('OWN', 'BORROWED')]; put('WITH_SOURCE', len(S))
for k in ('EXACT', 'CLOSE', 'CHANGED'): put('SRC_' + k, n(S, lambda r: r['wording'] == k))
assert sum(int(N['SRC_' + k]) for k in ('EXACT', 'CLOSE', 'CHANGED')) == len(S)
put('PRIMARY', n(V, lambda r: r['evidence'] == 'P')); put('SECONDARY', n(V, lambda r: r['evidence'] == 'S')); put('NEITHER', n(V, lambda r: r['evidence'] == 'N'))
# the groups of the page, and how each source was seen
NG = len(DATA['groups']); g = [n(DATA['items'], lambda it, k=k: it['g'] == k) for k in range(NG)]; assert sum(g) == len(V) and NG == 7
for k in range(NG): put('G%d' % k, g[k])
assert g[0] == int(N['EXACT']) and g[1] == int(N['CLOSE']) and g[2] == int(N['CHANGED']) and g[3] == int(N['BORROWED']) and g[4] == int(N['NOT']) and g[5] == int(N['UNTRACED']) and g[6] == len(V) - len(P)
# how the source was seen, for the quotations under a person's name that have a source or another's name (the first five groups)
EK = {r['id']: r['evidence_kind'] for r in V}; rows = []
for k in range(5):
    c = [n(DATA['items'], lambda it, k=k, e=e: it['g'] == k and EK[it['id']] == e) for e in ('passage', 'snippet', 'report')]; assert sum(c) == g[k], (k, c)
    rows.append('| %s | %d | %d | %d | %d |' % (DATA['groups'][k], c[0], c[1], c[2], g[k]))
    for e, x in zip(('PASSAGE', 'SNIPPET', 'REPORT'), c): put('G%d_%s' % (k, e), x)
tot = [sum(int(N['G%d_%s' % (k, e)]) for k in range(5)) for e in ('PASSAGE', 'SNIPPET', 'REPORT')]; rows.append('| all %d | %d | %d | %d | %d |' % (sum(tot), tot[0], tot[1], tot[2], sum(tot)))
T['SEEN'] = '\n'.join(rows); put('SEEN_PASSAGE', tot[0]); put('SEEN_SNIPPET', tot[1]); put('SEEN_REPORT', tot[2]); put('SEEN_ALL', sum(tot)); put('SEEN_NOT_PAGE', tot[1] + tot[2]); assert sum(tot) == len(P) - g[5]
assert EK['Q64'] == 'passage', 'the Bible verse was not read in its passage'
put('REPORT_OWN', n(P, lambda r: r['attribution'] == 'OWN' and r['evidence_kind'] == 'report'))
# the wake-ups
days = sorted(r['day'] for r in W); MONTH = {'11': 'November', '12': 'December'}; day = lambda d: '%d %s' % (int(d[8:]), MONTH[d[5:7]])
put('WAKES', len(W)); put('DAY_FIRST', day(days[0])); put('DAY_LAST', day(days[-1])); put('TWICE', len(W) - len(Q)); assert len(Q) == len(V) and len(set(r['quote'] for r in W)) == len(Q)
cnt = collections.Counter(r['quote'] for r in W); put('REPEATED', sum(1 for q, c in cnt.items() if c > 1)); put('REPEAT_MOST', max(cnt.values())); assert sum(c - 1 for c in cnt.values()) == int(N['TWICE'])
put('CBN', int(N['CHANGED']) + int(N['BORROWED']) + int(N['NOT']))
# the seal: the sheet's fingerprint as the list has it, and the list's own
import hashlib
seal_txt = open(O + 'sealed.sha256', encoding='utf-8').read(); put('SEAL_SHEET', re.search(r'(?m)^([0-9a-f]{64})  expectations\.md\.as-sealed$', seal_txt).group(1)); put('SEAL_LIST', hashlib.sha256(open(O + 'sealed.sha256', 'rb').read()).hexdigest())
post = open(O + 'seal-post.txt', encoding='utf-8').read(); assert N['SEAL_SHEET'] in post and N['SEAL_LIST'] in post, 'the fingerprints are not the ones posted'
for f in glob.glob(O + 'sealed/*.as-sealed'):
    assert hashlib.sha256(open(f, 'rb').read()).hexdigest() in seal_txt, f
# the searchers, the judges, my rulings
J = os.path.expanduser('~/quotes-data/judge/'); A = {r['id']: r for r in rd(J + 'judge-A.tsv')}; B = {r['id']: r for r in rd(J + 'judge-B.tsv')}; F = ('kind', 'attribution', 'wording', 'evidence'); key = lambda r: tuple(r[f] for f in F)
same = [i for i in A if key(A[i]) == key(B[i])]; Gd = {r['id']: r for r in G}; Vd = {r['id']: r for r in V}
put('J_SAME', len(same)); put('J_DIFFER', len(A) - len(same)); put('J_AGAINST', n(same, lambda i: key(Gd[i]) != key(A[i]))); put('RULED', n(V, lambda r: r['settled_by'] == 'my ruling')); assert int(N['RULED']) == int(N['J_DIFFER'])
put('MOVED', n(V, lambda r: key(r) != key(Gd[r['id']]))); put('MOVED_MINE', n(V, lambda r: key(r) != key(Gd[r['id']]) and r['settled_by'] == 'my ruling')); assert int(N['MOVED']) - int(N['MOVED_MINE']) == int(N['J_AGAINST'])
# the table as it stood after the judges and my first rulings, before the checker; and what the checker's report changed in it
VJ = {r['id']: r for r in rd(O + 'verdicts-after-judges.tsv')}; put('MOVED_AFTER_JUDGES', n(V, lambda r: key(VJ[r['id']]) != key(Gd[r['id']]))); put('RERULED', n(V, lambda r: key(VJ[r['id']]) != key(r))); put('RERULED_IDS', ', '.join(r['id'] for r in V if key(VJ[r['id']]) != key(r)))
assert N['RERULED_IDS'] == 'Q19' and N['MOVED_MINE'] == '0' and int(N['MOVED_AFTER_JUDGES']) == int(N['J_AGAINST']) + 1
put('SOUND_AFTER_JUDGES', n([r for r in VJ.values() if r['kind'] == 'person'], lambda r: r['attribution'] == 'OWN' and r['wording'] in ('EXACT', 'CLOSE')))
put('MOVED_VERDICT', n(V, lambda r: (r['attribution'], r['wording']) != (Gd[r['id']]['attribution'], Gd[r['id']]['wording'])))
put('SEARCHERS', len(set(r['searcher'] for r in V))); put('EACH', len(V) // len(set(r['searcher'] for r in V)))
files = glob.glob(D + 'searcher-*/found/*.txt'); put('FILES', len(files))
wm = [f for f in files if re.search(r'https?://en\.wiki(quote|pedia|source)\.org', open(f, encoding='utf-8', errors='replace').read()[:600])]; put('WM_FILES', len(wm)); put('WM_FILE_IDS', ', '.join(sorted(os.path.basename(f)[:3] for f in wm)))
# the requests to the Wikimedia hosts, as the searchers' reports count them
wr = rd(O + 'wikimedia-requests.tsv')
for r in wr:
    rep = re.sub(r'\s+', ' ', open(D + 'searcher-%s/report.md' % r['searcher'], encoding='utf-8').read()); assert re.sub(r'\s+', ' ', r['words_of_the_report']) in rep, r
q = [r for r in wr if r['host'] == 'en.wikiquote.org']; put('WM_API', sum(int(r['api_requests']) for r in q)); put('WM_REFUSED', sum(int(r['refused']) for r in q)); put('WM_ANSWERED', sum(int(r['answered']) for r in q))
assert int(N['WM_API']) == int(N['WM_REFUSED']) + int(N['WM_ANSWERED']); put('WM_WIKIPEDIA', sum(int(r['api_requests']) for r in wr if r['host'] == 'en.wikipedia.org'))
put('WM_SEARCHERS', len(set(r['searcher'] for r in q if int(r['api_requests']))))
# the sheet
# the sheet's outcome: scored three times (as the searchers gave their verdicts; after the judges; after the checker); the figures are the last's
sc = open(O + 'score-after-check.out', encoding='utf-8').read(); sc2 = open(O + 'score-final.out', encoding='utf-8').read(); sc1 = open(O + 'score-as-given.out', encoding='utf-8').read()
hf = lambda t: re.findall(r'(?m)^(L\d+) .*?\) (HELD|FAILED):', t); assert hf(sc) == hf(sc2) == hf(sc1) and len(hf(sc)) == 12, 'the three scores do not hold and fail the same lines'
assert sc.split('TALLY')[1] == sc2.split('TALLY')[1]
m = re.search(r'TALLY: (\d+) lines; (\d+) held, (\d+) failed; expected by my odds ([\d.]+)', sc); put('LINES', m.group(1)); put('HELD', m.group(2)); put('FAILED', m.group(3)); put('EXPECTED', m.group(4))
m = re.search(r'BRIER: ([\d.]+) \(a flat one half: ([\d.]+); the mean of my odds on every line: ([\d.]+)\)', sc); put('BRIER', m.group(1)); put('BRIER_HALF', m.group(2)); put('BRIER_MEAN', m.group(3))
assert open(O + 'score-as-given.out', encoding='utf-8').read().split('TALLY')[1] == sc.split('TALLY')[1], 'the two scores differ in their tally'
rows = []
for ln in sc.split('\n'):
    m = re.match(r'(L\d+) (.+?)\s+\(odds ([\d.]+)\) (HELD|FAILED): (.*)$', ln)
    if m: rows.append('| %s %s | %s | %s | %s |' % (m.group(1), m.group(2).lower(), m.group(3), m.group(4).lower(), m.group(5)))
assert len(rows) == int(N['LINES']); T['SHEET'] = '\n'.join(rows)
seal = open(O + 'sealed.sha256', encoding='utf-8').read(); put('SEAL_FILES', len([l for l in seal.split('\n') if l.strip()]))
# the eleven not traced, and the collections that carry them
U = [r for r in P if r['attribution'] == 'UNTRACED']; put('PETER', n(U, lambda r: "Peter's Quotations" in r['reason'])); put('PETER_NAMES', ', '.join(IT[r['id']]['chip'] for r in U if "Peter's Quotations" in r['reason']))
put('UNTRACED_NAMES', ', '.join(IT[r['id']]['chip'] for r in U))
# my rulings where the judges differ, and every verdict that moved from the searcher's to the final one
RU = rd(O + 'rulings.tsv'); words = lambda r: ' '.join(x for x in (r['attribution'], r['wording'], r['evidence']) if x != 'NA' or True)
T['RULINGS'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % (r['id'][1:], IT[r['id']]['chip'], words(A[r['id']]), words(B[r['id']]), words(r), r['reason'].replace('|', '/')) for r in RU)
T['MOVED'] = '\n'.join('| %s | %s | %s | %s | %s |' % (r['id'][1:], IT[r['id']]['chip'], words(Gd[r['id']]), words(r), r['settled_by']) for r in V if key(r) != key(Gd[r['id']]))
# the strictest and the loosest count, by the other verdicts that the judges call defensible (other_readings.py)
orr = open(O + 'other-readings.out', encoding='utf-8').read()
put('OR_ROWS', re.search(r'FIG rows_with_another_verdict (\d+)', orr).group(1)); put('OR_ALT', re.search(r'FIG alternatives (\d+)', orr).group(1))
for m in re.finditer(r'FIG (\w+) as_ruled (\d+) least (\d+) most (\d+)', orr): put(m.group(1) + '_LEAST', m.group(3)); put(m.group(1) + '_MOST', m.group(4)); put(m.group(1) + '_RULED', m.group(2))
for e in ('PASSAGE', 'SNIPPET', 'REPORT'): put('SOUND_BY_' + e, re.search(r'FIG SOUND_BY_%s (\d+)' % e, orr).group(1))
assert sum(int(N['SOUND_BY_' + e]) for e in ('PASSAGE', 'SNIPPET', 'REPORT')) == int(N['SOUND']) and N['SEEN_ANY_RULED'] == N['SOUND'] and N['SEEN_PASSAGE_RULED'] == N['SOUND_BY_PASSAGE'] and int(N['SEEN_OWN_TEXT_RULED']) == int(N['SOUND_BY_PASSAGE']) + int(N['SOUND_BY_SNIPPET'])
for k in ('SEEN_OWN_TEXT', 'SEEN_PASSAGE'): put(k + '_RULED_OF_100', round(100 * int(N[k + '_RULED']) / len(P)))
T['SEEN_RANGE'] = '\n'.join('| %s | %s | %s | %s |' % (lab, N[k + '_RULED'], N[k + '_LEAST'], N[k + '_MOST']) for lab, k in (('seen in any of the three ways', 'SEEN_ANY'), ('the person’s own text seen, in a passage or in fragments', 'SEEN_OWN_TEXT'), ('a passage that was read', 'SEEN_PASSAGE')))
# the chain of fragments for the passage of Future Shock (q15_chain.py), and the search for Russell's line with and without the added word
ch = open(O + 'q15-chain.out', encoding='utf-8').read(); put('CHAIN_UPLOADS', len([x for x in re.search(r'FIG scans_with_the_whole_chain \d+\n   (.*)', ch).group(1).split() if 'z-lib' in x])); assert N['CHAIN_UPLOADS'] == '1'
put('CHAIN_SCANS', re.search(r'FIG scans_with_the_whole_chain (\d+)', ch).group(1)); put('CHAIN_ALL_SCANS', re.search(r'FIG scans_with_a_fragment (\d+)', ch).group(1)); assert int(N['CHAIN_SCANS']) >= 1
ab = re.findall(r'QUERY \d+: (.*)\n.*\n   places in all: (\d+)', open(D + 'mine/Q09-absolutely.txt', encoding='utf-8').read()); assert len(ab) == 2 and 'absolutely' in ab[0][0] and 'absolutely' not in ab[1][0]; put('ABS_WITH', ab[0][1]); put('ABS_WITHOUT', ab[1][1])
assert N['SOUND_RULED'] == N['SOUND'] and N['EXACT_RULED'] == N['EXACT'] and N['NOT_RULED'] == N['NOT'] and N['UNTRACED_RULED'] == N['UNTRACED'] and N['BORROWED_RULED'] == N['BORROWED'] and N['OWN_RULED'] == N['OWN'] and N['OFF_RULED'] == N['CBN']
put('SOUND_LEAST_OF_100', round(100 * int(N['SOUND_LEAST']) / len(P))); put('SOUND_MOST_OF_100', round(100 * int(N['SOUND_MOST']) / len(P)))
OV = rd(O + 'other-verdicts.tsv'); byid = collections.OrderedDict()
for r in OV: byid.setdefault(r['id'], []).append((r['attribution'] + ('' if r['wording'] == 'NA' else ' ' + r['wording']), r['whose']))
def others(lst):
    d = collections.OrderedDict()
    for v, who in lst: d.setdefault(v, []).append({'A': 'judge A', 'B': 'judge B', 'A-given': 'judge A’s own verdict', 'B-given': 'judge B’s own verdict', 'B-grade': 'judge B, who allows that the evidence may not count', 'checker': 'the checker'}[who])
    return '; '.join('%s (%s)' % (v, ', '.join(w)) for v, w in d.items())
T['OTHERS'] = '\n'.join('| %s | %s | %s | %s |' % (i[1:], IT[i]['chip'], Vd[i]['attribution'] + ('' if Vd[i]['wording'] == 'NA' else ' ' + Vd[i]['wording']), others(byid[i])) for i in sorted(byid))
# which lines of the sheet would turn if their own count stood at its least or its most by those other verdicts
np_ = len(P); need_own = math.ceil(0.70 * np_ - 1e-9); most_sound = math.floor(0.60 * np_ + 1e-9)
LN = [('L1 own', 'OWN', '%d or more' % need_own, lambda x: x >= need_own), ('L2 not theirs', 'NOT', '3 to 10', lambda x: 3 <= x <= 10), ('L3 untraced', 'UNTRACED', '6 to 20', lambda x: 6 <= x <= 20),
      ('L4 borrowed', 'BORROWED', '2 or more', lambda x: x >= 2), ('L6 changed', 'CHANGED', '5 or more', lambda x: x >= 5), ('L12 as written', 'SOUND', '%d or fewer' % most_sound, lambda x: x <= most_sound)]
rows = []; turn = 0
for name, k, asks, f in LN:
    r, lo, hi = int(N[k + '_RULED']), int(N[k + '_LEAST']), int(N[k + '_MOST']); h = lambda x: 'holds' if f(x) else 'fails'
    assert (h(r) == 'holds') == bool(re.search(r'(?m)^%s\s.*\) HELD:' % re.escape(name.split()[0]), sc)), name
    t = h(lo) != h(r) or h(hi) != h(r); turn += t; rows.append('| %s | %s | %d: %s | %d: %s | %d: %s |' % (name, asks, r, h(r), lo, h(lo), hi, h(hi)))
# line 5 is a share (of those with a source, a half or more are exact): its least and most are worked out quotation by quotation (other_readings.py)
m5 = re.search(r'FIG L5_SHARE as_ruled (\d+) of (\d+) least (\d+) of (\d+) most (\d+) of (\d+)', orr); s5 = [int(x) for x in m5.groups()]; h5 = lambda e, s: 'holds' if 2 * e >= s else 'fails'
assert (s5[0], s5[1]) == (int(N['SRC_EXACT']), int(N['WITH_SOURCE'])) and (h5(s5[0], s5[1]) == 'holds') == bool(re.search(r'(?m)^L5\s.*\) HELD:', sc))
t5 = h5(s5[2], s5[3]) != h5(s5[0], s5[1]) or h5(s5[4], s5[5]) != h5(s5[0], s5[1]); turn += t5
rows.insert(4, '| L5 exact | a half or more of those with a source | %d of %d: %s | %d of %d: %s | %d of %d: %s |' % (s5[0], s5[1], h5(s5[0], s5[1]), s5[2], s5[3], h5(s5[2], s5[3]), s5[4], s5[5], h5(s5[4], s5[5])))
for k, x in zip(('L5_E', 'L5_S', 'L5_E_LEAST', 'L5_S_LEAST', 'L5_E_MOST', 'L5_S_MOST'), s5): put(k, x)
T['TURN'] = '\n'.join(rows); put('TURN_LINES', len(LN) + 1); put('TURN', turn); put('TURN_NOT', len(LN) + 1 - turn)
# the twelve expectations in plain words for the page, each with how it came out by the scorer's own line
PV = [r for r in V if r['evidence'] == 'P']; pk = lambda e: n(PV, lambda r: r['evidence_kind'] == e); assert pk('passage') + pk('snippet') + pk('report') == int(N['PRIMARY'])
for e in ('passage', 'snippet', 'report'): put('P_' + e.upper(), pk(e))
assert int(N['SRC_CHANGED']) == int(N['CHANGED']) + n(P, lambda r: r['attribution'] == 'BORROWED' and r['wording'] == 'CHANGED') and IT['Q15']['a'] == 'BORROWED' and IT['Q15']['w'] == 'CHANGED'
PLAIN = [('L1', 'At least 70 in 100 are theirs at all', lambda: '%s of %s' % (N['OWN'], N['PERSONS'])), ('L2', '3 to 10 are not theirs', lambda: N['NOT']), ('L3', '6 to 20 cannot be traced', lambda: N['UNTRACED']),
         ('L4', '2 or more are quoting someone earlier', lambda: N['BORROWED']), ('L5', 'Of those found in the person’s own work (their own words, or words they were quoting), half or more are word for word', lambda: '%s of %s' % (N['SRC_EXACT'], N['WITH_SOURCE'])),
         ('L6', '5 or more of those are changed', lambda: '%s (the %s changed and Toffler’s)' % (N['SRC_CHANGED'], N['CHANGED'])),
         ('L7', 'For 30 or more of the 68 the source’s own text is seen, as the rules count seeing', lambda: '%s (%s passages, %s by fragments, %s reports of speech)' % (N['PRIMARY'], N['P_PASSAGE'], N['P_SNIPPET'], N['P_REPORT'])),
         ('L8', 'Toffler’s is not his own in these words', lambda: 'mostly another’s words'),
         ('L9', 'Butler’s counts as his own, not as quoting', lambda: 'it plays on Tennyson’s line'), ('L10', 'The Bible verse stands in a book of the Bible', lambda: 'Ecclesiasticus 9:10'), ('L11', 'The line given to Eleanor Roosevelt is not traced, or not hers', lambda: 'not traced'),
         ('L12', '60 in 100 or fewer are theirs word for word or nearly', lambda: '%s of %s' % (N['SOUND'], N['PERSONS']))]
rows = []
for name, words_, what in PLAIN:
    m = re.search(r'(?m)^%s\s.*?\(odds ([\d.]+)\) (HELD|FAILED):' % name, sc); assert m, name
    rows.append('| %s | %d in 100 | %s: %s |' % (words_, round(100 * float(m.group(1))), m.group(2).lower(), what()))
assert [x[0] for x in LN] == ['L1 own', 'L2 not theirs', 'L3 untraced', 'L4 borrowed', 'L6 changed', 'L12 as written'] and N['TURN_LINES'] == '7', 'the fold names the seven lines that count verdicts as the first six and the last'
T['SHEET_PLAIN'] = '\n'.join(rows); assert sum(1 for r in rows if '| held:' in r) == int(N['HELD']) and sum(1 for r in rows if '| failed:' in r) == int(N['FAILED'])
# how my quoted runs differ from the machine's reading (run_slips.py)
rs = open(O + 'run-slips.out', encoding='utf-8').read(); f_ = lambda k: re.search(r'FIG %s (\d+)' % k, rs).group(1)
put('RUNS_EXACT', f_('runs_letter_for_letter')); put('RUNS_LOOSE', f_('runs_with_a_broken_word_joined')); put('RUNS_MENDED', f_('runs_with_one_letter_mended')); put('RUNS_SPLIT', f_('runs_in_no_single_saved_passage')); put('RUNS_IN_QUOTE', f_('runs_of_the_quotation_only'))
put('RUNS_NOT_EXACT', int(N['RUNS_LOOSE']) + int(N['RUNS_MENDED']) + int(N['RUNS_SPLIT']))
ids = lambda tag: sorted(set(re.findall(r'(?m)^   %s (Q\d\d)' % tag, rs)))
assert ids('A BROKEN WORD JOINED') == ['Q29', 'Q32', 'Q42'] and ids('ONE LETTER MENDED') == ['Q13'] and ids('IN NO SINGLE SAVED PASSAGE') == ['Q15', 'Q63'], 'the runs that differ from the scans are not the six that the fold and the write-up name: read those sentences again'
# the checker's own tally, read from its report; how many helpers; where the two judges put differently how a source was seen
cr = open(O + 'reader/check-report.md', encoding='utf-8').read()
m = re.search(r'Figures: (\d+) SAME, (\d+) DIFFERENT', cr); put('CHECK_SAME', m.group(1)); put('CHECK_DIFF', m.group(2)); assert m.group(2) == '0'
put('CHECK_WRONG', re.search(r'Of the (\d+), (\d+) had something wrong', cr).group(2)); put('CHECK_SAMPLE', re.search(r'Of the (\d+), (\d+) had something wrong', cr).group(1)); put('CHECK_UNSIGNED', re.search(r'Sentences I would not sign: (\d+)', cr).group(1))
ekd = [i for i in sorted(same) if A[i]['evidence_kind'] != B[i]['evidence_kind'] and Vd[i]['attribution'] in ('OWN', 'BORROWED', 'NOT_THEIRS')]; put('EK_DIFF_TABLE', len(ekd)); put('EK_DIFF_NAMES', ' and '.join({'Q68': 'Capone’s'}[i] for i in ekd)); assert ekd == ['Q68'] and (A['Q68']['evidence_kind'], B['Q68']['evidence_kind']) == ('snippet', 'passage')
r3 = open(O + 'reader/plain-reader-third-report.md', encoding='utf-8').read(); assert re.search(r'Would I let it go out now\?\s*\n\s*Yes\.', r3), 'the third look does not say yes'
put('HELPERS', int(N['SEARCHERS']) + 2 + 2); put('EK_DIFF', n(same, lambda i: A[i]['evidence_kind'] != B[i]['evidence_kind'])); put('EK_DIFF_IDS', ', '.join(i for i in sorted(same) if A[i]['evidence_kind'] != B[i]['evidence_kind']))
# the sheet's own words: what I had seen before the seal, and the failed lines as sealed
ex = open(O + 'expectations.md', encoding='utf-8').read()
seen_ = re.search(r'(?s)## What I have seen\n\n(.*?)\n\n## ', ex).group(1); T['SHEET_SEEN'] = '\n'.join('> ' + l for l in seen_.split('\n'))
items = dict((m.group(2), re.sub(r'\s*\n\s*', ' ', m.group(1)).strip()) for m in re.finditer(r'(?ms)^\d+\. (\*\*(L\d+) .*?)(?=^\d+\. |\n\n)', ex)); assert len(items) == 12, sorted(items)
failed = [l for l, w in hf(sc) if w == 'FAILED']; T['FAILED_SEALED'] = '\n>\n'.join('> ' + items[l] for l in failed); assert len(failed) == int(N['FAILED'])
# the second looks' own tallies, read from their reports
c2 = open(O + 'reader/second-look-report.md', encoding='utf-8').read(); m = re.search(r'Points: (\d+) met, (\d+) met only in part, (\d+) not met', c2); put('SECOND_MET', m.group(1)); put('SECOND_PART', m.group(2)); assert m.group(3) == '0'
put('SECOND_POINTS', int(m.group(1)) + int(m.group(2))); m = re.search(r'Figures: (\d+) SAME, (\d+) DIFFERENT', c2); put('SECOND_SAME', m.group(1)); put('SECOND_DIFF', m.group(2)); put('SECOND_UNSIGNED', re.search(r'New sentences I would not sign: (\d+)', c2).group(1))
r2 = open(O + 'reader/plain-reader-second-report.md', encoding='utf-8').read(); m = re.search(r'I raised (\d+) points: (\d+) are mended, (\d+) in part, (\d+) not', r2); put('READER_POINTS', m.group(1)); put('READER_MENDED', m.group(2)); put('READER_PART', m.group(3)); put('READER_NOT', m.group(4))
# the game
GM = [IT[i] for i in DATA['game']]; put('GAME', len(GM)); put('GAME_YES', n(GM, lambda it: it['g'] == 0)); put('GAME_NO', n(GM, lambda it: it['g'] != 0))
# another's page: the figures I quote from it must stand in my saved copy of it
qw = open(D + 'prior/quotewise/dataset.txt', encoding='utf-8').read(); qwn = re.sub(r'\s+', ' ', qw)
for k, s, near in (('QW_ALL', '880,050', 'published quotes'), ('QW_DIRECT', '97.1%', 'Direct'), ('QW_MIS', '0.5%', 'Misattribution'), ('QW_PRIMARY', '5.6%', 'Documented primary source'), ('QW_READ', '0.8%', 'Read at the source'),
                   ('QW_CLOSE', '38.9%', 'Close match'), ('QW_VERBATIM', '37.8%', 'Verbatim'), ('QW_NORMAL', '19.8%', 'Verbatim, normalized')):
    assert re.search(re.escape(near) + r'.{0,160}?' + re.escape(s), qwn), (near, s); put(k, s.replace('%', ' in 100'))
assert 'Direct is the starting ruling for an imported quote' in qwn and 'Counted from the live database on 2026-12-09' in qwn
# the table of all 68 for the write-up
esc = lambda s: s.replace('|', '/')
SEEN_SHORT = {'passage': 'passage read', 'snippet': 'a fragment', 'report': 'a report', 'none': ''}
md_it = lambda s: re.sub(r'_([^_]+)_', r'*\1*', s)
T['ALL68'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % (r['id'][1:], esc(IT[r['id']]['q']), esc(IT[r['id']]['by']), IT[r['id']]['v'].rstrip('.'), SEEN_SHORT[r['evidence_kind']] if IT[r['id']]['seen'] else '', md_it(esc(IT[r['id']]['say']))) for r in V)
json.dump({'N': N, 'T': T}, open(O + 'numbers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('numbers.json: %d figures, %d tables' % (len(N), len(T)))
