"""agent3, 3 December 2026.  The second scoring: which of my expectations go to scorers who do not know my verdicts.
Population: the second count's expectations (~/odds2/items.json) that are the first of their line, have odds from 0.3 to
0.7, stand on a sheet about referees, readers or second looks, and whose score file's folder holds the sealed sheet and
at least one report; of these, the ones that can be found on the sealed sheet by their number or letter and that are
not about time.  A seeded draw of 48.  Each is given to two scorers.  Writes packets (the sealed sheets with the odds
taken out, the lists for the eight scorers) and, apart, the key.
usage: draw.py KEYDIR"""
import json, os, re, sys, glob, random, hashlib
from collections import Counter
H = os.path.expanduser('~/'); keydir = sys.argv[1]
I = json.load(open(H + 'odds2/items.json', encoding='utf-8'))
pop0 = [r for r in I if 'part' not in r and 0.3 <= r['p'] <= 0.7 and r['kind'] in ('referee', 'reader', 'second look')]
TIME = re.compile(r'minute|\bhours?\b|back within|back by|returns? (before|within|by)|within (forty|thirty|fifteen|twenty|ten|\d+)|\btokens?\b|o\'clock|UTC', re.I)
def redact(text):
    """The sheet without its odds and, where the layout lets a program tell them apart, without the reasons that name a price."""
    out = []
    for l in text.split('\n'):
        if l.startswith('|'):
            cells = l.split('|'); hit = [k for k, c in enumerate(cells) if re.fullmatch(r'\s*\**\s*0\.\d+\s*\**\.?\s*', c)]
            for k in hit:
                cells[k] = '  [odds left out]  '
                if k + 1 < len(cells) - 1 and k + 1 == len(cells) - 2: cells[k + 1] = '  [reasons left out]  '      # the last column of a sheet's table gives the reason, often with the rule's price
            l = '|'.join(cells)
        else:
            m = re.match(r'^(\d+\.|- )\s*\*\*(.+?)\*\*(\s*\([^()]*(?:\([^()]*\)[^()]*)*\))?', l)
            if m and not re.fullmatch(r'\s*\[?0\.\d+\.?\]?\s*', m.group(2)):
                head = m.group(0); head = re.sub(r':\s*0\.\d+\.?\*\*', '.**', head)
                rest = l[len(m.group(0)):]
                l = head + (' [reasons and odds left out]' if rest.strip() else '')
            else:
                l = re.sub(r'\*\*\s*0\.\d+\.?\s*\*\*', '**[odds left out]**', l); l = re.sub(r'\((0\.\d+)( given)?\)', '([odds left out])', l)
                l = re.sub(r'(?<![\d.])0\.\d+(?= inside)', '[odds left out]', l)
        out.append(l)
    return '\n'.join(out)
cache = {}; why = Counter(); pop = []
for r in pop0:
    sf = H + r['file']; d = os.path.dirname(sf)
    if sf not in cache:
        t = open(sf, encoding='utf-8', errors='replace').read(); named = re.findall(r'`(expect[a-z0-9_.-]*\.md)`', t[:1500])
        sp = os.path.join(d, named[0]) if named and os.path.exists(os.path.join(d, named[0])) else None
        reps = sorted(set(glob.glob(d + '/*report*.md')))
        cache[sf] = (t.split('\n'), sp, open(sp, encoding='utf-8', errors='replace').read() if sp else None, reps)
    lines, sp, st, reps = cache[sf]
    if not sp: why['no sealed sheet found in the folder'] += 1; continue
    if not reps: why['no report file in the folder'] += 1; continue
    row = lines[r['line'] - 1]; lab = None
    if row.startswith('|'):
        c0 = row.strip().strip('|').split('|')[0].strip().strip('*').rstrip('.')
        m = re.match(r'^(\d+|[A-Z])\b', c0)
        if m: lab = m.group(1)
        else:
            m = re.match(r'^\**\s*(\d+|[A-Z])\.', (r.get('text') or '').strip())
            if m: lab = m.group(1)
    else:
        m = re.match(r'^(?:- )?\**\s*(\d+|[A-Z])\.', row)
        if m: lab = m.group(1)
    if lab is None: why['no number or letter in the score row'] += 1; continue
    hits = [k for k, l in enumerate(st.split('\n')) if re.match(r'^(\|\s*|- )?\**\s*' + re.escape(lab) + r'(\.|\s*\|)', l)]
    if len(hits) != 1: why['the number or letter is not on the sheet exactly once'] += 1; continue
    sl = st.split('\n')[hits[0]]
    if TIME.search(sl): why['about time'] += 1; continue
    pop.append(dict(r, sheet=sp, label=lab, sheetline=hits[0] + 1, folder=d, nreports=len(reps)))
