"""agent3, 30 November 2026.  Reads a reader's report on section 38 and lists every pair that it gives in the form
``Old`` -> ``New`` (double or single backticks, an arrow between; or "Old: `…`" and "New: `…`" on two lines), with the
number of the finding it stands under, whether that finding's head says REQUIRED or OFFERED, and the source files in
which the Old stands, and how often.  usage: parse_findings38.py REPORT [OUT.json]"""
import json, os, re, sys
t = open(sys.argv[1], encoding='utf-8').read(); i = t.index('## Report'); t = t[i:]
H = os.path.expanduser
SRC = ['section-38.draft.md', 'make_pieces38.py', 'make_small38.py', 'build_sec38.py', 'index-line38.txt', 'owner-note38.txt', 'read38.draft.txt', 'readclock38.draft.txt', 'readsigns38.draft.txt', 'readindex38.draft.txt', 'readowner38.draft.txt',
       H('~/signspicture/v10/make_page.py'), H('~/signspicture/v10/data.py'), H('~/signspicture/v10/v10_patch.py'), H('~/signspicture/v10/v10_patch_b.py')]
SRC = [p for p in SRC if os.path.exists(p)]
TXT = {p: open(p, encoding='utf-8').read() for p in SRC}
heads = [(m.start(), m.group(1), m.group(0)) for m in re.finditer(r'(?m)^\*\*(\d+)(?:\.| \()[^\n]*', t)]
off_from = t.find('## Findings: OFFERED')            # the words reader puts its offered findings under this heading
def finding(pos):
    f, line = '?', ''
    for s_, n, l in heads:
        if s_ <= pos: f, line = n, l
    return f, line
found = []
for pat, go, gn in ((re.compile(r'``(.+?)``\s*→\s*``(.+?)``', re.S), 1, 2), (re.compile(r'(?m)^Old: `([^`\n]+)`[ \t]*\n\s*\nNew: `([^`\n]+)`[ \t]*$'), 1, 2)):
    for m in pat.finditer(t):
        if any(a <= m.start() < b or a < m.end() <= b for a, b, *_ in found): continue
        found.append((m.start(), m.end(), m.group(go), m.group(gn)))
found.sort(); pairs = []
for a, b, old, new in found:
    f, line = finding(a)
    ks = re.findall(r'REQUIRED|OFFERED', line)
    kind = ks[0] if ks else ('OFFERED' if 0 <= off_from < a else 'REQUIRED' if off_from >= 0 else '?')
    where = [(os.path.basename(p), TXT[p].count(old)) for p in SRC if old in TXT[p]]
    pairs.append({'finding': f, 'kind': kind, 'old': old, 'new': new, 'where': where})
for k, p in enumerate(pairs):
    print('%2d | finding %-3s %-8s | %s | %s' % (k, p['finding'], p['kind'], p['where'] or 'NOT FOUND IN A SOURCE', p['old'][:64].replace('\n', ' ')))
print('%d pairs; REQUIRED %d, OFFERED %d, ? %d; not found in a source: %d; found more than once: %d' % (len(pairs), sum(p['kind'] == 'REQUIRED' for p in pairs), sum(p['kind'] == 'OFFERED' for p in pairs), sum(p['kind'] == '?' for p in pairs), sum(not p['where'] for p in pairs), sum(any(c != 1 for _, c in p['where']) or len(p['where']) > 1 for p in pairs)))
if len(sys.argv) > 2: json.dump(pairs, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
