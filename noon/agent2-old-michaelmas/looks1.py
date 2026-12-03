"""looks1.py -- looks after the first sheet's score (none of this was sealed).
A  each edition by itself, no laying side by side: how many days stand on each great old day and on the day after it.
B  the count again with one fault of the laying mended: a pair is not a move when the later edition has BOTH days side by side
   ("Nov. 4" against "Nov. 4 and 5": a day was added, none moved).
C  fairs that the earlier edition NAMES as old ("Old Midsummer", "O. S.") against those it gives by the date alone.
D  by county (the headings of the edition of 1816).
E  days that differ by eleven or twelve days, either way."""
import sys, collections, difflib, re
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts
D = '/home/agent2/fairs-data/texts/%s/text.txt'
E = {'1780': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1780', '1783': 'bim_eighteenth-century_authentic-account-of-al_owen-w_1783', '1792': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', '1816': 'newbookoffairs00owen'}
R = {k: F.read(D % v) for k, v in E.items()}
print('== A. Each edition by itself: days on a great old day (eleven days on from the feast) and on the day after it (twelve days on)')
print('%-11s' % 'edition' + ''.join('%14s' % n for n in feasts.GREAT_NAMES[1:]) + '%14s' % 'all seven')
for ed in ('1780', '1783', '1792', '1816'):
    c = collections.Counter((d[0], d[1]) for d in R[ed][2] if d); row = []; t11 = t12 = 0
    for name in feasts.GREAT_NAMES[1:]:
        k = [k for k, n in feasts.GREAT.items() if n == name][0]; k1 = feasts.plus(k[0], k[1], 1); row.append('%6d : %-5d' % (c[k], c[k1])); t11 += c[k]; t12 += c[k1]
    print('%-11s' % ed + ''.join('%14s' % x for x in row) + '%8d : %-5d' % (t11, t12))
def run_days(days, i):
    """the days of the run of dates that token i stands in (same month, neighbours)"""
    out = set(); j = i
    while j >= 0 and j > i - 6:
        if days[j] and days[j][0] == days[i][0]: out.add(days[j][1])
        j -= 1
    j = i + 1
    while j < len(days) and j < i + 6:
        if days[j] and days[j][0] == days[i][0]: out.add(days[j][1])
        j += 1
    return out
COUNTIES = ['ANGLESEY', 'BEDFORDSHIRE', 'BERKSHIRE', 'BRECKNOCKSHIRE', 'BUCKINGHAMSHIRE', 'CAMBRIDGESHIRE', 'CARDIGANSHIRE', 'CARMARTHENSHIRE', 'CARNARVONSHIRE', 'CHESHIRE', 'CORNWALL', 'CUMBERLAND',
            'DENBIGHSHIRE', 'DERBYSHIRE', 'DEVONSHIRE', 'DORSETSHIRE', 'DURHAM', 'ESSEX', 'FLINTSHIRE', 'GLAMORGANSHIRE', 'GLOUCESTERSHIRE', 'HAMPSHIRE', 'HEREFORDSHIRE', 'HERTFORDSHIRE', 'HUNTINGDONSHIRE',
            'KENT', 'LANCASHIRE', 'LEICESTERSHIRE', 'LINCOLNSHIRE', 'MERIONETHSHIRE', 'MIDDLESEX', 'MONMOUTHSHIRE', 'MONTGOMERYSHIRE', 'NORFOLK', 'NORTHAMPTONSHIRE', 'NORTHUMBERLAND', 'NOTTINGHAMSHIRE',
            'OXFORDSHIRE', 'PEMBROKESHIRE', 'RADNORSHIRE', 'RUTLANDSHIRE', 'SHROPSHIRE', 'SOMERSETSHIRE', 'STAFFORDSHIRE', 'SUFFOLK', 'SURREY', 'SUSSEX', 'WARWICKSHIRE', 'WESTMORELAND', 'WILTSHIRE', 'WORCESTERSHIRE', 'YORKSHIRE']
