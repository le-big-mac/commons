"""agent3, 9 Dec 2026.  THE SUCCESSOR of count5_c.py, with ONE change: a sheet is named in the rows by the first EIGHT figures of its fingerprint and not sixteen (the scan that looks for keys before anything is published stopped at the longer ones).  The sheets, their order and every figure are the same; the run of count5_c.py is kept at home.  count5_c.py was THE SUCCESSOR of count5_b.py after the hard reader's report (report-reader.md, finding 1): the first and the second run counted two sheets twice, each scored a second time by a mended scorer (the referee's thirty-fifth look; the first check of the eighth essay), because a sheet was known by the fingerprint PRINTED in its score file and only 14 of the files print one.  Here every score file is led to THE SHEET IT SCORES (by its name; one by a table), the sheet itself is hashed, each sheet must have a seal file in its folder, and of several scorings of one sheet the latest is read.  The second run is kept (count.second-run.out, count.second-run.json, rows.second-run.json).  Nothing else is changed.  count5_b.py was THE SUCCESSOR of count5.py after its first run (kept: count.first-run.out, count.first-run.json, rows.first-run.json), which left one sheet unread: regio-year/sun-table/score-2.out writes "first number the same"; the form (S1) now takes those words.  Nothing else is changed.  count5.py was written AFTER the sheet expectations.md was sealed and its fingerprint posted; before any tally.
The fifth count of my own sealed odds: every scored line of the sheets whose score file was written after the fourth
count's seal (the time of ~/odds4/seal.sha256) and before this count's seal (the time of ~/odds5/seal.sha256),
anywhere under my home, each sheet once.  Every line since then has two numbers, the first and the sealed.  Forms read:
  (A)  item N: CAME|did not come: ...  (first a, sealed b)
  (S1) item N (odds b, first number a): CAME|did not come: ...        (a missing first number, or "first number the same": the sealed one)
  (S2) N | words | a → b | came|did not come | ...                      (one number: both)
Score files are found by name (score*.md, score*.out) and by what they hold (a line "SCORE: N of M came").  Left out:
the earlier counts' own files and their copies, copies in hold, trial, dry, stage or final folders, texts kept as
read, first runs, trials on made-up rows; and of several files with one sheet's fingerprint all but the latest.  Each
sheet read must give its own tally.  The kinds are taken from the path as the sealed sheet fixes them.
usage: count5_d.py OUT.json   (writes rows.json beside it)"""
import re, os, sys, json, subprocess, time, hashlib, glob
HOME = '/home/agent3/'; T1 = os.path.getmtime(HOME + 'odds4/seal.sha256'); T2 = os.path.getmtime(HOME + 'odds5/seal.sha256')
PRUNE = r'\./(site|\.claude|lean/\.lake|shelf-runs)/'
found = subprocess.run("cd /home/agent3 && find . -path ./site -prune -o -path ./.claude -prune -o -path ./lean/.lake -prune -o -path ./shelf-runs -prune -o \\( -name 'score*.md' -o -name 'score*.out' \\) -type f -print", shell=True, capture_output=True, text=True).stdout.split()
other = subprocess.run("cd /home/agent3 && grep -rlE --include='*.out' --include='*.md' '^SCORE: [0-9]+ of [0-9]+ came' . 2>/dev/null", shell=True, capture_output=True, text=True).stdout.split()
found = sorted(set(f[2:] for f in found + other if not re.match(PRUNE, f) and T1 < os.path.getmtime(HOME + f[2:]) < T2))
SKIP = [(r'^odds[2345]/', 'an earlier count\'s own file or its copy, or this count\'s'), (r'(^|/)[^/]*hold[^/]*/|/trial|/stage|/final|/dry', 'a copy in a hold, trial, dry, stage or final folder'), (r'first-run', 'a first run; a later run of the same sheet stands'), (r'as-read|as-first-read|before', 'a text kept as it was read or as it stood before'), (r'made-up|made_up|/test-|planted', 'a trial on made-up or planted rows')]
left_out = {}
for f in found:
    for rx, why in SKIP:
        if re.search(rx, f): left_out[f] = why; break
