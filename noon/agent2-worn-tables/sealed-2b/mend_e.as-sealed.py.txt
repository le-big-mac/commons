"""mend_e.py -- mend.py with ONE change, made on 2 December 2026 before any slope of the second set was computed: rule M1 (a counted leaf's OCR text
is digits for 0.6 or more) is asked only of the table's first and last counted leaves; every fetched leaf of the chain between them counts.
Why: on the second set M1 dropped table pages whose OCR is poor (and six whole copies), and a dirty page may well read worse.
And (second addendum, same morning, still before any slope): a copy that the classers say is not a table of logarithms of numbers is
left out, and an end leaf that they say is not a page of the table is dropped (eye-2.csv, made by eye-2.py from their lines).
The rest is mend.py word for word:

mend.py -- the analysis with the faults mended that were found after the first sheet was sealed (the referee's reading, 2 December 2026).
What is mended, and nothing else:
  M1  A leaf of the chain counts as a leaf of the table only if it is a page of FIGURES: digits are 0.6 or more of the characters that the
      Archive's OCR read on it (blanks apart).  (One chain ran on into five pages of words; the paper of such pages reads lighter.)
  M2  Where two neighbouring runs of a chain do not rise (the later begins below the earlier one's end), the run that lies further, in steps, from
      the line of the run before them is dropped.  (Shortrede's table: twelve leaves out of step.)
  M3  The groups go by the numbers' first digit exactly: 1: arguments below 200000; 2: below 300000; 3 or 4: below 500000; 5 or 6: below 700000;
      7 and above.  (A leaf whose numbers begin at 20000 stood with the 1s.)
  M4  A table is WHOLE if its counted leaves begin below 150000 and reach 800000.  Grade, profile, the leaves before, and the table's first leaf
      are taken from whole tables only.  (A chain that begins in the middle of a table has no head, and its first leaf is not the table's.)
  M5  The leaves before the table: only those numbered 5 or more with L of 50 or more (no covers, boards or pastedowns), and their MEDIAN.
      The stand-in section: only leaves with L of 50 or more.
  M6  A scan whose table leaves have a median L of 97 or more is left out (white in the scan: it can show little).
  M7  In 45 of the 94 scans the pictures are numbered from 1, not from 0 (the Archive answers 'not found' for the picture of leaf 0; leaf0.py
      asked for each scan and wrote shift.txt).  There the picture named leaf N is the page whose OCR text is the index's entry N-1: its
      argument and its page-of-figures test are taken from that entry.  (Every such copy's arguments stood one leaf too high, and the picture
      taken for the table's first leaf was the page before it.)
  M8  A leaf of the run-on (argument 1000000 or more: the numbers 100000 to 108000 again, after the table's end) counts only if the logarithm
      of its own argument is read on it (findtable.kind's test, leaf by leaf).  (In three copies of one school table the chain ran on from the
      numbers' last page into a table of sines.)
  M9  Many tables print at the head of a page the numbers it runs FROM and TO (100-150), and the chain may have caught the second: then every
      argument of the run is one leaf too high and the page before the table passes for its first.  Where, over a run's leaves, the argument
      is the END of such a printed pair (one step long) on three leaves or more, and on more leaves than it is the beginning of one, the run
      is moved down one step; and a leaf whose argument then falls below 100000 is no leaf of the table.  (Found by holding the arguments against the first
      numbers that two fresh instances read on the pages: twelve copies of seventy-three were a leaf high.)
  M10 After all that, each copy's arguments are held against the first numbers that a fresh instance READ at the head of four pages of its
      chain sheet (anchors.py): where two or more were read and all lie the same whole number of leaves off, the chain is moved by it.
copies(tones, tables, itemsroot, setfile, cands, anchors) -> a list of dicts, one a copy.   Noon (agent2), 2 December 2026.  CC0."""
import csv, math, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analysis as A, findtable as F
EDGES = (200000, 300000, 500000, 700000)
def group(m): return sum(m >= e for e in EDGES)                        # 0..4
def digit_share(s):
    t = re.sub(r'\s', '', s); return sum(ch.isdigit() for ch in t) / len(t) if t else 0.0
def shift(itemsroot, it):
    p = os.path.join(itemsroot, it, 'shift.txt'); v = open(p).read().split()[0] if os.path.exists(p) else '0'
    return int(v) if v in ('0', '1') else 0
def has_log(text, m):
    """is the logarithm of the six-figure argument m printed on the leaf? (as in findtable.kind)"""
    st = re.sub(r'\D', '', text); x = m / 100000.0
    while x >= 10: x /= 10
    mant = math.log10(x)
    return any(('%0*d' % (k, round(mant * 10 ** k))) in st for k in (5, 6, 7)) or ('%07d' % int(mant * 10 ** 7)) in st
