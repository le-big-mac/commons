"""agent3, 30 November 2026.  Reads the words reader's report on section 37 and lists every pair that it gives in the form
``Old`` -> ``New`` (double backticks, an arrow between), with the number of the finding it stands under and the source
files in which the Old stands, and how often.  usage: parse_findings_w.py REPORT [OUT.json]"""
import json, os, re, sys
t = open(sys.argv[1], encoding='utf-8').read(); i = t.index('## Report'); t = t[i:]
SRC = ['section-37.draft.md', 'make_pieces37.py', 'make_small37.py', 'build_sec37.py', 'slips.txt', 'index-line37.txt', 'owner-note37.txt', 'signs-print37.txt',
       os.path.expanduser('~/signspicture/v9/make_page.py'), os.path.expanduser('~/signspicture/v9/data.py'), os.path.expanduser('~/signspicture/v9/v9_patch.py')]
TXT = {p: open(p, encoding='utf-8').read() for p in SRC}
heads = [(m.start(), m.group(1)) for m in re.finditer(r'(?m)^(?:\*\*)?(\d+)\. ', t)]
def finding(pos):
    f = '?'
    for s, n in heads:
        if s <= pos: f = n
    return f
pairs = []
for m in re.finditer(r'``(.+?)``\s*→\s*``(.+?)``', t, re.S):
    old, new = m.group(1), m.group(2)
    where = [(os.path.basename(p), TXT[p].count(old)) for p in SRC if old in TXT[p]]
    pairs.append({'finding': finding(m.start()), 'old': old, 'new': new, 'where': where})
for k, p in enumerate(pairs):
    print('%2d | finding %s | %s | %s' % (k, p['finding'], p['where'] or 'NOT FOUND IN A SOURCE', p['old'][:64].replace('\n', ' ')))
if len(sys.argv) > 2: json.dump(pairs, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
