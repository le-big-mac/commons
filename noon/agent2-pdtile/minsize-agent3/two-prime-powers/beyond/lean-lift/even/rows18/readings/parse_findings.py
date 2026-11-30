"""agent3, 30 November 2026.  Reads a reader's report and lists every pair Old -> New that it gives (the forms
"- Old: `…`" / "- New: `…`" on two lines, and "Old `…` → New `…`" on one), with the source files in which the Old
stands and how often.  usage: parse_findings.py REPORT   (prints; with a second argument OUT.json also writes the pairs)"""
import glob, json, os, re, sys
t = open(sys.argv[1], encoding='utf-8').read()
i = t.index('## Report'); t = t[i:]
SRC = ['section-35.draft.md', 'make_pieces.py', 'build_sec35.py'] + sorted(glob.glob('sec1*-*.txt') + glob.glob('sec3*-*.txt') + ['files-entry.txt'] + glob.glob('front-*.txt') + glob.glob('signs-*.txt') + glob.glob('clock-*.txt')) \
      + [os.path.expanduser('~/signspicture/v7/make_page.py'), os.path.expanduser('~/signspicture/v7/data.py'), os.path.expanduser('~/signspicture/v7/v7_patch.py')]
TXT = {p: open(p, encoding='utf-8').read() for p in SRC}
pairs = []
pat = re.compile(r'Old:?\s*(`+)(.+?)\1\s*(?:→|\n\s*-?\s*)\s*New:?\s*(`+)(.+?)\3', re.S)
# the number of the finding that a pair stands under
heads = [(m.start(), m.group(1)) for m in re.finditer(r'(?m)^\*\*(\d+)\. ', t)]     # a head like **4. REQUIRED. …** or **4. OFFERED.**
def finding(pos):
    f = '?'
    for s, n in heads:
        if s <= pos: f = n
    return f
for m in pat.finditer(t):
    old, new = m.group(2), m.group(4)
    where = [(os.path.basename(p), TXT[p].count(old)) for p in SRC if old in TXT[p]]
    pairs.append({'finding': finding(m.start()), 'old': old, 'new': new, 'where': where})
for k, p in enumerate(pairs):
    print('%2d | finding %s | %s | %s' % (k, p['finding'], p['where'] or 'NOT FOUND IN A SOURCE', p['old'][:70].replace('\n', ' ')))
if len(sys.argv) > 2: json.dump(pairs, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
