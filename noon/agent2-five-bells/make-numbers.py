"""make-numbers.py -- numbers.json: every figure the write-up uses, counted from the study's own files (the saved answers of the two collections,
the lists of candidates, the sweeps' and the looks' outputs, the table of finds, the scores).  Nothing is typed but the names of the files."""
import csv, glob, json, os, re
U = os.path.expanduser('~/bells/'); DD = os.path.expanduser('~/bells-data/'); N = {}
rd = lambda f: open(U + f, encoding='utf-8').read()
so = rd('search.out').strip().split('\n'); ia = [l for l in so if l.startswith('IA ')]; loc = [l for l in so if l.startswith('LOC ')]
N['ia_askings'] = len(set(l.split(' page ')[0] for l in ia)); N['loc_askings'] = len(set(l.split(' page ')[0] for l in loc)); N['loc_pages'] = sum(int(re.search(r': (\d+) pages in all', l).group(1)) for l in loc)
seen = set()
for f in sorted(glob.glob(DD + 'search/ia-*.json')):
    for h in json.load(open(f, encoding='utf-8')).get('response', {}).get('body', {}).get('hits', {}).get('hits', []): seen.add((h.get('fields', {}).get('identifier'), h.get('fields', {}).get('page_num')))
N['ia_pages'] = len(seen)
C = list(csv.DictReader(open(U + 'candidates.tsv', encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE)); N['cand_rows'] = len(C); N['cand_texts'] = len(set(r['id'] for r in C)); N['cand_undated'] = len(set(r['id'] for r in C if not r['year'].isdigit()))
N['cand_lost'] = N['cand_texts'] - len(set(r['id'] for r in csv.DictReader(open(U + 'candidates.tsv', encoding='utf-8', newline=''), delimiter='\t')))          # texts that the sweeps' reading of the list (which took quotation marks for field marks) ran together with a neighbour
m = re.search(r'^(\d+) texts to look inside', rd('sweep-C-1860.out'), re.M); N['sweepC_texts'] = int(m.group(1))
t = rd('sweep-N-1911.out'); N['sweepN_texts'] = int(re.search(r'^(\d+) texts to look inside', t, re.M).group(1)); N['sweepN_failed'] = len(set(re.findall(r'^== (\S+) \| FAILED', t, re.M)))
t = rd('sweep-unknown.out'); N['sweepU_texts'] = int(re.search(r'^(\d+) texts to look inside', t, re.M).group(1)); m = re.search(r'looked inside (\d+) texts; lent books left alone: (\d+); without recognised text: (\d+); failed: (\d+)', t); N['sweepU_inside'], N['sweepU_lent'], N['sweepU_notext'], N['sweepU_failed'] = map(int, m.groups())
for k, f in (('loc1', None), ('loc2', 'loc-ask.out'), ('loc3', 'loc-ask3.out'), ('loc4', 'loc-ask4.out')):
    if f is None: N['loc1_askings'] = len(glob.glob(DD + 'loc-look/q*.json')); N['loc1_pages'] = int(rd('loc-look.out').split(' pages')[0].split('\n')[-1]); continue
    ls = [l for l in rd(f).strip().split('\n') if re.match(r'\d+ ', l)]; N[k + '_askings'] = len(set(l.split(' ')[0] for l in ls)); N[k + '_noanswer'] = sum(1 for l in ls if 'no answer' in l)
for k, f in (('ia1', 'ia-ask.out'), ('ia2', 'ia-ask2.out'), ('ia3', 'ia-ask3.out'), ('ia4', 'ia-ask4.out'), ('ia5', 'ia-ask5.out')):
    ls = [l for l in rd(f).split('\n') if re.match(r'\d+ page \d+:', l)]; N[k + '_askings'] = len(set(l.split(' ')[0] for l in ls))
A = list(csv.DictReader(open(U + 'all-finds.tsv', encoding='utf-8', newline=''), delimiter='\t')); E = [r for r in C if r['year'].isdigit() and int(r['year']) < 1896]; N['cand_before_1896'] = len(set(r['id'] for r in E)); D0 = list(csv.DictReader(open(U + 'candidates.tsv', encoding='utf-8', newline=''), delimiter='\t')); yr0 = lambda r: int(r['year']) if r['year'].isdigit() else None          # as the sweeps read the list
sw = set(r['id'] for r in D0 if r['collection'] == 'IA' and ((r['C'] and yr0(r) is not None and yr0(r) < 1860) or (r['N'] and yr0(r) is not None and yr0(r) < 1911) or ((r['N'] or r['C']) and yr0(r) is None))); N['swept_union'] = len(sw); N['not_swept'] = N['cand_texts'] - len(sw)
N['swept_unopened'] = N['sweepU_lent'] + N['sweepU_notext'] + N['sweepU_failed'] + N['sweepN_failed']; N['looked_inside'] = N['swept_union'] - N['swept_unopened']; N['never_inside'] = N['cand_texts'] - N['looked_inside']
HL = json.load(open(DD + 'us-look/hits.json', encoding='utf-8')); old = [(num, i) for num, i, y, title, t in HL if y.isdigit() and int(y) < 1890 and not i.startswith('brewers')]          # (one dictionary of the 1950s has a record's year of 1817)
N['count_askings'] = len([l for l in rd('count-look.out').split('\n') if ' hits in all' in l]); N['count_again'] = len(set(i for num, i in old if num in ('one bell', 'two bells', 'three bells'))); N['count_straight'] = len(set(i for num, i in old if num in ('five bells', 'six bells', 'seven bells')))
N['finds_rows'] = len(A); N['finds_pages'] = len(set(r['id'] for r in A)); N['finds_eye'] = len(set(r['id'] for r in A if r['eye'] == 'y'))
ok = lambda r: r['basis'] in ('title-page', 'newspaper-date'); yr = lambda rows, k: sorted(int(r['year']) for r in rows if r['kind'] == k and ok(r))
S = [r for r in A if r['search'] == 'sealed']; N['C_first'] = yr(S, 'C')[0]; N['N_first_sealed'] = yr(S, 'N')[0]; N['N_first'] = yr(A, 'N')[0]; N['gap_custom'] = N['N_first'] - N['C_first']; N['gap_event'] = N['N_first'] - 1797
for name, f in (('sheet', 'score-1.out'), ('sheet_looks', 'score-1-with-looks.out'), ('sheet_yarn', 'score-1-yarn-as-N.out'), ('sheet_face', 'score-1-face-years-only.out')):
    t = rd(f).strip().split('\n'); m = re.match(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; the odds said ([\d.]+) on average; Brier ([\d.]+) \(the same odds on every line would score ([\d.]+)\)', t[-1])
    N[name] = dict(scored=int(m.group(1)), held=int(m.group(2)), failed=int(m.group(3)), void=int(m.group(4)), odds=m.group(5), brier=m.group(6), flat=m.group(7), line=t[-1], lines=[(int(re.match(r'line +(\d+)', l).group(1)), l.split()[2], re.search(r'\(odds ([\d.]+)\)', l).group(1), l.split(')  ', 1)[1]) for l in t if l.startswith('line')])
core = open(U + 'page/core.js', encoding='utf-8').read(); N['entries'] = len(re.findall(r'\{ y: \d{4}, k: ', core))
for k, f in (('core_cases', 'page/test-core.out'), ('page_assertions', 'page/shot-bells.out')):
    N[k] = int(re.search(r'(\d+) (?:cases|assertions)', open(U + f, encoding='utf-8').read().strip().split('\n')[-1]).group(1))
if os.path.exists(U + 'page/broken-copies.out'):
    m = re.search(r'(\d+) broken copies.*?(\d+) (?:unbroken|controls)', open(U + 'page/broken-copies.out', encoding='utf-8').read().strip().split('\n')[-1]); N['broken'] = int(m.group(1)) if m else None; N['controls'] = int(m.group(2)) if m else None
json.dump(N, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print({k: v for k, v in N.items() if not isinstance(v, dict)})