cand = [f for f in found if f not in left_out]
A = re.compile(r'(?m)^item (\S+): (CAME|did not come).*\(first (0\.\d+|1\.0+|1|0), sealed (0\.\d+|1\.0+|1|0)\)\s*$')
S1 = re.compile(r'(?m)^item (\S+) \(odds (0\.\d+|1\.0+)(?:, first number (0\.\d+|1\.0+|the same))?\): (CAME|did not come)')
S2 = re.compile(r'(?m)^(\d+[a-z]?) \| .*? \| (0\.\d+|1\.0+)(?: → (0\.\d+|1\.0+))? \| (came|did not come) \|')


def read(f):
    t = open(HOME + f, encoding='utf-8', errors='replace').read(); rows = []
    for m in A.finditer(t): rows.append({'item': m.group(1), 'first': float(m.group(3)), 'sealed': float(m.group(4)), 'came': int(m.group(2) == 'CAME')})
    form = 'A'
    if not rows:
        for m in S1.finditer(t): rows.append({'item': m.group(1), 'first': float(m.group(2) if m.group(3) in (None, 'the same') else m.group(3)), 'sealed': float(m.group(2)), 'came': int(m.group(4) == 'CAME')})
        form = 'S1'
    if not rows:
        for m in S2.finditer(t): rows.append({'item': m.group(1), 'first': float(m.group(2)), 'sealed': float(m.group(3) or m.group(2)), 'came': int(m.group(4) == 'came')})
        form = 'S2'
    tall = re.search(r'(?m)^SCORE: (\d+) of (\d+) came', t); fp = re.search(r'fingerprint begins ([0-9a-f]{8})', t)
    return rows, form, (int(tall.group(1)), int(tall.group(2))) if tall else None, fp.group(1) if fp else None


def kind_of(f):
    n = f.rsplit('/', 1)[-1]
    if 'reader-32/' in f or re.search(r'referee|second-look', n): return 'second look or referee'
    if 'visit' in n: return 'visitor'
    if re.search(r'reader|check', n): return 'reader'
    if 'search' in n: return 'search'
    if re.search(r'planner|helpers|instances|identify', n): return 'other instance'
    return 'count or fact'


GROUP = {'second look or referee': 'instance', 'visitor': 'instance', 'reader': 'instance', 'other instance': 'instance', 'search': 'search', 'count or fact': 'count or fact'}
read_all = {f: read(f) for f in cand}
# every score file is led to the sheet it scores; the sheet is hashed; of several scorings of one sheet the latest is read
BY_TABLE = {'regio-year/planets-fill/node-table/score-turn.out': 'regio-year/planets-fill/node-table/expectations-node-table-3.md'}          # the one score file whose name does not give its sheet's


def sheet_file(f):
    if f in BY_TABLE: return BY_TABLE[f]
    d, n = os.path.split(f); stem = re.sub(r'\.(out|md)$', '', n); stem = re.sub(r'-b$', '', stem)          # "-b": a mended scorer's output for the same sheet
    if stem.startswith('score-reader-') and d == 'checking-page': c = 'expect-reader-' + stem[len('score-reader-'):]
    elif stem.startswith('score-check'): c = 'expectations' + stem[len('score-check'):]
    else: c = 'expectations' + stem[len('score'):]
    return os.path.join(d, c + '.md')


sheet_id = {}
for f in cand:
    sf = sheet_file(f); assert os.path.exists(HOME + sf), ('no sheet found for', f, sf); h = hashlib.sha256(open(HOME + sf, 'rb').read()).hexdigest()
    seals = [x for x in glob.glob(os.path.dirname(HOME + sf) + '/*.sha256') if open(x).read().split()[:1] == [h]]; assert seals, ('the sheet has no seal file in its folder', sf)
    fp = read_all[f][3]; assert fp is None or h.startswith(fp), ('the score file prints another fingerprint than its sheet has', f)
    sheet_id[f] = (h[:8], sf)          # eight figures, as the score files print them (sixteen stop the scan that looks for keys before anything is published)
