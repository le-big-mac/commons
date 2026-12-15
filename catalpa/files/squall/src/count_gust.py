# count_gust.py: how the airfield reports give gusts. NOTHING of the barometer in this program: it reads the wind group of every usable report and counts.
#   count_gust.py -> ~/squall/out/count-gust.out
import os, sys, re, csv, glob, datetime, collections
H = os.path.expanduser; sys.path.insert(0, H('~/east/src'))
import east as E
GW = re.compile(r'^(\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?KT$'); STATIONS = sorted({os.path.basename(f)[:4] for f in glob.glob(H('~/seven/data/raw/*.csv'))})
out_lines = []
def out(s=''): print(s, flush=True); out_lines.append(s)
by_st = collections.defaultdict(lambda: [0, 0]); by_year = collections.defaultdict(lambda: [0, 0]); by_sp = collections.defaultdict(lambda: [0, 0]); excess = collections.Counter(); auto = collections.defaultdict(lambda: [0, 0]); odd = collections.Counter()
for st in STATIONS:
    for f in sorted(glob.glob(H('~/seven/data/raw/') + f'{st}-*.csv')):
        yr = int(os.path.basename(f)[5:9])
        with open(f, newline='', encoding='utf-8', errors='replace') as fh:
            r = csv.reader(fh); head = next(r)
            for row in r:
                if len(row) < 4: continue
                metar = row[3]; usable, deg, spd = E.parse(metar)
                if not usable or spd < 0: continue
                tok = metar.split(); i = next(k for k, x in enumerate(tok) if E.TIMEG.match(x)); j = i + 1
                while j < len(tok) and tok[j] in ('AUTO', 'COR'): j += 1
                m = GW.match(tok[j]); assert m and int(m.group(2)) == spd, tok[j]
                g = m.group(3) is not None; a = 'AUTO' in tok[i + 1:j]
                for d, k in ((by_st, st), (by_year, yr), (by_sp, min(spd // 5 * 5, 40)), (auto, (st, a))): d[k][0] += 1; d[k][1] += g
                if g:
                    ex = int(m.group(3)) - spd; excess[max(min(ex, 30), -1)] += 1
                    if ex < 10: odd[ex] += 1
out('How the reports give gusts (usable reports with a mean speed; no barometer in this count). A gust group is the G and figures in a wind group such as 24015G27KT.')
tot = sum(v[0] for v in by_st.values()); tg = sum(v[1] for v in by_st.values()); out(f'all: {tot} reports, {tg} with a gust group ({100 * tg / tot:.2f} in 100)')
out('by airfield: ' + '; '.join(f'{st} {v[0]} reports, {100 * v[1] / v[0]:.2f} in 100 with a gust' for st, v in sorted(by_st.items())))
out('by year: ' + '; '.join(f'{y} {100 * v[1] / v[0]:.2f}' for y, v in sorted(by_year.items())))
out('by mean speed (knots, classes of five; 40 = 40 or more): ' + '; '.join(f'{k}: {v[0]} reports, {100 * v[1] / v[0]:.1f} in 100' for k, v in sorted(by_sp.items())))
out('the gust less the mean speed, knots (-1 = below nought; 30 = 30 or more): ' + ' '.join(f'{k}:{v}' for k, v in sorted(excess.items())))
out('gusts less than 10 knots above the mean: ' + ' '.join(f'{k}:{v}' for k, v in sorted(odd.items())))
out('reports marked AUTO, by airfield: ' + '; '.join(f'{st} {auto[(st, True)][0]} AUTO ({100 * auto[(st, True)][1] / max(auto[(st, True)][0], 1):.2f} in 100 with a gust) against {auto[(st, False)][0]} not ({100 * auto[(st, False)][1] / max(auto[(st, False)][0], 1):.2f})' for st in STATIONS))
open(H('~/squall/out/count-gust.out'), 'w').write('\n'.join(out_lines) + '\n')
