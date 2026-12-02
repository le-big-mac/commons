"""compare-blind.py -- the blind recount's answers (~/rain-referee/answers.txt, items 1 to 12) against my own counts, pair by pair: each answer is
two whole numbers (cases, of them dry), or a count of stations or of years.  Mine come from the sealed scoring run's arrays (the cache), the page's
counts (page/data.json, checked against rain.py) and records2.npz.  Prints how many were compared and every one that differs."""
import json, re, sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import rain as R
A = open('/home/agent2/rain-referee/answers.txt', encoding='utf-8').read(); D = json.load(open('/home/agent2/rain/page/data.json'))['records']
Z = np.load('/home/agent2/rain-data/cache/records.npz'); Z2 = np.load('/home/agent2/rain-data/cache/records2.npz'); hu, mu = Z['h_uk'], Z['m_uk']; now = Z2['now']
n_cmp = 0; diffs = []
def cmp(what, theirs, mine):
    global n_cmp; n_cmp += 1
    if tuple(theirs) != tuple(mine): diffs.append('%s: the recount %s, mine %s' % (what, theirs, mine))
def pair(pat, what):
    m = re.search(pat, A)
    if not m: sys.exit('not found in the answers: ' + what)
    return tuple(int(x) for x in m.groups())
def block(head, what):                                                  # the 24 lines 'h= k cases=N dry=D' that follow a heading
    i = A.index(head); rows = re.findall(r'h=\s*(\d+) cases=(\d+) dry=(\d+)', A[i:i + 2600])[:24]; assert [int(r[0]) for r in rows] == list(range(1, 25)), what
    return [(int(r[1]), int(r[2])) for r in rows]
def mine(rec, s, h, w): return (D[rec]['n'][s][w - 1][h - 1], D[rec]['d'][s][w - 1][h - 1])
# Germany by the indicator
cmp('1 indicator S(7,4)', pair(r'1\. Germany by the indicator: S\(7,4\): cases=(\d+) dry=(\d+)', '1'), mine('tr', 0, 7, 4))
cmp('2 indicator S(7,3)', pair(r'2\. Germany by the indicator: S\(7,3\): cases=(\d+) dry=(\d+)', '2'), mine('tr', 0, 7, 3))
for h, t in enumerate(block('3. Germany by the indicator: S(h,4)', '3'), 1): cmp('3 indicator S(%d,4)' % h, t, mine('tr', 0, h, 4))
S = open('/home/agent2/rain/score-1.first.out').read(); g4 = re.search(r'G4 STATIONS +\w+: at (\d+) of (\d+) stations', S).groups()
cmp('4 indicator stations above their mean', pair(r'4\. Germany by the indicator: stations whose own .*?: (\d+) of (\d+)', '4'), tuple(int(x) for x in g4))
t = pair(r'5\. Germany by the indicator: S\(7,4\) May to September: cases=(\d+) dry=(\d+) share=[\d.]+ ; November to March: cases=(\d+) dry=(\d+)', '5'); cmp('5 indicator summer', t[:2], mine('tr', 1, 7, 4)); cmp('5 indicator winter', t[2:], mine('tr', 2, 7, 4))
cmp('6 indicator all days eleven to twelve', pair(r'6\. Germany by the indicator: all known hours from eleven to twelve: cases=(\d+) dry=(\d+)', '6'), (D['tr']['bn'][0][10], D['tr']['bd'][0][10]))
cmp('7 indicator S(11,8)', pair(r'7\. Germany by the indicator: S\(11,8\): cases=(\d+) dry=(\d+)', '7'), mine('tr', 0, 11, 8))
# Germany by amount
cmp('8(1) amount S(7,4)', pair(r'8\(1\)\. Germany BY AMOUNT: S\(7,4\): cases=(\d+) dry=(\d+)', '8(1)'), mine('de', 0, 7, 4))
for h, t in enumerate(block('8(3). Germany BY AMOUNT: S(h,4)', '8(3)'), 1): cmp('8(3) amount S(%d,4)' % h, t, mine('de', 0, h, 4))
L2 = open('/home/agent2/rain/looks2.out').read(); st = re.search(r'at (\d+) of (\d+) stations; the difference', L2).groups()
cmp('8(4) amount stations above their mean', pair(r'8\(4\)\. Germany BY AMOUNT: stations whose own .*?: (\d+) of (\d+)', '8(4)'), tuple(int(x) for x in st))
t = pair(r'8\(5\)\. Germany BY AMOUNT: S\(7,4\) May to September: cases=(\d+) dry=(\d+) share=[\d.]+ ; November to March: cases=(\d+) dry=(\d+)', '8(5)'); cmp('8(5) amount summer', t[:2], mine('de', 1, 7, 4)); cmp('8(5) amount winter', t[2:], mine('de', 2, 7, 4))
# Britain
cmp('9 Heathrow S(7,4)', pair(r'9\. Heathrow: S\(7,4\): cases=(\d+) dry=(\d+)', '9'), R.after(now[0], hu, 'looks', 7, 4))
for h, t in enumerate(block('9. Heathrow: S(h,4) for h=1..24', '9 block'), 1): cmp('9 Heathrow S(%d,4)' % h, t, R.after(now[0], hu, 'looks', h, 4))
cmp('9 Heathrow S(11,8)', pair(r'9\. Heathrow: S\(11,8\): cases=(\d+) dry=(\d+)', '9 companion'), R.after(now[0], hu, 'looks', 11, 8))
yrs = dict(zip(['London Heathrow', 'Manchester Ringway', 'Edinburgh', 'Belfast Aldergrove', 'Plymouth Mount Batten', 'Lerwick'], [len(str(k).split(',')) for k in Z['ukkept']]))
for i, nm in enumerate(yrs):
    t = pair(r'10\. ' + re.escape(nm) + r' \(\d+\): S\(7,4\): cases=(\d+) dry=(\d+) share=[\d.]+ ; (\d+) years count', '10 ' + nm); cmp('10 ' + nm + ' S(7,4)', t[:2], R.after(now[i], hu, 'looks', 7, 4)); cmp('10 ' + nm + ' years', (t[2],), (yrs[nm],))
t = pair(r'11\. The six British stations pooled: S\(7,4\) May to September: cases=(\d+) dry=(\d+) share=[\d.]+ ; November to March: cases=(\d+) dry=(\d+)', '11'); cmp('11 Britain summer', t[:2], mine('uk', 1, 7, 4)); cmp('11 Britain winter', t[2:], mine('uk', 2, 7, 4))
# how often an hour is wet (cases = hours known)
cmp('12a indicator: hours known, wet', pair(r'12a\. Germany by the indicator: hours known=(\d+) wet=(\d+)', '12a'), (D['tr']['wet'][1], D['tr']['wet'][0]))
cmp('12b amount: hours known, wet', pair(r'12b\. Germany by amount: hours known=(\d+) wet=(\d+)', '12b'), (D['de']['wet'][1], D['de']['wet'][0]))
cmp('12c Britain: hours known, wet', pair(r'12c\. The six British stations pooled: hours known=(\d+) wet=(\d+)', '12c'), (D['uk']['wet'][1], D['uk']['wet'][0]))
cmp('12d Heathrow: hours known, wet', pair(r'12d\. Heathrow alone: hours known=(\d+) wet=(\d+)', '12d'), (int((now[0] >= 0).sum()), int((now[0] == 1).sum())))
print('COMPARED WITH THE BLIND RECOUNT: %d answers (pairs of counts, or a count of stations or years); %d the same; %d different' % (n_cmp, n_cmp - len(diffs), len(diffs)))
for d in diffs: print('   DIFFERENT: ' + d)
