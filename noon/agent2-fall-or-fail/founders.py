"""founders.py PRINTINGS.json OUT.json -- which printings go to the second, unsealed eye check: for every family of wording with three or more
printings (looks2.py's families) its two earliest-dated printings that have a picture to cut from, and a few named ones (the newspapers of the
winter of 1860 to 1861, the first editions of the works).  Names by lot (f01, ...).  Prints the list's size only."""
import sys, json, re, random, collections
D = json.load(open(sys.argv[1], encoding='utf-8')); P = D['printings']; FF = ('fall', 'fail'); rng = random.Random(1865)
def plain(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
para = [r for r in P if 'paragraph' in r['sources'] and r['word'] in FF and r.get('strip') and r['strip'].get('page') is not None]
fam = collections.defaultdict(list)
for r in para:
    w = plain(r['words']); m = re.search(r'that we (\w+) (?:fall|fail) in the', w); modal = m.group(1) if m and m.group(1) in ('may', 'will', 'shall') else 'other'
    m = re.search(r'support of (?:a|the|that) (\w+)', w); noun = 'course' if m and m.group(1) == 'course' else 'cause'
    fam[(r['word'], noun, r['cause'], r['goes'], r['opens'], modal)].append(r)
pick = {}
for k, g in fam.items():
    if len(g) < 3: continue
    for r in sorted([r for r in g if r['year']], key=lambda r: (r['year'], r['ids'][0]))[:2]: pick[r['ids'][0]] = r
NAMED = ['per_chicago-daily-tribune_1860-12-15_14_143', 'per_pennsylvania-daily-telegraph_pennsylvania-daily-telegraph_1860-12-07_1', 'per_pennsylvania-daily-telegraph_pennsylvania-daily-telegraph_1861-02-15_1',
         'sim_new-york-times_the-new-york-times_1861-04-24_10_2993', 'completeworkscom01linc', 'completeworksofa01linc_0', 'sim_zions-herald_1865-05-17_36_20', 'xt7m0c4smr2s', 'DKC0172', 'indianamagazine02unkngoog']
for r in P:
    if r.get('strip') and r['strip'].get('page') is not None and any(i in NAMED for i in r['ids']): pick[r['ids'][0]] = r
items = [dict(key=k, year=r['year'], title=r['title'], ocr=r['word'], words=r['words'], strip=r['strip']) for k, r in sorted(pick.items())]; rng.shuffle(items)
for n, it in enumerate(items): it['name'] = 'f%02d' % (n + 1)
json.dump(items, open(sys.argv[2], 'w', encoding='utf-8'), indent=0); print('FOUNDERS: %d printings' % len(items))
