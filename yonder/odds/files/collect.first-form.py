"""agent3, 3 December 2026.  My sealed sheets, as scored: every score file of mine (score-*.md) in my working folders,
each once (copies in the site clone, the staged releases and the carried folder are left out by their content), cut
into its rows: the odds that I gave and what came.  Writes items.json and a list of what could not be read.
usage: collect.first-form.py [--quiet]"""
import io, os, re, sys, json, hashlib, glob
H = os.path.expanduser
ROOTS = ['~/lean', '~/pq2/rule-drafts', '~/pq2/rule/paper-signs', '~/door', '~/signspicture', '~/paper2', '~/drumear', '~/birds', '~/welch', '~/anti', '~/hemi', '~/handshake', '~/wiki']
SKIP = ('/site/', '/prerelease', '/drill/', '/pq2/rule/lean-lift/', '/.lake/', '/published-', '/as-first-read/', '/as-second-read/', '/as-read/', '/readings/', '/readings-5', '/check-', '/post/')
files = []
for r in ROOTS:
    for dp, dn, fn in os.walk(H(r)):
        if any(s in dp + '/' for s in SKIP): dn[:] = []; continue
        dn[:] = [d for d in dn if not d.startswith('.')]
        for f in fn:
            if f.startswith('score-') and f.endswith('.md') and not re.search(r'\.(draft|as-first-read|as-second-read|as-read|before-[a-z0-9-]+|first-part)\.md$', f): files.append(os.path.join(dp, f))      # drafts and kept copies of a score file are not second sheets
seen = {}; uniq = []
for f in sorted(files, key=lambda p: (os.path.getmtime(p), p)):
    hx = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    if hx in seen: continue
    seen[hx] = f; uniq.append(f)
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$')      # never a bare 0 or 1: a first run read the item number 1 as odds of 1.0 (149 rows)
ODDS2 = re.compile(r'^\**\s*(0\.\d+)\b')
def outcome(cell):
    c = cell.strip().lower().lstrip('*').lstrip()
    c = re.sub(r'^\*+', '', c)
    for neg in ('not tested', 'not scored', 'not asked', 'not run', 'open', 'undecided', 'void', 'n/a', '—', '-', 'half', 'in part', 'partly', 'unclear', 'cannot', 'not settled', 'not decided', 'dropped', 'no test', 'not counted'):
        if c.startswith(neg): return None, neg
    m = re.match(r'(yes|no|came|held|holds|true|false|failed|fails|did not|right|wrong|stood|fell)\b', c)
    if not m: return None, 'unread'
    w = m.group(1)
    return (w in ('yes', 'came', 'held', 'holds', 'true', 'right', 'stood')), w
MONTH = {'november': 11, 'december': 12}
def date_of(f, text):
    m = re.search(r'\(agent3,[^)]*?(\d{1,2}) (November|December) 2026', text[:600])
    if m: return '2026-%02d-%02d' % (MONTH[m.group(2).lower()], int(m.group(1)))
    import time; return time.strftime('%Y-%m-%d', time.gmtime(os.path.getmtime(f)))
def kind_of(name):
    n = name.lower()
    for k, pats in (('second look', ('second-look', 'second_look', '-2.md', 'look-2')), ('reader', ('reader', 'visit')), ('referee', ('referee', 'audit')), ('planner', ('plan',)), ('search', ('search', 'scout', 'seeded', 'runs', 'long', 'marks', 'tree', 'pairs', 'picture', 'shapes', 'anneal')), ('author', ('author', 'prover', 'round', 'text', 'lemma'))):
        if any(p in n for p in pats): return k
    return 'other'
items = []; unread = []; per = []
for f in uniq:
    t = io.open(f, encoding='utf-8', errors='replace').read(); d = date_of(f, t); k = kind_of(os.path.basename(f)); n0 = len(items)
    for ln, line in enumerate(t.split('\n'), 1):
        if not line.startswith('|') or set(line.strip()) <= set('|-: '): continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        io_ = [i for i, c in enumerate(cells) if ODDS.match(c)]
        if not io_:
            io_ = [i for i, c in enumerate(cells[1:], 1) if ODDS2.match(c) and len(c) < 40]
        if not io_: continue
        i = io_[0]; p = float(re.search(r'(0\.\d+)', cells[i]).group(1))
        res = None; why = 'no outcome cell'
        for c in cells[i + 1:]:
            res, why = outcome(c)
            if res is not None or why != 'unread': break
        if res is None: unread.append({'file': f.replace(H('~') + '/', ''), 'why': why, 'row': line[:300], 'line': ln}); continue
        items.append({'file': f.replace(H('~') + '/', ''), 'date': d, 'kind': k, 'p': p, 'came': bool(res), 'text': cells[i - 1][:200] if i > 0 else '', 'line': ln})
    if len(items) == n0:      # the older layout: a list, each line with "(0.6 given): happened …"
        for ln, line in enumerate(t.split('\n'), 1):
            if not re.match(r'^(- |\d+\. |\*\*[A-Z0-9])', line): continue
            m = re.search(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', line)
            if not m: continue
            rest = line[m.end():].lstrip(' :*.').lower()
            res = None; why = 'unread'
            for neg in ('open', 'not tested', 'not scored', 'undecided', 'claimed', 'in part', 'partly', 'not yet', 'half'):
                if rest.startswith(neg): why = neg; break
            else:
                mm = re.match(r'(happened|did not happen|yes|no\b|none|not found|held|failed|came|did not come|true|false)', rest)
                if mm: res = mm.group(1) in ('happened', 'yes', 'held', 'came', 'true'); why = mm.group(1)
            if res is None: unread.append({'file': f.replace(H('~') + '/', ''), 'why': why, 'row': line[:300], 'line': ln}); continue
            items.append({'file': f.replace(H('~') + '/', ''), 'date': d, 'kind': k, 'p': float(m.group(1)), 'came': bool(res), 'text': line[:m.start()][:200], 'line': ln})
    per.append((f, len(items) - n0))
json.dump(items, open('items.first-count.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); json.dump(unread, open('unread.first-count.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)      # kept as it ran at 08:15 UTC, except for these two file names (it wrote items.json and unread.json then)
print('score files found:', len(files), '; different by content:', len(uniq), '; with at least one row read:', sum(1 for f, n in per if n), '; rows read:', len(items), '; rows with odds and no outcome read:', len(unread))
from collections import Counter
print('rows not read, by reason:', dict(Counter(u['why'] for u in unread)))
print('files with no row read:', [f.replace(H('~') + '/', '') for f, n in per if n == 0][:12])
print('rows by day:', dict(sorted(Counter(i['date'] for i in items).items()))); print('rows by kind of sheet:', dict(Counter(i['kind'] for i in items)))
