"""reader2: lines with odds in the named score files that are neither in items.json nor in unread.json."""
import json, re, io
from collections import Counter, defaultdict
C = '/home/agent3/odds2/cand/'; HOME = '/home/agent3/'
I = json.load(open(C + 'items.json', encoding='utf-8')); U = json.load(open(C + 'unread.json', encoding='utf-8'))
seen = defaultdict(set)
for r in I + U: seen[r['file']].add(r['line'])
files = sorted(seen)
PAR = re.compile(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)')
V = re.compile(r'(happened|did not happen|yes|no\b|none|not found|held|failed|came|did not come|true|false)', re.I)
tab_files = set(r['file'] for r in I if True)
n_list = 0; n_tab = 0; ex = []; byfile = Counter(); readable = []
for f in files:
    L = io.open(HOME + f, encoding='utf-8', errors='replace').read().split('\n')
    for ln, line in enumerate(L, 1):
        if ln in seen[f]: continue
        if line.startswith('|'):
            if set(line.strip()) <= set('|-: '): continue
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            # a table row not taken: does it have a cell that looks like odds anywhere, or odds inside the text with a verdict cell?
            if any(re.match(r'^\**\s*0\.\d+', c) and len(c) < 40 for c in cells) or (any(re.match(r'\**(yes|no)\b', c.lower()) for c in cells) and re.search(r'\b0\.\d+\b', line)):
                n_tab += 1; ex.append(('table', f, ln, line[:230])); byfile[f] += 1
        elif re.match(r'^(- |\d+\. |\*\*[A-Z0-9])', line):
            ms = list(PAR.finditer(line))
            if ms:
                n_list += 1; ex.append(('list', f, ln, line[:230])); byfile[f] += 1
                for a, b in zip(ms, ms[1:] + [None]):
                    rest = line[a.end():(b.start() if b else len(line))].lstrip(' :*.'); m = V.match(rest)
                    if m: readable.append((float(a.group(1)), m.group(1).lower() in ('happened', 'yes', 'held', 'came', 'true')))
print('lines not in items.json or unread.json that look like a row with odds: table rows %d, list lines %d; in %d files' % (n_tab, n_list, len(byfile)))
print('list-form pairs among them that read as odds and verdict: %d, came %d; in the band %d came %d' % (len(readable), sum(c for p, c in readable), sum(1 for p, c in readable if 0.3 <= p <= 0.7), sum(c for p, c in readable if 0.3 <= p <= 0.7)))
for e in ex[:70]: print('  ', e)