ALLNUM = re.compile(r'(?<!\d)(?<!\d[.,])\d{3,6}(?![.,]?\d)')
def numbers_on(text):
    out = set()
    for mm in ALLNUM.finditer(text):
        v = int(mm.group())
        if v >= 100:
            w = v * 10 ** (6 - len(mm.group().lstrip('0') or '0')) if len(str(v)) <= 6 else v; out.add(w)
            if w < 125000: out.add(10 * w)
    return out
RANGE = re.compile(r'(?<![\d.,])(\d{3,6})\s*(?:[-\u2013\u2014]+|to|TO|bis|BIS|\u00e0)\s*(\d{3,6})(?![\d.,])')
def six(v): return v * 10 ** (6 - len(str(v)))
def end_caught(run, s, txt):
    """M9: is the run's argument the page's LAST number rather than its first?  Many tables print at the head of a page the numbers it runs
    from and to ('100-150').  Over the run's leaves: on how many is the argument the END of such a pair one step long, on how many its beginning?"""
    o, a, b, h = run; end = head = 0
    for leaf in range(a, b + 1):
        if leaf >= len(txt): continue
        m = o + s * leaf; e = hd = False
        for mm in RANGE.finditer(txt[leaf][:400]):
            A, B = six(int(mm.group(1))), six(int(mm.group(2)))
            if B < A and B < 125000: B *= 10                           # 950-1000 read as 950000 and 100000
            if B - A != s: continue
            if B == m or B == 10 * m or 10 * B == m: e = True
            if A == m or A == 10 * m or 10 * A == m: hd = True
        end += e and not hd; head += hd and not e
    return end >= 3 and end > head
def runs_kept(t):
    """the chain's runs, with a run dropped where two neighbours do not rise (M2)"""
    s = int(t['step']); R = [[int(v) for v in re.fullmatch(r'(-?\d+):(\d+)-(\d+):(\d+)', r).groups()] for r in t['runs'].split(';')]      # offset, first, last, hits
    k = 1
    while k < len(R):
        prev, cur = R[k - 1], R[k]
        if cur[0] + s * cur[1] < prev[0] + s * prev[2] and k >= 2:
            base = R[k - 2]; dev = lambda r: abs((r[0] + s * r[1]) - (base[0] + s * r[1])) / s
            R.pop(k - 1 if dev(prev) > dev(cur) else k); k = max(1, k - 1)
        else: k += 1
    return R
def levels(m, L, par):
    """least squares for L = (the side's level) + (the group's effect, nought for the first group present) -> ({side: level}, [five effects or nan])"""
    sides = sorted(set(par.tolist())); g = np.array([group(v) for v in m]); present = sorted(set(g.tolist()))
    X = np.zeros((len(m), len(sides) + len(present) - 1))
    for i in range(len(m)):
        X[i, sides.index(par[i])] = 1
        if g[i] != present[0]: X[i, len(sides) + present.index(g[i]) - 1] = 1
    c = np.linalg.lstsq(X, L, rcond=None)[0]; eff = [float('nan')] * 5; eff[present[0]] = 0.0
    for j, k in enumerate(present[1:]): eff[k] = float(c[len(sides) + j])
    return {s: float(c[i]) for i, s in enumerate(sides)}, eff
EYE_FILE = '/home/agent2/wear/eye-2.csv'                                     # written by eye-2.py from the classers' lines: identifier, what (notlog | drop), leaf
def eye():
    notlog, drop = set(), {}
    if os.path.exists(EYE_FILE):
        for r in csv.DictReader(open(EYE_FILE)):
            if r['what'] == 'notlog': notlog.add(r['identifier'])
            elif r['what'] == 'drop': drop.setdefault(r['identifier'], set()).add(int(r['leaf']))
    return notlog, drop
