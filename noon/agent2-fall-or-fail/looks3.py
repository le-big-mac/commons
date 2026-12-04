"""looks3.py PRINTINGS.json DATES.json [WORDS.json] -- the tables by time again, with the years I checked against the volumes (dates.py) in the place of the
Archive's and the two words corrected by eye (words.py); none sealed.  The write-up's figures by time are these."""
import sys, json, re, collections
D = json.load(open(sys.argv[1], encoding='utf-8')); P = D['printings']; C = json.load(open(sys.argv[2], encoding='utf-8')); FF = ('fall', 'fail')
for r in P: r['y'] = C[r['ids'][0]]['year'] if r['ids'][0] in C else r['year']
W = json.load(open(sys.argv[3], encoding='utf-8')) if len(sys.argv) > 3 else {}          # the words corrected by eye (words.py)
for r in P:
    k = [i for i in r['ids'] if i in W]
    if k: r['word'] = W[k[0]]['word']
def kind(r):
    if 'paragraph' not in r['sources']: return 'unknown'
    if r['cause'] == 'which i deem': return 'I'
    if r['cause'] in ('which we deem', 'that we deem', 'we deem'): return 'we'
    if r['opens'] == 'possibility': return 'poss'
    if r['cause'] == 'we believe': return 'today'
    return 'other'
def cell(rows): a = sum(1 for r in rows if r['word'] == 'fall'); b = sum(1 for r in rows if r['word'] == 'fail'); return '%4d %4d %s' % (a, b, ('%.2f' % (b / (a + b))) if a + b else '  - ')
print('LOOKS 3: %d printings; %d have a year checked against the volume, %d of those are left without a year' % (len(P), sum(1 for r in P if r['ids'][0] in C), sum(1 for r in P if r['ids'][0] in C and r['y'] is None)))
print('BY TWENTY YEARS, checked years (printings whose word is fall or fail): all | quoted alone | with its neighbours | search line only')
print('years       fall fail share | fall fail share | fall fail share | fall fail share')
for y0 in range(1840, 2040, 20):
    g = [r for r in P if r['y'] and y0 <= r['y'] < y0 + 20 and r['word'] in FF]
    if g: print('%d-%d  %s | %s | %s | %s' % (y0, y0 + 19, cell(g), cell([r for r in g if r['form'] == 'alone']), cell([r for r in g if r['form'] == 'with neighbours']), cell([r for r in g if r['form'] == 'unknown'])))
print()
print('"FAIL" BY WORDING AND TIME, checked years: "which I deem" | "which (or that) we deem" | "The possibility" | "we believe" (today\'s) | other | wording not known (search line only) || "fall"')
for a, b in ((1860, 1864), (1865, 1869), (1870, 1879), (1880, 1889), (1890, 1899), (1900, 1909), (1910, 1919), (1920, 1939), (1940, 1959), (1960, 1979), (1980, 1999), (2000, 2029)):
    g = [r for r in P if r['word'] == 'fail' and r['y'] and a <= r['y'] <= b]; c = collections.Counter(kind(r) for r in g)
    print('  %d-%d  %3d | %3d | %3d | %3d | %3d | %3d || %3d' % (a, b, c['I'], c['we'], c['poss'], c['today'], c['other'], c['unknown'], sum(1 for r in P if r['word'] == 'fall' and r['y'] and a <= r['y'] <= b)))
print()
print('THE EARLIEST PRINTINGS OF EACH WORDING WITH "fail", checked years (paragraph read):')
for k, name in (('I', '"which I deem"'), ('we', '"which (or that) we deem"'), ('poss', '"The possibility"'), ('today', '"we believe" (today\'s)')):
    g = sorted([r for r in P if r['word'] == 'fail' and kind(r) == k and r['y']], key=lambda r: (r['y'], r['title']))
    print('  %s, %d printings with a year:' % (name, len(g)))
    for r in g[:6]: print('     %d  %-58s %-16s %-15s %s' % (r['y'], r['title'][:58], r['goes'], r['form'], r['ids'][0][:38]))
print()
late = [r for r in P if r['y'] and r['y'] >= 1900 and r['word'] in FF and 'paragraph' in r['sources']]
al = [r for r in late if r['form'] == 'alone']; wn = [r for r in late if r['form'] == 'with neighbours']
print('1900 AND AFTER, checked years: "fail" in %d of %d printings that quote the sentence alone (%.2f), in %d of %d with its neighbours (%.2f)' % (sum(1 for r in al if r['word'] == 'fail'), len(al), sum(1 for r in al if r['word'] == 'fail') / len(al), sum(1 for r in wn if r['word'] == 'fail'), len(wn), sum(1 for r in wn if r['word'] == 'fail') / len(wn)))
g = [r for r in P if r['y'] and 1866 <= r['y'] <= 1899 and r['word'] == 'fail' and 'paragraph' in r['sources']]
print('LINE 13 WITH CHECKED YEARS (not the score): printings of 1866 to 1899 that read "fail": %d; going on "and it shall not deter me": %d (%.3f)' % (len(g), sum(1 for r in g if r['goes'] == 'and it shall not'), sum(1 for r in g if r['goes'] == 'and it shall not') / len(g)))
g = [r for r in P if r['y'] and 1865 <= r['y'] <= 1870 and r['word'] == 'fail' and 'paragraph' in r['sources']]
print('LINES 6 AND 7 WITH CHECKED YEARS (not the score): printings of 1865 to 1870 that read "fail": %d; "which I deem" %d; "slave power" %d' % (len(g), sum(1 for r in g if r['cause'] == 'which i deem'), sum(1 for r in g if 'slave power' in r['marks'])))
