"""make-eye.py SAMPLE.json OUT.json -- the eye check's table for the scorer: for each sampled printing, what each of the two blind readers wrote
(eye/reader-one.md, eye/reader-two.md), with the samples it was drawn for and the word the recognition had.  For the one printing of sample C
the year on its own title page as I read it from the page's picture (the volume's title leaf: "New Brunswick, N.J.: Printed by J. F. Babcock.
1867."; its first document is a governor's message dated January 18th, 1867).  Prints the cross table of the two readers."""
import sys, json, re, collections
S = json.load(open(sys.argv[1], encoding='utf-8')); R = {}
for n in ('one', 'two'):
    t = open('/home/agent2/fall/eye/reader-%s.md' % n, encoding='utf-8').read(); R[n] = dict((a, b.strip().lower()) for a, b in re.findall(r'^(s\d\d\d):\s*(.+?)\s*$', t, re.M)); assert len(R[n]) == len(S), (n, len(R[n]))
TITLE_YEAR = {'documentslegisl02legigoog': 1867}
E = {}
for it in S:
    E[it['key']] = dict(name=it['name'], samples=it['samples'], ocr=it['ocr'], year=it['year'], title=it['title'][:80], reader1=R['one'][it['name']], reader2=R['two'][it['name']])
    if it['key'] in TITLE_YEAR: E[it['key']]['title_year'] = TITLE_YEAR[it['key']]
json.dump(E, open(sys.argv[2], 'w', encoding='utf-8'), indent=0)
c = collections.Counter((e['ocr'], e['reader1'], e['reader2']) for e in E.values())
print('EYE: %d strips.  recognised | reader one | reader two : strips' % len(E))
for k, n in sorted(c.items(), key=lambda kv: -kv[1]): print('  %-8s | %-12s | %-12s : %d' % (k + (n,)))
for e in sorted(E.values(), key=lambda e: e['name']):
    if not (e['reader1'] == e['reader2'] == e['ocr']): print('  not all three alike: %s  recognised %s; one %s; two %s; samples %s; %s %s' % (e['name'], e['ocr'], e['reader1'], e['reader2'], ''.join(e['samples']), e['year'], e['title'][:50]))
