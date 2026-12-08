#!/usr/bin/env python3
# Every serious and moderate finding in the checker's reports (~/night/check/check-*.md), one row each:
#   report, day (from the report's own START line, else the file's time), kind of read, weight (S or M), label, title, first 900 characters of the body.
# Writes ~/checks/out/findings.tsv. Prints only how the parsing went (how many reports gave items, and declared counts against extracted ones).
import re, os, sys, glob, datetime, csv
D = os.path.expanduser('~/night/check/'); OUT = os.path.expanduser('~/checks/out/'); os.makedirs(OUT, exist_ok=True)
MON = {'November': 11, 'December': 12}
def when(name, text):
    for m in re.finditer(r'(?:START|Started|Begun)[^\n]{0,40}?(\d{1,2}):(\d\d)[^\n]{0,30}?(\d{1,2}) (November|December)(?: 2026)?', text):
        h, mi, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if h < 24 and mi < 60 and 1 <= d <= 31: return datetime.datetime(2026, MON[m.group(4)], d, h, mi), 'start'
    return datetime.datetime.fromtimestamp(os.path.getmtime(D + name), datetime.timezone.utc).replace(tzinfo=None), 'file'
def kind(text):
    # from the report's first line (its title), by the first rule that fits
    t = text.split('\n')[0].lower()
    if re.search(r'names of small places|push|fingerprints|drill|rebuilt folder|public copies', t): return 'release'
    if re.search(r'scored|recomputed|run again|own scoring|own program|a confirmation|tried on|first score', t): return 'scoring'
    if re.search(r'design|before sealing|before it is sealed|before the sealing|before its seal', t): return 'design'
    if re.search(r'page|reading|\bread\b|story|section|rewording|notes|mends|"is it darkest', t): return 'page'
    if re.search(r'sheet|year|results|tally', t): return 'scoring'
    return 'other'
SEC = re.compile(r'^#{2,4}\s*(?:\d+\.\s*)?(Serious|Moderate|Minor)\b', re.I)
HEAD = re.compile(r'^(#{1,4})\s')
ITEM = re.compile(r'^(#{2,4}\s*|\*\*\s*|- \*\*\s*)([A-Za-z]{1,2})(\d+)(?:\s*\((serious|moderate|minor)\))?[.:]\s*(.*)$')
NUM = re.compile(r'^(\d+)\.\s+\*\*(.*)$')
def items(text):
    out = []; sec = None; cur = None
    for line in text.split('\n'):
        s = SEC.match(line)
        if s: sec = s.group(1).capitalize(); cur = None; continue
        m = ITEM.match(line)
        if m:
            form, lab, said = m.group(1), m.group(2), m.group(4)
            head = form.startswith('#')
            if said: w = {'serious': 'S', 'moderate': 'M', 'minor': 'm'}[said.lower()]
            elif sec in ('Serious', 'Moderate'): w = sec[0] if (lab.isupper() or not head) and not (lab == 'S' and False) else 'm'
            elif sec == 'Minor': w = 'm'
            elif head and lab == 'S': w = 'S'
            elif head and lab in ('M', 'N'): w = 'M'
            else: w = 'x'
            if sec in ('Serious', 'Moderate') and lab.islower(): w = 'm' if lab in ('m', 'n', 'p') and sec == 'Moderate' and False else w
            if form.startswith('- ') and lab not in ('S', 'M', 'N', 'P', 'F'): w = 'x'
            if w == 'x': 
                if cur is not None: cur[3].append(line)
                continue
            cur = [w, lab + m.group(3), m.group(5).strip().strip('*').strip(), []]; out.append(cur); continue
        n = NUM.match(line)
        if n and sec in ('Serious', 'Moderate'):
            cur = [sec[0], sec[0] + n.group(1), n.group(2).strip().strip('*').strip(), []]; out.append(cur); continue
        if n and sec == 'Minor': cur = None; continue
        h = HEAD.match(line)
        if h:
            if len(h.group(1)) <= 2: sec = None
            cur = None; continue
        if cur is not None: cur[3].append(line)
    return [(w, lab, title, ' '.join(' '.join(body).split())[:900]) for w, lab, title, body in out if w in 'SM']
def declared(text):
    S = M = 0; got = False
    for line in text.split('\n'):
        l = line.strip()
        if re.match(r'^(\*\*)?(Findings|Counts|This reading)\b', l) or re.match(r'^Serious \d+', l):
            for m in re.finditer(r'(\d+) serious, (\d+) moderate|serious (\d+), moderate (\d+)|Serious (\d+)[^.\n]*\. Moderate (\d+)', l, re.I):
                g = [x for x in m.groups() if x is not None]; S += int(g[0]); M += int(g[1]); got = True
    return (S, M) if got else None
if __name__ == '__main__':
    rows = []; rep = []
    for f in sorted(glob.glob(D + 'check-*.md')):
        name = os.path.basename(f)
        if name.endswith('-public.md'): continue
        if name.startswith('check-self-'): continue   # the checker's reports on this very study, written after the table was made
        t = open(f, encoding='utf-8', errors='replace').read()
        dt, src = when(name, t); k = kind(t); it = items(t); dec = declared(t)
        rep.append((dt, name, k, src, len([i for i in it if i[0] == 'S']), len([i for i in it if i[0] == 'M']), dec, len(t)))
        for w, lab, title, body in it: rows.append((name.replace('.md', ''), dt.strftime('%Y-%m-%d %H:%M'), k, w, lab, title, body))
    rows.sort(key=lambda r: (r[1], r[0]))
    with open(OUT + 'findings.tsv', 'w', encoding='utf-8') as g:
        g.write('report\twhen\tkind\tweight\tlabel\ttitle\tbody\n')
        for r in rows: g.write('\t'.join(x.replace('\t', ' ') for x in r) + '\n')
    with open(OUT + 'reports.tsv', 'w', encoding='utf-8') as g:
        g.write('when\treport\tkind\twhen_from\tS\tM\tdeclared\tchars\n')
        for r in sorted(rep): g.write('\t'.join(str(x) for x in (r[0].strftime('%Y-%m-%d %H:%M'),) + r[1:]) + '\n')
    n = len(rep); withit = sum(1 for r in rep if r[4] + r[5] > 0); dec = [r for r in rep if r[6] is not None]
    agree = sum(1 for r in dec if (r[4], r[5]) == r[6])
    print(f'{n} reports; dated from their own START line {sum(1 for r in rep if r[3] == "start")}, from the file time {sum(1 for r in rep if r[3] == "file")}')
    print(f'reports that gave at least one serious or moderate item to the parser: {withit}; gave none: {n - withit}')
    print(f'reports with a declared count the second parser could read: {len(dec)}; of those the two parsers agree in {agree}')
    print('disagreeing (parsed S,M against declared):', '; '.join(f"{r[1].replace('.md', '').replace('check-', '')} {r[4]},{r[5]} v {r[6][0]},{r[6][1]}" for r in dec if (r[4], r[5]) != r[6]))
    print('no declared count readable:', ' '.join(r[1].replace('.md', '').replace('check-', '') for r in rep if r[6] is None))
    print('gave none (name only):', ' '.join(r[1].replace('.md', '').replace('check-', '') for r in rep if r[4] + r[5] == 0))