def county_marks(toks):
    """token index -> county, from headings in capitals that stand in the list in its order"""
    marks = []; want = 0
    for i, (key, kind, val, raw) in enumerate(toks):
        if kind == 'w' and raw.isupper() and len(raw) >= 4:
            for k in range(want, min(want + 3, len(COUNTIES))):
                if raw == COUNTIES[k] or (len(raw) >= 6 and difflib.SequenceMatcher(None, raw, COUNTIES[k]).ratio() >= 0.9):
                    marks.append((i, COUNTIES[k])); want = k + 1; break
    return marks
def county_of(marks, j):
    c = None
    for i, name in marks:
        if i <= j: c = name
        else: break
    return c
marks16 = county_marks(R['1816'][0]); print('\ncounty headings found in the edition of 1816: %d of %d; missing: %s' % (len(marks16), len(COUNTIES), ', '.join(c for c in COUNTIES if c not in [m[1] for m in marks16]) or 'none'))
for name, a, b in (('T', '1792', '1816'), ('C', '1783', '1792'), ('T2', '1783', '1816')):
    rows, stats = F.compare_read(R[a], R[b]); da, db = R[a][2], R[b][2]; ta = R[a][0]
    print('\n== %s: %s against %s' % (name, a, b))
    c = collections.Counter(); named = collections.Counter(); byc = collections.Counter(); far = collections.Counter()
    for r in rows:
        g = feasts.group(r[0], r[1]); k = F.kind(r)
        if k in ('plus1', 'minus1') and (r[1] in run_days(db, r[6]) or r[4] in run_days(da, r[5])): k = 'added'
        c[(g, k)] += 1
        words = [x[0] for x in ta[max(0, r[5] - 9):r[5]]]; old = 'old' in words or any(words[n] == 'o' and words[n + 1] == 's' for n in range(len(words) - 1))
        if g in ('great', 'lesser'): named[(g, 'named old' if old else 'date alone', k)] += 1
        if name != 'C' and g == 'great': byc[(county_of(marks16, r[6]), k)] += 1
        d = F.doy(r[3], r[4]) - F.doy(r[0], r[1])
        if d in (11, 12, -11, -12): far[(d, feasts.group(r[0], r[1]) if d > 0 else feasts.group(r[3], r[4]))] += 1
    print('B. with added days set apart:   group  pairs  same  +1  -1  added  other   +1 per 100')
    for g in ('great', 'lesser', 'new', 'none'):
        n = sum(c[(g, k)] for k in ('same', 'plus1', 'minus1', 'added', 'other'))
        print('   %28s %5d %5d %3d %3d %5d %6d   %6.1f' % (g, n, c[(g, 'same')], c[(g, 'plus1')], c[(g, 'minus1')], c[(g, 'added')], c[(g, 'other')], 100.0 * c[(g, 'plus1')] / n))
    print('C. named as old in the earlier edition, or given by the date alone:')
    for g in ('great', 'lesser'):
        for w in ('named old', 'date alone'):
            n = sum(named[(g, w, k)] for k in ('same', 'plus1', 'minus1', 'added', 'other'))
            print('   %-7s %-11s pairs %4d  +1 %3d  (%s per 100)' % (g, w, n, named[(g, w, 'plus1')], '%.0f' % (100.0 * named[(g, w, 'plus1')] / n) if n else '-'))
    if name != 'C':
        print('D. great old days by county (of the later edition): pairs, one day later')
        cs = sorted(set(k[0] for k in byc), key=lambda x: -byc[(x, 'plus1')])
        print('   ' + '; '.join('%s %d, %d' % (str(x).title(), sum(byc[(x, k)] for k in ('same', 'plus1', 'minus1', 'added', 'other')), byc[(x, 'plus1')]) for x in cs))
    print('E. eleven or twelve days apart: ' + '; '.join('%+d days: %d (%s)' % (d, sum(v for (dd, g), v in far.items() if dd == d), ', '.join('%s %d' % (g, v) for (dd, g), v in sorted(far.items()) if dd == d)) for d in (11, 12, -11, -12)))