def copies(tones, tables, itemsroot, setfile, cands=None, anchors=None):
    AN = {r['identifier']: int(r['leaves']) for r in csv.DictReader(open(anchors))} if anchors else {}
    only = set(open(setfile).read().split()); T = {r['identifier']: r for r in csv.DictReader(open(tables)) if r['found'] == 'table'}
    Cd = {r['identifier']: r for r in csv.DictReader(open(cands, encoding='utf-8'))} if cands else {}
    by = {}
    for r in csv.DictReader(open(tones)):
        if r['identifier'] in only: by.setdefault(r['identifier'], []).append(r)
    out = []; NOTLOG, DROP = eye()
    for it, rows in by.items():
        t = T.get(it)
        if not t or t['pilot'] or t['kind'] not in ('log', 'antilog'): continue
        txt = F.texts(os.path.join(itemsroot, it)); s = int(t['step']); arg = {}; sh = shift(itemsroot, it)
        moved = 0
        for run in runs_kept(t):
            o, a, b, h = run
            if t.get('catch', '') != '':                                   # the second sheet's finder says itself whether it caught the page's last number
                if int(t['catch']) == -1: o -= s; moved += 1
            elif end_caught(run, s, txt): o -= s; moved += 1               # M9
            if it in AN: o += AN[it] * s; moved += 1                      # M10: moved by the numbers an eye read on its pages (anchors.py)
            for leaf in range(a, b + 1):
                if o + s * leaf >= 100000: arg[leaf + sh] = o + s * leaf   # keyed by the PICTURE's leaf number
        txt = [''] * sh + txt                                              # and so is the text
        if it in NOTLOG: continue                                          # the eye: not a table of logarithms of numbers
        for leaf in DROP.get(it, ()): arg.pop(leaf, None)                  # the eye: this end leaf is not a page of the table
        tb = [r for r in rows if r['role'] == 'table' and int(r['leaf']) in arg and int(r['leaf']) < len(txt) and digit_share(txt[int(r['leaf'])]) >= 0.6 and (arg[int(r['leaf'])] < 1000000 or t['kind'] != 'log' or has_log(txt[int(r['leaf'])], arg[int(r['leaf'])]))]
        if len(tb) < 4: continue
        lo, hi = min(int(r['leaf']) for r in tb), max(int(r['leaf']) for r in tb)   # M1 AT THE ENDS ONLY: every leaf between the first and the last page of figures counts
        tb = [r for r in rows if r['role'] == 'table' and int(r['leaf']) in arg and lo <= int(r['leaf']) <= hi and (arg[int(r['leaf'])] < 1000000 or t['kind'] != 'log' or (int(r['leaf']) < len(txt) and has_log(txt[int(r['leaf'])], arg[int(r['leaf'])])))]
        dropped = sum(1 for r in rows if r['role'] == 'table') - len(tb)
        if len(tb) < 12: continue
        tb.sort(key=lambda r: int(r['leaf'])); m = np.array([float(arg[int(r['leaf'])]) for r in tb]); L = np.array([float(r['L']) for r in tb]); par = np.array([int(r['leaf']) % 2 for r in tb])
        chroma = float(np.median(np.hypot([float(r['a']) for r in tb], [float(r['b']) for r in tb])))
        if chroma < 3 or float(np.median(L)) >= 97: continue
        x = 100000 / m; lev, eff = levels(m, L, par); whole = m.min() < 150000 and m.max() >= 800000
        c = dict(identifier=it, kind=t['kind'], long=int(t['hits']) >= 24, n=len(tb), dropped=dropped, shift=sh, moved=moved, leaves=[int(r['leaf']) for r in tb], whole=bool(whole), slope=A.slope(x, L, par), slope_b=A.slope(x, np.array([float(r['b']) for r in tb]), par),
                 first=min(int(r['leaf']) for r in tb), eff=eff, lib=Cd.get(it, {}).get('contributor', ''), year=int(Cd[it]['year']) if it in Cd and Cd[it]['year'].isdigit() else None)
        c['california'] = c['lib'].startswith('University of California')
        c['m'] = m.tolist(); c['L'] = L.tolist(); c['lev'] = lev; c['title'] = Cd.get(it, {}).get('title', ''); c['hits'] = int(t['hits'])
        c['after_leaves'] = [(int(r['leaf']), float(r['argument']), float(r['L'])) for r in rows if r['role'] == 'after' and float(r['L']) >= 50]
        c['grade'] = (eff[4] - eff[0]) if whole and not (math.isnan(eff[4]) or math.isnan(eff[0])) else float('nan')
        bf = [float(r['L']) - lev[int(r['leaf']) % 2] for r in rows if r['role'] == 'before' and int(r['leaf']) % 2 in lev and int(r['leaf']) >= 5 and float(r['L']) >= 50]
        c['before'] = float(np.median(bf)) if whole and len(bf) >= 3 and not math.isnan(eff[0]) else float('nan')
        af = [(100000 / float(r['argument']), float(r['L']), int(r['leaf']) % 2) for r in rows if r['role'] == 'after' and float(r['L']) >= 50]
        c['slope_after'] = A.slope([q[0] for q in af], [q[1] for q in af], [q[2] for q in af]) if len(af) >= 12 else float('nan')
        sl = {}
        for p in (0, 1):
            q = par == p
            if q.sum() >= 8 and x[q].max() - x[q].min() > 0.5: sl[p] = A.slope(x[q], L[q], np.zeros(int(q.sum())))
        c['sides'] = (sl[0], sl[1]) if len(sl) == 2 else None
        out.append(c)
    return out
if __name__ == '__main__':
    C = copies(*sys.argv[1:5], cands=sys.argv[5] if len(sys.argv) > 5 else None)
    print(len(C), 'copies; table leaves dropped as not pages of figures or out of step:', sum(c['dropped'] for c in C), 'in', sum(c['dropped'] > 0 for c in C), 'copies; whole tables:', sum(c['whole'] for c in C))
    for c in sorted(C, key=lambda c: -c['dropped'])[:12]: print('  %-30s dropped %2d of %2d; whole %s; slope %+.2f' % (c['identifier'][:30], c['dropped'], c['n'] + c['dropped'], c['whole'], c['slope']))
