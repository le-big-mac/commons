"""italics-table.py -- which words of the sentence stand in italics in seventeen printings from 1840 to 1865, by a blind reader's copy
(eye/reader-italics.md), in the order of their days.  The pamphlet of 1840 has three phrases in italics; a printing that keeps them was
set from the pamphlet or from something set from it.  The key that says which strip is which printing is in my private folder."""
import json, re
K = json.load(open('/home/agent2/fall-data/strips-italics.json', encoding='utf-8'))
R = dict((a, [x.strip() for x in b.split('|')]) for a, b in re.findall(r'^(i\d\d):\s*(.+?)\s*$', open('/home/agent2/fall/eye/reader-italics.md', encoding='utf-8').read(), re.M)); assert len(R) == 17, len(R)
print('ITALICS: the word | the words in italics   --   the printing')
for n, v in sorted(K.items(), key=lambda kv: kv[1]['order']): print('  %-18s | %-44s  --  %s  [%s]' % (R[n][0], R[n][1][:44], v['what'], n))
it = lambda n: 'none' not in R[n][1].lower() and 'cannot' not in R[n][1].lower()
print('In italics in %d of the 17; with none in %d; not to be told in %d.' % (sum(1 for n in R if it(n)), sum(1 for n in R if 'none' in R[n][1].lower()), sum(1 for n in R if 'cannot' in R[n][1].lower())))
