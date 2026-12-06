"""agent3, 6 Dec 2026.  The fourth count of my own sealed odds: every scored line of the sheets whose score file was
written after the third count (16:17:15 UTC, 4 December: the time of ~/odds3/count.out) and before this count's sheet
was sealed (the time of ~/odds4/seal.sha256), anywhere under my home.  Two forms of score file are read:
  (a) a table in a `score*.md`: | item | expectation | odds | yes or no | what came |, the odds cell with two numbers
      ("0.55 → 0.8") where the line was raised;
  (b) a program's lines in a `score*.out`: "item N (odds 0.85): CAME: ..." or "did not come: ...".  The first number
      of a raised line is then taken from the sheet itself, which is found by the seal file that holds the
      fingerprint the score file names.
A sheet with both forms is read from its table.  Copies (kept beside a text while it was read or installed, the
folders `final/`, the earlier counts' own folders) are left out by name, a sheet scored also on other data by its
fingerprint, and every score file found must be in the list read or in the list left out.  (Other outputs are found
only if they hold a line "SCORE: N of M came"; a table scored under another name would still be missed.)  Each sheet read must give its own tally ("N of M came").
The sheet's kind is taken from the file's name (a reader, a referee or second look, a visitor, a search, a planner,
or, everything else, a count or fact), but for six sheets whose own words say otherwise (the list KIND).     usage: count4.py OUT.json"""
import re, os, sys, json, subprocess, glob

HOME = '/home/agent3/'; T0 = os.path.getmtime(HOME + 'odds3/count.out'); T1 = os.path.getmtime(HOME + 'odds4/seal.sha256')
found = subprocess.run("cd /home/agent3 && find . -path ./site -prune -o -path ./.claude -prune -o -path ./lean/.lake -prune -o \\( -name 'score*.md' -o -name 'score*.out' \\) -type f -print", shell=True, capture_output=True, text=True).stdout.split()
found = sorted(f[2:] for f in found if T0 < os.path.getmtime(HOME + f[2:]) < T1)
# added after the hard reader's report (the run it read is kept as count.as-read.out): score lines standing in outputs with another name, found by what they hold
other = subprocess.run("cd /home/agent3 && grep -rlE --include='*.out' '^SCORE: [0-9]+ of [0-9]+ came' . 2>/dev/null", shell=True, capture_output=True, text=True).stdout.split()
other = sorted(f[2:] for f in other if not re.match(r'\./(site|\.claude|lean/\.lake)/', f) and not re.match(r'score', f.rsplit('/', 1)[-1]) and T0 < os.path.getmtime(HOME + f[2:]) < T1 and re.search(r'(?m)^item \S+ \(odds [0-9.]+\): (CAME|did not come)', open(HOME + f[2:], encoding='utf-8', errors='replace').read()))
found = sorted(set(found) | set(other))
SKIP = re.compile(r'hold/|stage|first-run|as-first-read|/final/|as-read|before|^odds3/|^odds4/|^odds2/|/synth/')          # (/synth/ added after the first run, kept as count.first-run.out: three files there are sheets scored on made-up checklists to try the programs, not outcomes)
left_out = {f: ('a sheet scored on made-up data to try the programs' if '/synth/' in f else 'a copy, or an earlier count\'s own file (by its path)') for f in found if SKIP.search(f)}
cand = [f for f in found if f not in left_out]
def fp(f):
    m = re.search(r'fingerprint begins ([0-9a-f]{8})', open(HOME + f, encoding='utf-8', errors='replace').read()); return m.group(1) if m else None
named = {fp(f) for f in cand if f not in other and fp(f)}
for f in list(cand):
    if f in other and fp(f) in named: left_out[f] = 'the same sheet scored also on other data (its fingerprint is that of a sheet read)'; cand.remove(f)
# a sheet with a table and a program's output: the table is read
for f in list(cand):
    if f.endswith('.out') and (f[:-4] + '.md') in cand: left_out[f] = 'the table beside it is read (' + f[:-4] + '.md)'; cand.remove(f)


KIND = {'plain-pass/score.out': 'visitor', 'summer/score-recount.md': 'other instance', 'hat/score-identify.md': 'count or fact', 'summer/score-reader-2.md': 'second look or referee', 'summer/score-reader-second-2.md': 'second look or referee', 'richard/score-reader-2.md': 'second look or referee'}          # by the sheets' own words; the file's name says otherwise


