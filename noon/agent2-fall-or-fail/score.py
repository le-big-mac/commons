"""score.py PRINTINGS.json EYE.json [--only N,N,...] -- the sheet's fourteen lines, scored.  PRINTINGS.json is printings.py's table; EYE.json is
the eye check: for each sampled printing (by its first scan's name) the sample it was drawn for (A: recognised as "fail"; B: as "fall"; C:
dated 1864 or earlier and recognised as "fail"; D: Simpson's address; given as 'samples', a list), what each of two blind readers saw in the picture of the page
('fall', 'fail' or anything else), and, for sample C, the year on the printing's own title page as I read it (title_year), if I looked.
A strip is SETTLED when both readers say the same of fall and fail.  --only prints just the named lines (for a run on made-up tables).
Every line says HELD, FAILED or VOID, with its figures."""
import sys, json
P = json.load(open(sys.argv[1], encoding='utf-8'))['printings']; E = json.load(open(sys.argv[2], encoding='utf-8'))
only = set(int(x) for x in sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else None
FF = ('fall', 'fail')
def ins(e, x): return x in (e.get('samples') or [e.get('sample')])          # a printing drawn for two samples counts in both
def settled(e): return e['reader1'] if e['reader1'] == e['reader2'] and e['reader1'] in FF else None
def share(rows, test): return (sum(1 for r in rows if test(r)) / len(rows)) if rows else float('nan')
res = {}
def line(n, verdict, text):
    res[n] = verdict
    if only is None or n in only: print('%2d %-6s %s' % (n, verdict, text))
def hv(ok): return 'HELD' if ok else 'FAILED'
para = [r for r in P if 'paragraph' in r['sources']]
# 1  Simpson's address by eye
d = [e for e in E.values() if ins(e, 'D')]
if not d or settled(d[0]) is None: line(1, 'VOID', "Simpson's address: " + ('not in the sample' if not d else 'the two readers do not settle it (%s, %s)' % (d[0]['reader1'], d[0]['reader2'])))
else: line(1, hv(settled(d[0]) == 'fail'), "Simpson's address shows \"%s\" to both readers" % settled(d[0]))
# 2, 3  the recognised word against the page
for n, s, w, need in ((2, 'B', 'fall', 0.95), (3, 'A', 'fail', 0.90)):
    st = [settled(e) for e in E.values() if ins(e, s)]; got = [x for x in st if x]
    if len(got) < 30: line(n, 'VOID', 'sample %s: %d strips, %d settled (fewer than 30)' % (s, len(st), len(got)))
    else: line(n, hv(sum(1 for x in got if x == w) / len(got) >= need), 'sample %s (recognised as "%s"): %d strips, %d settled, %d of them show "%s" (%.3f; the line asks for %.2f)' % (s, w, len(st), len(got), sum(1 for x in got if x == w), w, sum(1 for x in got if x == w) / len(got), need))
# 4  no "fail" before 1865
c = [e for e in E.values() if ins(e, 'C')]; early = [e for e in c if settled(e) == 'fail' and not (e.get('title_year') and e['title_year'] > 1864)]
line(4, hv(not early), 'printings dated 1864 or earlier and recognised as "fail": %d looked at; %d show "fail" to both readers and are not dated later by their own title page' % (len(c), len(early)))
# 5  scans of one printing against each other
multi = [r for r in P if sum(1 for w in r['scan_words'] if w in FF) >= 2]; dis = [r for r in multi if len(set(w for w in r['scan_words'] if w in FF)) > 1]
if len(multi) < 30: line(5, 'VOID', 'printings with two or more scans that read fall or fail: %d (fewer than 30)' % len(multi))
else: line(5, hv(len(dis) / len(multi) <= 0.04), 'printings with two or more scans that read fall or fail: %d; their scans do not all agree in %d (%.3f; the line allows 0.04)' % (len(multi), len(dis), len(dis) / len(multi)))
# 6, 7  the first years
f6 = [r for r in para if r['year'] and 1865 <= r['year'] <= 1870 and r['word'] == 'fail']
if len(f6) < 10: line(6, 'VOID', 'printings of 1865 to 1870 that read "fail": %d (fewer than 10)' % len(f6)); line(7, 'VOID', 'the same')
else:
    a = share(f6, lambda r: r['cause'] == 'which i deem'); b = share(f6, lambda r: 'slave power' in r['marks'])
    line(6, hv(a >= 0.5), 'printings of 1865 to 1870 that read "fail": %d; with "which I deem": %.3f (the line asks for 0.50)' % (len(f6), a))
    line(7, hv(b >= 0.4), 'the same %d: with "slave power" in the paragraph: %.3f (the line asks for 0.40)' % (len(f6), b))
# 8, 9  alone and with neighbours, 1900 and after
late = [r for r in para if r['year'] and r['year'] >= 1900 and r['word'] in FF]; al = [r for r in late if r['form'] == 'alone']; wn = [r for r in late if r['form'] == 'with neighbours']
if len(al) < 30 or len(wn) < 30: line(8, 'VOID', '1900 and after: alone %d, with neighbours %d (one is fewer than 30)' % (len(al), len(wn))); line(9, 'VOID', 'the same')
else:
    sa = share(al, lambda r: r['word'] == 'fail'); sw = share(wn, lambda r: r['word'] == 'fail')
    line(8, hv(sa - sw >= 0.20), '1900 and after: "fail" in %.3f of %d printings that quote the sentence alone, in %.3f of %d with its neighbours; difference %+.3f (the line asks for +0.20)' % (sa, len(al), sw, len(wn), sa - sw))
    line(9, hv(sw <= 0.15), '1900 and after, with its neighbours: "fail" in %.3f of %d (the line allows 0.15)' % (sw, len(wn)))
# 10  the reverse slip
lt = [r for r in para if r['later'] in FF]
if len(lt) < 30: line(10, 'VOID', 'printings whose paragraph has the later sentence: %d (fewer than 30)' % len(lt))
else: line(10, hv(share(lt, lambda r: r['later'] == 'fall') >= 0.05), 'printings whose paragraph has "if after all we shall ..., be it so": %d; "fall" stands there in %.3f (the line asks for 0.05)' % (len(lt), share(lt, lambda r: r['later'] == 'fall')))
# 11  possibility goes with fail
po = [r for r in para if r['opens'] == 'possibility' and r['word'] in FF]
if len(po) < 20: line(11, 'VOID', 'printings that open "The possibility": %d (fewer than 20)' % len(po))
else: line(11, hv(share(po, lambda r: r['word'] == 'fail') >= 0.9), 'printings that open "The possibility": %d; "fail" in %.3f (the line asks for 0.90)' % (len(po), share(po, lambda r: r['word'] == 'fail')))
# 12  never goes with possibility
nv = [r for r in para if r['goes'] in ('it shall never', 'and it shall never') and r['opens'] in ('probability', 'possibility')]
if len(nv) < 10: line(12, 'VOID', 'printings that go on "it shall never deter me": %d (fewer than 10)' % len(nv))
else: line(12, hv(share(nv, lambda r: r['opens'] == 'possibility') >= 0.8), 'printings that go on "it shall never deter me": %d; opening "The possibility" in %.3f (the line asks for 0.80)' % (len(nv), share(nv, lambda r: r['opens'] == 'possibility')))
# 13  Holland's "and it shall"
ho = [r for r in para if r['year'] and 1866 <= r['year'] <= 1899 and r['word'] == 'fail']
if len(ho) < 15: line(13, 'VOID', 'printings of 1866 to 1899 that read "fail": %d (fewer than 15)' % len(ho))
else: line(13, hv(share(ho, lambda r: r['goes'] == 'and it shall not') >= 0.4), 'printings of 1866 to 1899 that read "fail": %d; going on "and it shall not deter me" in %.3f (the line asks for 0.40)' % (len(ho), share(ho, lambda r: r['goes'] == 'and it shall not')))
# 14  the lent books of 1950 and after
ln = [r for r in P if r['restricted_only'] and r['year'] and r['year'] >= 1950 and r['word'] in FF]
if len(ln) < 30: line(14, 'VOID', 'restricted printings of 1950 and after with a word read: %d (fewer than 30)' % len(ln))
else: line(14, hv(share(ln, lambda r: r['word'] == 'fail') >= 0.6), 'restricted printings of 1950 and after: %d; "fail" in %.3f (the line asks for 0.60)' % (len(ln), share(ln, lambda r: r['word'] == 'fail')))
show = sorted(res) if only is None else sorted(n for n in res if n in only)
print('SCORE: ' + ' '.join('%d:%s' % (n, res[n][0]) for n in show))