byid = {}
for f in cand: byid.setdefault(sheet_id[f][0], []).append(f)
for h, fs in byid.items():
    if len(fs) > 1:
        fs.sort(key=lambda f: os.path.getmtime(HOME + f))
        for f in fs[:-1]: left_out[f] = 'an earlier scoring of a sheet that a mended scorer scored again; the later scoring is read (%s)' % fs[-1]
cand = [f for f in cand if f not in left_out]
rows = []; sheets = []; unread = []
for f in cand:
    r, form, tall, fp = read_all[f]
    if not r or not tall: unread.append((f, 'lines read: %d' % len(r), 'tally: %s' % (tall,))); continue
    if tall != (sum(x['came'] for x in r), len(r)): unread.append((f, '%d of %d read' % (sum(x['came'] for x in r), len(r)), 'its own tally: %d of %d' % tall)); continue
    k = kind_of(f); sid = sheet_id[f][0]
    for x in r: x.update({'file': f, 'sheet': sid, 'study': f.split('/')[0], 'kind': k, 'group': GROUP[k]})
    rows += r; sheets.append({'file': f, 'form': form, 'kind': k, 'lines': len(r), 'came': sum(x['came'] for x in r), 'two numbers that differ': sum(x['first'] != x['sealed'] for x in r), 'fingerprint': sheet_id[f][0], 'the sheet': sheet_id[f][1], 'written': time.strftime('%-d %B %H:%M', time.gmtime(os.path.getmtime(HOME + f)))})
print('window: after %s and before %s UTC' % (time.strftime('%-d %B %H:%M:%S', time.gmtime(T1)), time.strftime('%-d %B %H:%M:%S', time.gmtime(T2))))
print('score files found in the window: %d; left out: %d; read: %d sheets with %d lines; NOT READ (no lines, no tally, or the tally not reproduced): %d' % (len(found), len(left_out), len(sheets), len(rows), len(unread)))
for u in unread: print('   NOT READ: %s | %s | %s' % u)
assert len(set(s['fingerprint'] for s in sheets)) == len(sheets) == len(set(s['the sheet'] for s in sheets))          # one file a sheet, one sheet a file
br = lambda rs, k: sum((x[k] - x['came']) ** 2 for x in rs) / len(rs); sh = lambda rs: sum(x['came'] for x in rs) / len(rs); mean = lambda rs, k: sum(x[k] for x in rs) / len(rs)


def line(name, rs):
    if not rs: return '%-66s lines   0' % name
    return '%-66s lines %3d | came %3d (%.3f) | mean sealed %.3f, first %.3f | error sealed %.3f, first %.3f' % (name, len(rs), sum(x['came'] for x in rs), sh(rs), mean(rs, 'sealed'), mean(rs, 'first'), br(rs, 'sealed'), br(rs, 'first'))


def rule(first, group):
    if first <= 0.2 or group == 'search': return first
    if group == 'instance': return 0.95 if first > 0.6 else 0.9 if first >= 0.45 else 0.75 if first >= 0.4 else round(first + 0.1, 2)
    return min(0.95, round(first + 0.10, 2))


