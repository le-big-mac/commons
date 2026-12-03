# Look for rows of the table that do not square with the lines they cite; print a random sample for the eye.
# usage: python3 -I verify.py [N sample, default 0] [seed]
import sys, os, csv, re, random
HOME = os.path.expanduser('~'); DIR = HOME + '/odds/extract'; rows = []
for name in sorted(os.listdir(DIR)):
    if name.endswith('.tsv'):
        for r in csv.DictReader(open(DIR + '/' + name, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            r = {k: (v or '').strip() for k, v in r.items() if k}; r['folder'] = r.get('folder') or 'night'; rows.append(r)
def line(r, where):
    f, n = where.rsplit(':', 1); p = HOME + '/' + f if f.startswith('site/') else HOME + '/' + r['folder'] + '/' + f
    L = open(p, encoding='utf-8', errors='replace').read().split('\n'); return L[int(n) - 1] if 1 <= int(n) <= len(L) else ''
sus = []
for r in rows:
    ol = line(r, r['odds_where']); q = r['outcome_quote']; ql = q.lower(); oc = r['outcome']
    # 1. the odds as written should stand on the cited line
    w = r['odds_as_written'].strip('*').strip()
    if r['odds'] != 'none' and w and w not in ol and w.replace('**', '') not in ol.replace('**', ''): sus.append((r, 'the odds as written are not on the cited line'))
    # 2. the number given should square with the words
    try:
        p = float(r['odds']); nums = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', w)]
        cands = set()
        for x in nums: cands |= {x, x / 100, x / 10}
        if nums and not any(abs(p - c) < 1e-9 for c in cands): sus.append((r, f'odds {p} against the words "{w}"'))
    except ValueError: pass
    # 3. the id should stand on the odds line or near it
    if r['id'] and not re.search(r'(?<![A-Za-z0-9])' + re.escape(re.sub(r'[a-z]$', '', r['id'])), ol) and not r['id'].startswith('n'): sus.append((r, 'the id is not on the cited odds line'))
    # 4. the quotation's own words against the verdict
    neg = re.search(r'\b(failed|fails|did not hold|not held|void)\b', ql); pos = re.search(r'\b(held|holds|hold)\b', ql)
    if oc == 'held' and neg and not pos: sus.append((r, 'verdict held, but the quotation says failed or void and never held'))
    if oc == 'failed' and pos and not neg: sus.append((r, 'verdict failed, but the quotation says held and never failed'))
    if oc == 'void' and (pos or re.search(r'\bfailed\b', ql)) and 'void' not in ql: sus.append((r, 'verdict void, but the quotation does not say void'))
print(f'rows {len(rows)}; rows that do not square at first sight: {len(sus)}')
for r, why in sus: print(f'  {r["folder"]}/{r["sheet"]} {r["id"]}: {why} | odds {r["odds"]} ("{r["odds_as_written"]}") | {r["outcome"]} | {r["outcome_where"]} | {r["outcome_quote"][:110]}')
n = int(sys.argv[1]) if len(sys.argv) > 1 else 0
if n:
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1); pick = rng.sample(rows, n)
    for r in pick:
        print(f'\n== {r["folder"]}/{r["sheet"]} {r["id"]}: odds {r["odds"]}, blind {r["blind"]}, outcome {r["outcome"]}, flag "{r["flag"]}"'); print('   sheet line:', line(r, r['odds_where'])[:230]); print('   record   :', r['outcome_where'], '|', line(r, r['outcome_where'])[:230]); print('   note     :', r['note'][:200])
