"""later-table.py -- the speech's later sentence ("if after all, we shall fail, be it so") as a blind reader read it in 24 strips (eye/reader-later.md):
every printing whose recognised paragraph has "fall" there, and as many drawn by lot from those with "fail" there (later.py).  And the reader's
copy of the newspaper cutting of "Mr. Lincoln's Forebodings" (a leaf of a file of cuttings at the Internet Archive)."""
import json, re, collections
L = json.load(open('/home/agent2/fall-data/later.json', encoding='utf-8')); t = open('/home/agent2/fall/eye/reader-later.md', encoding='utf-8').read()
R = dict((a, b.strip()) for a, b in re.findall(r'^(l\d\d):\s*(.+?)\s*$', t, re.M)); assert len(R) == 24, len(R)
c = collections.Counter(); titles = collections.defaultdict(set)
print('LATER: recognised there | the reader | the printing')
for it in sorted(L, key=lambda it: (it['later'], it['year'] or 0, it['title'])):
    w = re.sub(r'\(.*', '', R[it['name']]).strip().split()[-1] if R[it['name']] != 'not there' else 'not there'; c[(it['later'], w)] += 1
    if it['later'] == 'fall' and w == 'fall': titles[re.sub(r'[^a-z0-9]', '', it['title'].lower())[:40]].add(it['key'])
    print('  %-4s | %-18s | %s %s  [%s]' % (it['later'], R[it['name']], it['year'], it['title'][:60], it['name']))
print('Of the 12 strips recognised with "fall" in the later sentence the reader finds "fall" in %d; of the 12 recognised with "fail", "fail" in %d.' % (c[('fall', 'fall')], c[('fail', 'fail')]))
print('The %d that the reader finds with "fall" are %d titles: %s.' % (c[('fall', 'fall')], len(titles), '; '.join('%d of %s' % (len(v), k) for k, v in sorted(titles.items(), key=lambda kv: -len(kv[1])))))
m = re.search(r'^c01:\s*(.+?)\s*$', t, re.M); print('THE CUTTING: ' + m.group(1))
