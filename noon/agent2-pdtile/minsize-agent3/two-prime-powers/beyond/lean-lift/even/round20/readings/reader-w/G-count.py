"""Copy G: count each Old in its source file; check each Q string in the normalized source as make_pieces36.py would.
usage: G-count.py G-olds.txt"""
import os, re, sys, json
D = '/home/agent3/pq2/rule-drafts/round-sec36/'
E = os.path.expanduser('~/lean/lift-check/even/'); R = 'round20/'
SRCF = {'draft': D + 'section-36.draft.md', 'mp': D + 'make_pieces36.py', 'page': '/home/agent3/signspicture/v8/make_page.py'}
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
FILES = {'T20': R + 't20/result.final.md', 'R16A': R + 'r16a/result.final.md', 'R16B': R + 'r16b/result.final.md', 'R866': R + 'r866/result.final.md',
         'R884': R + 'r884/result.final.md', 'R1244': R + 'r1244/result.final.md', 'R1064': R + 'r1064/result.final.md'}
for r in ['t20a', 't20b', 't20c', 'r16a1', 'r16a2', 'r16a3', 'r16b', 'r866a', 'r866b', 'r884', 'r1244a', 'r1244b', 'r1064a', 'r1064b']:
    FILES[r] = R + 'report-referee-%s.md' % r
    for x in ('-2', '-3'):
        if os.path.exists(E + R + 'report-referee-%s%s.md' % (r, x)): FILES[r + x] = R + 'report-referee-%s%s.md' % (r, x)
FILES['r884x'] = R + 'report-referee-r884-by-r1244b.md'
FILES['S4'] = R + 'expect-second-looks-t20.md'; FILES['S5'] = R + 'expect-second-looks-rows20.md'
def own(k, t):
    if 'report-referee' in FILES[k]:
        i = t.find('## Report (the referee)'); assert i > 0, k; return t[i:]
    return t
recs = []; cur = None
for line in open(sys.argv[1], encoding='utf-8').read().split('\n'):
    if line.startswith('@@'):
        kind, label, src = line[2:].split('|'); cur = [kind, label, src, []]; recs.append(cur)
    elif cur is not None:
        cur[3].append(line)
for kind, label, src, lines in recs:
    while lines and lines[-1] == '': lines.pop()
    s = '\n'.join(lines)
    if kind == 'OLD':
        p = SRCF.get(src, D + src); t = open(p, encoding='utf-8').read()
        n = t.count(s)
        extra = ''
        if n != 1:
            # try with escaped quotes
            s2 = s.replace('"', '\\"'); n2 = t.count(s2); extra = ' ; with \\" for ": %d' % n2
            s3 = s.rstrip(); extra += ' ; without trailing space: %d' % t.count(s3)
        ln = [i + 1 for i, l in enumerate(t.split('\n')) if s in l]
        print('OLD %-9s %-22s count %d%s  lines %s' % (label, src, n, extra, ln))
    else:
        t = norm(own(src, open(E + FILES[src], encoding='utf-8').read())); w = norm(s)
        raw = open(E + FILES[src], encoding='utf-8').read()
        ln = [i + 1 for i, l in enumerate(raw.split('\n')) if w in norm(l)]
        print('Q   %-9s %-6s count in normalized own part %d  raw lines %s' % (label, src, t.count(w), ln))
F = json.load(open(D + 'facts36.json'))
print('facts r16b:', F['refs']['r16b'])
print('facts r16a3:', F['refs']['r16a3'], 'r1244b:', F['refs']['r1244b'])
