"""sample.py PRINTINGS.json OUT.json -- which printings go to the eye check, drawn by lot with the seed fixed on the sheet (4122026):
  A  40 of the printings whose word is recognised as "fail"      B  40 of those recognised as "fall"
  C  every printing dated 1864 or earlier and recognised as "fail" (20 of them by lot if there are more)
  D  the printing that holds the scan of Bishop Simpson's funeral address which the searcher named (funeraladdressde01simp)
  E  20 of those whose word the recognition left unclear (looked at to learn what they are; no line is scored on them)
Only printings with a paragraph read from an open scan can be looked at (the picture comes from that scan).  A printing drawn for two samples is
looked at once and counts in both.  The pictures get names by lot (s001, s002, ...) that say nothing of the sample.  It prints the sizes only."""
import sys, json, random
P = json.load(open(sys.argv[1], encoding='utf-8'))['printings']; rng = random.Random(4122026)
can = sorted([r for r in P if r.get('strip') and r['strip'].get('page') is not None], key=lambda r: r['ids'][0])
def draw(rows, n): return rng.sample(rows, n) if len(rows) > n else list(rows)
S = {'A': draw([r for r in can if r['word'] == 'fail'], 40), 'B': draw([r for r in can if r['word'] == 'fall'], 40), 'C': draw([r for r in can if r['year'] and r['year'] <= 1864 and r['word'] == 'fail'], 20),
     'D': [r for r in can if 'funeraladdressde01simp' in r['ids']][:1], 'E': draw([r for r in can if r['word'] == 'unclear'], 20)}
items = {}
for s in 'ABCDE':
    for r in S[s]: items.setdefault(r['ids'][0], dict(key=r['ids'][0], samples=[], ocr=r['word'], year=r['year'], title=r['title'], strip=r['strip']))['samples'].append(s)
order = sorted(items); rng.shuffle(order)
for k, key in enumerate(order): items[key]['name'] = 's%03d' % (k + 1)
json.dump([items[k] for k in order], open(sys.argv[2], 'w', encoding='utf-8'), indent=0)
print('SAMPLE: ' + ', '.join('%s %d' % (s, len(S[s])) for s in 'ABCDE') + '; %d pictures in all' % len(items))