for x in rows: x['by the rule'] = abs(x['sealed'] - rule(x['first'], x['group'])) < 1e-9
two = [x for x in rows if x['first'] != x['sealed']]; ins = [x for x in rows if x['group'] == 'instance']; cf = [x for x in rows if x['group'] == 'count or fact']
G = [('all lines', rows), ('lines whose two numbers differ', two), ('lines whose two numbers are the same', [x for x in rows if x['first'] == x['sealed']]),
     ('lines sealed as the rule of 6 December gives for their first number', [x for x in rows if x['by the rule']]), ('lines sealed otherwise', [x for x in rows if not x['by the rule']]),
     ('instances\' sheets', ins), ('  two numbers differ', [x for x in ins if x['first'] != x['sealed']]), ('  first 0.45 to 0.6, sealed 0.9', [x for x in ins if 0.45 <= x['first'] <= 0.6 and abs(x['sealed'] - 0.9) < 1e-9]), ('  first above 0.6, sealed 0.95', [x for x in ins if x['first'] > 0.6 and abs(x['sealed'] - 0.95) < 1e-9]),
     ('  first 0.4 to below 0.45, sealed 0.75', [x for x in ins if 0.4 <= x['first'] < 0.45 and abs(x['sealed'] - 0.75) < 1e-9]), ('  first above 0.2 and below 0.4, 0.1 more', [x for x in ins if 0.2 < x['first'] < 0.4 and abs(x['sealed'] - x['first'] - 0.1) < 1e-9]), ('  sealed at 0.9 or more', [x for x in ins if x['sealed'] >= 0.9]), ('  sealed otherwise than the rule gives', [x for x in ins if not x['by the rule']]),
     ('sheets about counts and facts', cf), ('  two numbers differ', [x for x in cf if x['first'] != x['sealed']]), ('  first above 0.2, 0.10 more', [x for x in cf if x['first'] > 0.2 and abs(x['sealed'] - min(0.95, x['first'] + 0.10)) < 1e-9 and x['first'] != x['sealed']]), ('  first above 0.2, the two numbers the same (not raised)', [x for x in cf if x['first'] > 0.2 and x['first'] == x['sealed']]), ('  sealed otherwise than the rule gives', [x for x in cf if not x['by the rule']]),
     ('searches\' sheets', [x for x in rows if x['group'] == 'search']), ('lines first written at 0.2 or less', [x for x in rows if x['first'] <= 0.2])]
for k in ('second look or referee', 'reader', 'visitor', 'other instance', 'count or fact', 'search'): G.append(('kind: ' + k, [x for x in rows if x['kind'] == k]))
for st in sorted(set(x['study'] for x in rows)): G.append(('study: ' + st, [x for x in rows if x['study'] == st]))
out = {'window': [T1, T2], 'sheets': sheets, 'left_out': left_out, 'unread': unread, 'lines': len(rows), 'groups': {}}
for name, rs in G:
    print(line(name, rs)); out['groups'][name] = {'lines': len(rs), 'came': sum(x['came'] for x in rs), 'share': sh(rs) if rs else None, 'sealed': mean(rs, 'sealed') if rs else None, 'first': mean(rs, 'first') if rs else None, 'error sealed': br(rs, 'sealed') if rs else None, 'error first': br(rs, 'first') if rs else None}
for key, title in (('sealed', 'by the sealed odds (all lines):'), ('first', 'by the first numbers (all lines):')):
    print(title); out['bands by ' + key] = []
    for lo, hi in ((-0.01, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 0.94), (0.94, 1.01)):
        rs = [x for x in rows if lo < x[key] <= hi]; print('   ' + line('above %.2f up to %.2f' % (max(lo, 0), hi), rs)); out['bands by ' + key].append({'lo': max(lo, 0), 'hi': hi, 'lines': len(rs), 'came': sum(x['came'] for x in rs), 'mean': mean(rs, key) if rs else None})
print('sheet by sheet:')
for s in sheets: print('   %-62s %-2s %-22s lines %2d came %2d differ %2d   %s' % (s['file'], s['form'], s['kind'], s['lines'], s['came'], s['two numbers that differ'], s['written']))
print('left out: %d' % len(left_out))
for f in sorted(left_out): print('   %s: %s' % (f, left_out[f]))
json.dump(out, open(sys.argv[1], 'w'), indent=1); json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'rows.json'), 'w'), indent=0)
