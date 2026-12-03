"""agent3, 3 December 2026.  My sealed sheets, as scored: every score file of mine (score-*.md) in my working folders,
each once (copies in the site clone, the staged releases and the carried folder are left out by their content), cut
into its rows: the odds that I gave and what came.  Writes items.json, a list of what could not be read, and collect.out.

This is the SECOND form of the program (the first is collect.first-form.py; its rows are items.first-count.json).  The
referee of the page found two things the first form did not do, and both are done here:
 (a) tables whose "came?" column stands BEFORE the odds: a bare yes or no in a cell before the odds is read when no
     outcome is read after them (61 rows of nine files had been left out);
 (b) a line that carries several expectations, each with odds and an outcome (an odds cell "0.4; 0.05" with an outcome
     cell "yes; no", or a list line with a second bracket "(0.45): no"): every pair that can be read is a row; the
     first form counted the first pair only.  Rows after the first of a line carry "part": 2, 3, ...
Only files that stood when the first count was made are read (not changed after items.first-count.json was written).
usage: collect.py"""
import io, os, re, sys, json, hashlib, glob
H = os.path.expanduser
ROOTS = ['~/lean', '~/pq2/rule-drafts', '~/pq2/rule/paper-signs', '~/door', '~/signspicture', '~/paper2', '~/drumear', '~/birds', '~/welch', '~/anti', '~/hemi', '~/handshake', '~/wiki']
SKIP = ('/site/', '/prerelease', '/drill/', '/pq2/rule/lean-lift/', '/.lake/', '/published-', '/as-first-read/', '/as-second-read/', '/as-read/', '/readings/', '/readings-5', '/check-', '/post/')
CUT = float(open('first-count-time.txt').read().split()[0]); late = []      # when the first count was written (kept in a file: a copy of the folder does not keep file times)
files = []
for r in ROOTS:
    for dp, dn, fn in os.walk(H(r)):
        if any(s in dp + '/' for s in SKIP): dn[:] = []; continue
        dn[:] = [d for d in dn if not d.startswith('.')]
        for f in fn:
            if f.startswith('score-') and f.endswith('.md') and not re.search(r'\.(draft|as-first-read|as-second-read|as-read|before-[a-z0-9-]+|first-part)\.md$', f):
                if os.path.getmtime(os.path.join(dp, f)) > CUT: late.append(os.path.join(dp, f)); continue
                files.append(os.path.join(dp, f))      # drafts and kept copies of a score file are not second sheets
