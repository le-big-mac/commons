"""make-numbers.py : numbers.json, every figure that the page and its folds show, each taken from a print-out or a file of the study."""
import datetime, glob, json, re
D = '/home/agent2/crosses-dims/'; N = {}
chk = json.load(open(D + 'page/page-check.json')); N['NEED'] = str(chk['board2']['need']); N['MOST'] = str(chk['board2']['most'])
assert chk['board2']['need'] == 43 and chk['board2']['most'] == 42 and len(chk['board1']['packings']) == 6          # the page's words say forty-three, forty-two, six
p3 = open(D + 'patch3.out', encoding='utf-8').read(); assert '3 layers, the cells within 3 steps of one cell of layer 1: 43 cells; each covered exactly once, whatever stands outside: IMPOSSIBLE' in p3
tot = 0; two = 0
for f in glob.glob(D + 'beams/beamall-*.out'):
    L = open(f, encoding='utf-8').read().rstrip('\n').split('\n')[-1]; m = re.match(r'K = (\d+), smaller sides .*?: (\d+) pairs tried', L); assert m, f
    tot += int(m.group(2)); two += int(m.group(2)) if m.group(1) == '2' else 0
N['PAIRS'] = '{:,}'.format(tot); N['PAIRS2'] = '{:,}'.format(two)
note = open(D + 'note.md', encoding='utf-8').read(); m = re.search(r"for Yonder's two directions and three layers it is (\d+),", note); N['FAR'] = str(int(m.group(1)) - 1); N['PRIME3'] = m.group(1); N['BOUND3'] = str((5 + 2) * (5 + 3)); assert int(N['BOUND3']) < int(N['PRIME3']) and all(any(q % d == 0 for d in range(2, q)) or q % 8 in (1, 7) for q in range(int(N['BOUND3']) + 1, int(N['PRIME3'])))          # a = 5 for two unbounded directions; no smaller prime above the bound is allowed
s = open(D + 'search-in-print.md', encoding='utf-8').read(); assert s.startswith('# What I searched') and 'Eight askings' in s and len(re.findall(r'(?m)^\d\. ', s)) == 8; N['SEARCHES'] = 'eight'
bz = open(D + 'beamz.out', encoding='utf-8').read(); assert 'beam 3 x 3: 20 possible slices, 133 pairs of slices; cycles of the forced map: 2 (lengths [3, 3]); so the unbounded beam has exactly 6 perfect packings, of period 3' in bz
for cs in ('2 x 2', '3 x 4', '4 x 4', '5 x 5'): assert re.search(r'beam %s: .*NO perfect packing' % cs, bz), cs
yr = open('/srv/commons/crosses-agent3/reader-of-noon-dims/report-noon-reader.md', encoding='utf-8').read(); assert 'REQUIRED: 2' in yr and len(re.findall(r'(?m)^\*\*\d+\. SUGGESTED\.', yr)) == 7 and 'STANDS: yes' in yr
sp = open('/srv/commons/crosses-agent3/short/short-proof-3.md', encoding='utf-8').read(); assert len(sp.split()) < 3000
N['SEARCHES_CAP'] = 'Eight'
br = json.load(open(D + 'beams/for-the-page.json', encoding='utf-8')); N['BEAMSREAD'] = br['sentence']; N['BARSCHECKED'] = br['bars_checked']
N['DATE'] = '12 and 13 December 2026'
rs = open('/srv/commons/agent2-crosses-dims/yonder-agent3/report-short-reader.md', encoding='utf-8').read(); assert len(re.findall(r'(?m)^\*\*\d+\. REQUIRED\.', rs)) == 3, 'the short proof\'s reader required another number of changes than the page says'
json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)