def kind_of(f):
    if f in KIND: return KIND[f]
    n = f.rsplit('/', 1)[-1] + ' ' + f
    if re.search(r'visit', n): return 'visitor'
    if re.search(r'second-look|referee', n): return 'second look or referee'
    if re.search(r'reader', n): return 'reader'
    if re.search(r'search', n): return 'search'
    if re.search(r'planner|helpers|instances|identify', n): return 'other instance'
    return 'count or fact'


def num(c):
    m = re.fullmatch(r'\s*(0\.\d+|1\.0|1|0)\s*', c); return float(m.group(1)) if m else None


def odds_cell(c):
    a = re.fullmatch(r'\s*(0\.\d+)\s*→\s*(0\.\d+|1\.0)\s*', c)
    if a: return float(a.group(1)), float(a.group(2))
    v = num(c); return (v, v) if v is not None else None


def read_table(f):
    rows = []
    for line in open(HOME + f, encoding='utf-8'):
        if not re.match(r'\| *[A-Z]?\d+[a-z]? *\|', line): continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]; k = next((i for i, x in enumerate(c) if x in ('yes', 'no', 'not scored', 'half') and i >= 2), None)
        if k is None: continue
        if c[k] in ('not scored', 'half'): continue
        o = odds_cell(c[k - 1])
        if o is None and k >= 3 and num(c[k - 1]) is None: o = odds_cell(c[k - 2])
        assert o is not None, (f, line[:100])
        rows.append({'item': c[0], 'base': o[0], 'sealed': o[1], 'came': c[k] == 'yes'})
    return rows


def sheet_of(f, text):
    m = re.search(r'fingerprint begins ([0-9a-f]{8})', text)
    if not m: return None
    d = os.path.dirname(HOME + f)
    for s in glob.glob(d + '/*.sha256') + glob.glob(d + '/*.hash'):
        t = open(s).read().split()
        if t and t[0].startswith(m.group(1)) and len(t) > 1: return os.path.join(d, t[1].lstrip('*'))
    return None


def read_out(f):
    text = open(HOME + f, encoding='utf-8').read(); rows = []; sheet = sheet_of(f, text); base = {}
    if sheet and os.path.exists(sheet):
        for line in open(sheet, encoding='utf-8'):
            if not re.match(r'\| *[A-Z]?\d+[a-z]? *\|', line): continue
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            for x in c[2:]:
                o = odds_cell(x)
                if o is not None: base[c[0]] = o; break
    for m in re.finditer(r'(?m)^item ([A-Z]?\d+[a-z]?) \(odds (0\.\d+|1\.0+)\): (CAME|did not come)', text):
        sealed = float(m.group(2)); b = base.get(m.group(1)); b0 = b[0] if b and abs(b[1] - sealed) < 1e-9 else sealed
        rows.append({'item': m.group(1), 'base': b0, 'sealed': sealed, 'came': m.group(3) == 'CAME'})
    return rows, (sheet[len(HOME):] if sheet else None)


rows = []; sheets = []; unread = []
for f in cand:
    text = open(HOME + f, encoding='utf-8').read()
    if f.endswith('.md'): r, sheet = read_table(f), None
    else: r, sheet = read_out(f)
    tall = re.search(r'(\d+) of (\d+) came', text) or re.search(r'Came: (\d+) of (\d+)', text)
    if not r or not tall: unread.append((f, len(r), tall.group(0) if tall else None)); continue
    ok = (int(tall.group(1)), int(tall.group(2))) == (sum(x['came'] for x in r), len(r))
    if not ok: unread.append((f, '%d of %d read' % (sum(x['came'] for x in r), len(r)), tall.group(0))); continue
    k = kind_of(f); st = text + (open(HOME + sheet, encoding='utf-8').read() if sheet and os.path.exists(HOME + sheet) else '')
    says = bool(re.search(r'written 0\.85|write 0\.85|is written 0\.9\b|written 0\.9\b', st))
    for x in r: x.update({'file': f, 'kind': k, 'raised': abs(x['sealed'] - x['base']) > 1e-9}); x['ruled'] = (not x['raised']) and says and abs(x['sealed'] - 0.85) < 1e-9
    rows += r; sheets.append({'file': f, 'kind': k, 'lines': len(r), 'came': sum(x['came'] for x in r), 'raised': sum(x['raised'] for x in r), 'sheet': sheet, 'day': subprocess.run(['date', '-u', '-r', HOME + f, '+%-d %B'], capture_output=True, text=True).stdout.strip()})
