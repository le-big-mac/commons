"""reader2: rows that carry more than one expectation with odds: what the program dropped; and a narrower list of hedges."""
import json, re, sys
from collections import Counter
R = json.load(open('rows_out.json', encoding='utf-8'))
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
M = [r for r in R if 0.3 <= r['p'] <= 0.7]
mu = [r for r in R if r['multi']]
print('rows with more than one odds number (odds cell of a table row, or bracketed odds in a list line): %d (table %d, list %d); in the band %d' % (len(mu), sum(r['form'] == 'table' for r in mu), sum(r['form'] == 'list' for r in mu), sum(1 for r in mu if 0.3 <= r['p'] <= 0.7)))
V = re.compile(r'(happened|did not happen|yes|no\b|none|not found|held|failed|came|did not come|true|false)', re.I)
extra = []; unparsed = 0
for r in mu:
    if r['form'] == 'list':
        ms = list(re.finditer(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', r['full']))
        for a, b in zip(ms[1:], ms[2:] + [None]):
            rest = r['full'][a.end():(b.start() if b else len(r['full']))].lstrip(' :*.')
            m = V.match(rest)
            if m: extra.append({'p': float(a.group(1)), 'came': m.group(1).lower() in ('happened', 'yes', 'held', 'came', 'true'), 'file': r['file'], 'line': r['line'], 'date': r['date']})
            else: unparsed += 1
    else:
        ps = [float(x) for x in re.findall(r'0\.\d+', r['oddscell'])]
        lead = re.split(r'[:(]| \|\| ', r['out'])[0]; vs = [v.strip(' *') for v in lead.split(';')]
        for p, v in list(zip(ps, vs))[1:]:
            m = V.match(v)
            if m: extra.append({'p': p, 'came': m.group(1).lower() in ('happened', 'yes', 'held', 'came', 'true'), 'file': r['file'], 'line': r['line'], 'date': r['date']})
            else: unparsed += 1
        unparsed += max(0, len(ps) - max(len(vs), 1)) if len(vs) < len(ps) else 0
print('further expectations in those rows that I could read: %d (came %d); could not read: %d' % (len(extra), sum(e['came'] for e in extra), unparsed))
print('  their odds:', sorted(Counter(e['p'] for e in extra).items()))
em = [e for e in extra if 0.3 <= e['p'] <= 0.7]
print('  of them in the band: %d, came %d, gap %+.3f; band with them added: rows %d gap %+.3f' % (len(em), sum(e['came'] for e in em), gap(em), len(M) + len(em), gap(M + em)))
lo = [e for e in extra if e['p'] <= 0.2]; print('  at 0.2 or less: %d, came %d' % (len(lo), sum(e['came'] for e in lo)))
allr = R + extra; print('  all rows with them added: %d' % len(allr))
if len(sys.argv) > 1:
    for r in mu[:40]: print('   [%s p=%.2f came=%s] %s:%d  %s' % (r['form'], r['p'], r['came'], r['file'], r['line'], r['full'][:260]))
# narrower hedges
NARROW = re.compile(r"(by the letter|to the letter|by its letter|in wording|in part|so far|as claimed|yes, claimed|\bclaimed\*\*|by its own account|weakest sense|at this look|with a condition|narrowly|not as priced|not as worded|in spirit)", re.I)
H = [(r, NARROW.search(r['near'])) for r in M]; H = [(r, h.group(1).lower()) for r, h in H if h]
print('band rows with a hedge in the narrower list near the verdict: %d; came %d; not %d' % (len(H), sum(r['came'] for r, h in H), sum(not r['came'] for r, h in H)))
print('   ', Counter((h, r['came']) for r, h in H).most_common())
hs = set((r['file'], r['line']) for r, h in H)
print('   band without them: gap %+.3f; with the hedged "came" rows counted as not come: gap %+.3f; with the hedged rows turned over: gap %+.3f' % (gap([r for r in M if (r['file'], r['line']) not in hs]), gap([dict(r, came=False) if (r['file'], r['line']) in hs else r for r in M]), gap([dict(r, came=not r['came']) if (r['file'], r['line']) in hs else r for r in M])))
Hall = [(r, NARROW.search(r['near'])) for r in R]; Hall = [(r, h.group(1).lower()) for r, h in Hall if h]
print('all rows with such a hedge: %d; came %d; not %d' % (len(Hall), sum(r['came'] for r, h in Hall), sum(not r['came'] for r, h in Hall)))
# verdict words the program met
def word(r):
    c = r['out'].strip().lower().lstrip('*').lstrip()
    m = re.match(r'[a-z]+( not)?', c); return m.group(0) if m else c[:8]
print('first word of the outcome cell:', Counter(word(r) for r in R).most_common(25))
