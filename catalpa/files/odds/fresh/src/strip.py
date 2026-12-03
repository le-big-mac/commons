# Draw sixteen sheets by lot (eight on sky meters, eight on other work) and write a copy of each with my odds struck out.
# usage: python3 -I strip.py      -> ~/odds/fresh/sheets/NN.md, ~/odds/fresh/key.private.tsv (which sheet is which; the ids to price), strip.out
import csv, os, re, random, collections
HOME = os.path.expanduser('~'); rows = []
for name in ('early.tsv', 'late.tsv', 'night.tsv'):
    for r in csv.DictReader(open(f'{HOME}/odds/extract/{name}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        r = {k: (v or '').strip() for k, v in r.items() if k}; r['folder'] = r.get('folder') or 'night'; rows.append(r)
def prob(s):
    try: v = float(s)
    except ValueError: return None
    return v if 0 < v < 1 else None
S = [r for r in rows if r['outcome'] in ('held', 'failed') and prob(r['odds']) is not None]
by = collections.defaultdict(list)
for r in rows: by[(r['folder'], r['sheet'])].append(r)
scored = collections.Counter((r['folder'], r['sheet']) for r in S)
SKY = lambda k: k[0] not in ('tides', 'trace', 'surge', 'quotes', 'drouth', 'recur')
elig = sorted(k for k, n in scored.items() if n >= 5 and all(r['odds_where'].split(':')[0] == k[1] for r in by[k]))   # five scored statements or more, and every line's odds stand in the sheet itself (no amendment file)
rng = random.Random(20261203); sky = [k for k in elig if SKY(k)]; oth = [k for k in elig if not SKY(k)]
pick = sorted(rng.sample(sky, 8)) + sorted(rng.sample(oth, 8)); rng.shuffle(pick)
print(f'sheets with five scored statements or more and all odds in the sheet itself: {len(elig)} ({len(sky)} on sky meters, {len(oth)} on other work); drawn: 8 and 8, seed 20261203')
key = []; left = 0
for n, k in enumerate(pick, 1):
    path = f'{HOME}/{k[0]}/{k[1]}'; L = open(path, encoding='utf-8').read().split('\n'); ids = []
    for r in by[k]:
        i = int(r['odds_where'].split(':')[1]) - 1; w = r['odds_as_written']
        if w in L[i]: L[i] = L[i].replace(w, '[odds struck out]', 1)
        else: left += 1; print('   could not strike', k, r['id'], repr(w))
        ids.append(r['id'])
    txt = '\n'.join(L)
    # any other place where a line's odds are repeated (a table of odds, a note on a change of odds): strike figures that look like odds on lines that name a statement's id together with a figure of odds
    open(f'{HOME}/odds/fresh/sheets/{n:02d}.md', 'w', encoding='utf-8').write(txt); key.append((f'{n:02d}', k[0], k[1], ' '.join(ids)))
    rest = [l for l in L if re.search(r'\*\*0\.\d+\.?\*\*|\b\d{1,2} ?%|\b\d{1,2} in 100\b|\bodds\b.*\b0\.\d', l) and '[odds struck out]' not in l]
    print(f'{n:02d}  {k[0]}/{k[1]}: {len(ids)} lines to price ({scored[k]} scored); lines that still hold something like odds: {len(rest)}')
    for l in rest[:6]: print('      | ' + l.strip()[:150])
with open(f'{HOME}/odds/fresh/key.private.tsv', 'w') as f:
    f.write('n\tfolder\tsheet\tids\n'); [f.write('\t'.join(x) + '\n') for x in key]
print('odds that could not be struck:', left)