seen = {}; uniq = []
for f in sorted(files, key=lambda p: (os.path.getmtime(p), p)):
    hx = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    if hx in seen: continue
    seen[hx] = f; uniq.append(f)
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$')      # never a bare 0 or 1: a first run read the item number 1 as odds of 1.0 (149 rows)
ODDS2 = re.compile(r'^\**\s*(0\.\d+)\b')
BARE = re.compile(r'^\**\s*(yes|no)\s*\**\.?$', re.I)
MULTI = re.compile(r'^\**\s*0\.\d+\s*\**(\s*[;,]\s*\**\s*0\.\d+\s*\**)+\.?$')
n_before = 0; n_more = 0; multi_first_only = []; further_not_read = []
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
        res = None; why = 'no outcome cell'; oc = None
        for c in cells[i + 1:]:
            res, why = outcome(c)
            if res is not None or why != 'unread': oc = c; break
        if res is None and why in ('no outcome cell', 'unread'):      # (a) "came?" before the odds: a bare yes or no
            for c in cells[:i]:
                mb = BARE.match(c)
                if mb: res = mb.group(1).lower() == 'yes'; why = 'bare cell before the odds'; n_before += 1; break
        if res is None: unread.append({'file': f.replace(H('~') + '/', ''), 'why': why, 'row': line[:300], 'line': ln}); continue
        base = {'file': f.replace(H('~') + '/', ''), 'date': d, 'kind': k, 'text': cells[i - 1][:200] if i > 0 else '', 'line': ln}
        items.append(dict(base, p=p, came=bool(res)))
        if MULTI.match(cells[i]):      # (b) several odds in the odds cell
            ps = [float(x) for x in re.findall(r'0\.\d+', cells[i])]; bare = oc or ''
            while re.search(r'\([^()]*\)', bare): bare = re.sub(r'\([^()]*\)', ' ', bare)      # what stands in brackets explains an outcome and may hold semicolons of its own
            parts = [x for x in bare.split(';')]
            mbold = re.match(r'^\*\*([^*]+)\*\*', (oc or '').strip())      # "**no; no**: every numbered statement ...": the outcomes stand in the bold head
            if not (oc is not None and len(parts) == len(ps) and all(outcome(x)[0] is not None for x in parts)) and mbold and len(mbold.group(1).split(';')) == len(ps): parts = mbold.group(1).split(';')
            if oc is not None and len(parts) == len(ps) and all(outcome(x)[0] is not None for x in parts):
                for j in range(1, len(ps)): items.append(dict(base, p=ps[j], came=bool(outcome(parts[j])[0]), part=j + 1)); n_more += 1
            else: multi_first_only.append({'file': base['file'], 'line': ln, 'row': line[:300]})
    if len(items) == n0:      # the older layout: a list, each line with "(0.6 given): happened …"
        for ln, line in enumerate(t.split('\n'), 1):
            if not re.match(r'^(- |\d+\. |\*\*[A-Z0-9])', line): continue
            ms = list(re.finditer(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', line))
            if not ms: continue
            for j, m in enumerate(ms):
                rest = line[m.end():].lstrip(' :*.').lower()
                res = None; why = 'unread'
                for neg in ('open', 'not tested', 'not scored', 'undecided', 'claimed', 'in part', 'partly', 'not yet', 'half'):
                    if rest.startswith(neg): why = neg; break
                else:
                    mm = re.match(r'(happened|did not happen|yes|no\b|none|not found|held|failed|came|did not come|true|false)', rest)
                    if mm: res = mm.group(1) in ('happened', 'yes', 'held', 'came', 'true'); why = mm.group(1)
                if j == 0:
                    if res is None: unread.append({'file': f.replace(H('~') + '/', ''), 'why': why, 'row': line[:300], 'line': ln}); break      # as the first form: a line whose first pair is not read is left out whole
                    items.append({'file': f.replace(H('~') + '/', ''), 'date': d, 'kind': k, 'p': float(m.group(1)), 'came': bool(res), 'text': line[:m.start()][:200], 'line': ln})
                elif res is not None:
                    items.append({'file': f.replace(H('~') + '/', ''), 'date': d, 'kind': k, 'p': float(m.group(1)), 'came': bool(res), 'text': line[ms[j - 1].end():m.start()][:200], 'line': ln, 'part': j + 1}); n_more += 1
                else: further_not_read.append({'file': f.replace(H('~') + '/', ''), 'line': ln, 'bracket': m.group(0), 'after': line[m.end():m.end() + 60]})
    per.append((f, len(items) - n0))
json.dump(items, open('items.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); json.dump(unread, open('unread.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
first = json.load(open('items.first-count.json', encoding='utf-8')); key = lambda r: (r['file'], r['line'], r['p'], r['came'])
mine1 = set(key(r) for r in items if 'part' not in r); lost = [r for r in first if key(r) not in mine1]
from collections import Counter
out = []
out.append('score files found: %d ; different by content: %d ; with at least one row read: %d ; left out because changed after the first count: %d' % (len(files), len(uniq), sum(1 for f, n in per if n), len(late)))
out.append('expectations read: %d (first of its line: %d; a further one of its line: %d) ; lines with odds and no outcome read: %d' % (len(items), sum(1 for r in items if 'part' not in r), n_more, len(unread)))
out.append('rows of the first count: %d ; of them not found again with the same odds and outcome: %d' % (len(first), len(lost)))
out.append('read by a bare yes or no in a cell before the odds: %d rows in %d files' % (n_before, len(set(r['file'] for r in items if 'part' not in r) - set(r['file'] for r in first))))
out.append('table rows with several odds of which only the first is counted (their outcome cell does not split the same way): %d ; further brackets in list lines with no outcome read after them: %d' % (len(multi_first_only), len(further_not_read)))
out.append('lines not read, by reason: %s' % dict(Counter(u['why'] for u in unread)))
out.append('files with no row read: %s' % [f.replace(H('~') + '/', '') for f, n in per if n == 0])
out.append('expectations by day: %s' % dict(sorted(Counter(i['date'] for i in items).items()))); out.append('expectations by kind of sheet: %s' % dict(Counter(i['kind'] for i in items)))
json.dump({'multi_first_only': multi_first_only, 'further_not_read': further_not_read}, open('not-split.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
open('collect.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
