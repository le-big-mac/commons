"""looks2.py -- a closer check of the clock (after looks.py's rough one), on no sheet.  For each station and each of its spans of clock: the mean course
of a July day (24 means, by the one clock, CET); the whole number of hours by which that course must be turned to lie best on the course of the
station's last span (least sum of squares after taking each course's own mean away).  0 means the span lies as the last one does.
Then, for the spans that come out turned: the main shares counted again with those spans' hours put right by that turn, beside the shares as scored."""
import glob, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'; ST = [('Zugspitze', '05792'), ('Garmisch-Partenkirchen', '01550'), ('Feldberg', '01346'), ('Freiburg', '01443'), ('Brocken', '00722'), ('Wernigerode', '05490')]
S = {}; C = {}; TURN = {}
for name, sid in ST:
    S[sid], C[sid] = dwd.series(glob.glob(D + sid + '/*.zip')[0]); courses = []
    for s0, s1, clock in C[sid]['spans']:
        for month in (7, 1):
            tot = [0.0] * 24; cnt = [0] * 24
            for h, t in S[sid].items():
                y, m, d, hr = dwd.when(h)
                if m == month and s0 <= '%04d-%02d-%02d' % (y, m, d) <= s1: tot[hr] += t; cnt[hr] += 1
            if month == 7 and min(cnt) >= 90: mean = [tot[i] / cnt[i] for i in range(24)]; mu = sum(mean) / 24; courses.append((s0, s1, clock, [x - mu for x in mean], min(cnt)))
    ref = courses[-1][3]; out = []
    for s0, s1, clock, c, k in courses:
        best = min(range(-3, 4), key=lambda sh: sum((c[(i + sh) % 24] - ref[i]) ** 2 for i in range(24))); out.append('%s..%s %s (%d Julys\' days): turn %+d' % (s0, s1, clock, k, best))
        if best: TURN.setdefault(sid, []).append((s0, s1, best))
    print('%s: %s' % (name, '; '.join(out)))
print('spans that come out turned:', {k: v for k, v in TURN.items()} or 'none'); print('FIG spans_turned %d' % sum(len(v) for v in TURN.values()))
if TURN:
    def fixed(sid):
        out = {}
        for h, t in S[sid].items():
            y, m, d, hr = dwd.when(h); day = '%04d-%02d-%02d' % (y, m, d); sh = next((b for s0, s1, b in TURN.get(sid, []) if s0 <= day <= s1), 0); out[h - sh] = t          # a course that must be turned by +1 to fit has its hours stamped one too late
        return out
    for key, a, b in (('Z', '05792', '01550'), ('F', '01346', '01443'), ('B', '00722', '05490')):
        res = []
        for A, B in ((S[a], S[b]), (fixed(a), fixed(b))):
            n = w = n7 = w7 = nj = wj = 0
            for h in set(A) & set(B):
                y, m, d, hr = dwd.when(h)
                if y > 2025: continue
                x = A[h] > B[h]; n += 1; w += x
                if m == 1: nj += 1; wj += x
                if m == 1 and hr == 7: n7 += 1; w7 += x
            res.append((100.0 * w / n, 100.0 * wj / nj, 100.0 * w7 / n7))
        print('%s: all hours %.2f, January %.2f, 7 o\'clock in January %.2f as scored; with the turned spans put right: %.2f, %.2f, %.2f' % ((key,) + res[0] + res[1]))
        for nm, v in zip(('all', 'jan', 'jan7'), res[1]): print('FIG %s_%s_with_spans_put_right %.2f' % (key, nm, v))