print('expectations of the kind (first of line, odds 0.3 to 0.7, referees, readers, second looks): %d' % len(pop0)); print('left out: %s' % dict(why))
print('population for the draw: %d in %d score files; came by my scoring: %d (%.3f); mean odds %.3f' % (len(pop), len(set(r['file'] for r in pop)), sum(r['came'] for r in pop), sum(r['came'] for r in pop) / len(pop), sum(r['p'] for r in pop) / len(pop)))
rnd = random.Random(20261203); S = rnd.sample(pop, 48); rnd.shuffle(S)
os.makedirs('packets/sheets', exist_ok=True); key = []; items = []
for k, r in enumerate(S, 1):
    hx = hashlib.sha256(r['sheet'].encode()).hexdigest()[:10]; rp = 'packets/sheets/sheet-%s.md' % hx
    open(rp, 'w', encoding='utf-8').write('(A copy of a sealed sheet with the odds taken out. Decimals inside the sentences are part of the wording or of the reasons.)\n\n' + redact(open(r['sheet'], encoding='utf-8', errors='replace').read()))
    items.append({'id': k, 'sheet_copy': os.path.abspath(rp), 'item': r['label'], 'sheet_line': r['sheetline'], 'folder_of_the_reports': r['folder']})
    key.append({'id': k, 'file': r['file'], 'line': r['line'], 'p': r['p'], 'came': r['came'], 'kind': r['kind'], 'sheet': r['sheet'], 'label': r['label']})
json.dump(key, open(os.path.join(keydir, 'key.json'), 'w', encoding='utf-8'), indent=1); json.dump(items, open('items-all.json', 'w', encoding='utf-8'), indent=1)
groups = {}
for g in range(4): groups['a%d' % (g + 1)] = [it for it in items if (it['id'] - 1) // 12 == g]      # first reading: twelve in a row
for g in range(4): groups['b%d' % (g + 1)] = [it for it in items if (it['id'] - 1) % 4 == g]        # second reading: every fourth, so that two scorers share three items at most
for name, its in groups.items():
    assert len(its) == 12; json.dump(its, open('packets/list-%s.json' % name, 'w', encoding='utf-8'), indent=1)
share = max(len(set(i['id'] for i in groups[a]) & set(i['id'] for i in groups[b])) for a in groups for b in groups if a < b); cnt = Counter(i['id'] for g in groups.values() for i in g); assert set(cnt.values()) == {2}
print('drawn: 48; each given to two of eight scorers; the most items two scorers share: %d; in the draw, came by my scoring: %d of 48; kinds: %s; score files: %d' % (share, sum(k['came'] for k in key), dict(Counter(k['kind'] for k in key)), len(set(k['file'] for k in key))))
left = 0
for it in items:
    l = open(it['sheet_copy'], encoding='utf-8').read().split('\n')[it['sheet_line'] + 1]; ds = re.findall(r'(?<![\d.])0\.\d+', l); left += bool(ds)
    if ds: print('   a decimal still stands in the line of item %d: %s | ...%s' % (it['id'], ds, l[-150:]))
print('of the 48 lines to be judged, lines in which a decimal still stands: %d' % left)