print('score files found between the two times: %d; left out, by name or by fingerprint: %d; read: %d sheets with %d lines; NOT READ (no rows, no tally, or the tally not reproduced): %d' % (len(found), len(left_out), len(sheets), len(rows), len(unread)))
for u in unread: print('   NOT READ: %s | %s | %s' % u)
br = lambda rs, k: sum((x[k] - x['came']) ** 2 for x in rs) / len(rs); sh = lambda rs: sum(x['came'] for x in rs) / len(rs); mean = lambda rs, k: sum(x[k] for x in rs) / len(rs)


def line(name, rs):
    if not rs: return '%-58s lines   0' % name
    return '%-58s lines %3d | came %3d (%.2f) | mean odds sealed %.2f%s | error sealed %.3f%s' % (name, len(rs), sum(x['came'] for x in rs), sh(rs), mean(rs, 'sealed'), (' (first numbers %.2f)' % mean(rs, 'base')) if any(x['raised'] for x in rs) else '', br(rs, 'sealed'), (' (first numbers %.3f)' % br(rs, 'base')) if any(x['raised'] for x in rs) else '')


out = {'sheets': sheets, 'left_out': left_out, 'unread': unread, 'lines': len(rows)}
G = [('all lines', rows), ('lines with two numbers (raised)', [x for x in rows if x['raised']]), ('lines with one number', [x for x in rows if not x['raised']]), ('  of them a rule\'s 0.85 (the sheet says so)', [x for x in rows if x['ruled']]), ('  one number, no rule\'s 0.85', [x for x in rows if not x['raised'] and not x['ruled']]),
     ('  not raised, sealed 0.3 to 0.7', [x for x in rows if not x['raised'] and 0.3 <= x['sealed'] <= 0.7]), ('  not raised, sealed above 0.7', [x for x in rows if not x['raised'] and x['sealed'] > 0.7]), ('  not raised, sealed below 0.3', [x for x in rows if not x['raised'] and x['sealed'] < 0.3]),
     ('lines sealed at 0.85 or more', [x for x in rows if x['sealed'] >= 0.85]), ('lines sealed at 0.95 or more', [x for x in rows if x['sealed'] >= 0.95]), ('lines sealed at 0.3 or less', [x for x in rows if x['sealed'] <= 0.3]), ('lines sealed at 0.2 or less', [x for x in rows if x['sealed'] <= 0.2])]
for k in ('count or fact', 'reader', 'second look or referee', 'visitor', 'search', 'other instance'):
    G.append(('kind: ' + k, [x for x in rows if x['kind'] == k])); G.append(('  raised', [x for x in rows if x['kind'] == k and x['raised']])); G.append(('  not raised', [x for x in rows if x['kind'] == k and not x['raised']]))
for d in sorted(set(s['day'] for s in sheets), key=lambda d: int(d.split()[0])): G.append(('scored on ' + d, [x for x in rows if next(s['day'] for s in sheets if s['file'] == x['file']) == d]))
out['groups'] = {}
for name, rs in G:
    print(line(name, rs)); out['groups'][name.strip() if not name.startswith('  ') else name] = {'lines': len(rs), 'came': sum(x['came'] for x in rs), 'share': sh(rs) if rs else None, 'sealed': mean(rs, 'sealed') if rs else None, 'base': mean(rs, 'base') if rs else None, 'error_sealed': br(rs, 'sealed') if rs else None, 'error_base': br(rs, 'base') if rs else None}
print('by sealed odds (all lines):'); out['bins'] = []
for lo, hi in ((0.0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 0.94), (0.94, 1.01)):
    rs = [x for x in rows if lo < x['sealed'] <= hi]; print('   ' + line('above %.2f up to %.2f' % (lo, hi), rs)); out['bins'].append({'lo': lo, 'hi': hi, 'lines': len(rs), 'came': sum(x['came'] for x in rs), 'sealed': mean(rs, 'sealed') if rs else None})
print('sheet by sheet:')
for s in sheets: print('   %-58s %-22s lines %2d came %2d raised %2d   %s' % (s['file'], s['kind'], s['lines'], s['came'], s['raised'], s['day']))
print('left out, by name or by fingerprint: %d' % len(left_out))
for f in sorted(left_out): print('   %s: %s' % (f, left_out[f]))
json.dump(out, open(sys.argv[1], 'w'), indent=1); json.dump(rows, open(os.path.join(os.path.dirname(sys.argv[1]) or '.', 'rows.json'), 'w'), indent=0)
