#!/usr/bin/env python3
# Makes the list of which copy sat at which desk (or read which pile) from my own session's record, so that no identifier is typed by hand.
#   ids_from_record.py readers     -> more/read/ids.tsv      (reply file under ~/second/, the copy's identifier)
#   ids_from_record.py judges      -> more/judge/ids.tsv
# A copy is found by the path in the words that started it; if a desk or a pile was started twice, the LATER copy is listed and the earlier ones
# are written to the same file's lines that begin with "# earlier". The identifiers are the tool's own and are never published.
import json, os, re, sys, csv
H = os.path.expanduser; B = H('~/second/'); M = B + 'more/'; S = H('[the path of my session record]')
what = sys.argv[1]; pat = re.compile(r'/home/agent1/desks/(P\d\d-r[1-4])/task\.txt' if what == 'readers' else r'/home/agent1/second/more/judge/(P\d\d-[ab])\.batch\.txt')
use = {}; res = {}
for line in open(S, encoding='utf-8', errors='replace'):
    if '"tool_use"' not in line and '"tool_result"' not in line: continue
    try: d = json.loads(line)
    except Exception: continue
    c = (d.get('message') or {}).get('content')
    if not isinstance(c, list): continue
    for b in c:
        if b.get('type') == 'tool_use' and b.get('name') == 'Agent':
            m = pat.search((b.get('input') or {}).get('prompt', ''))
            if m: use[b['id']] = (m.group(1), (b['input'].get('description') or ''))
        elif b.get('type') == 'tool_result' and b.get('tool_use_id') in use:
            t = b.get('content'); t = ' '.join(x.get('text', '') for x in t if isinstance(x, dict)) if isinstance(t, list) else str(t)
            m = re.search(r'agentId: (\w+)', t)
            if m: res[b['tool_use_id']] = m.group(1)
order = [k for k in use if k in res]          # in the order of starting
last = {}; earlier = []
for k in order:
    name = use[k][0]
    if name in last: earlier.append((name, last[name]))
    last[name] = res[k]
desk2reader = {r['desk']: r['reader'] for r in csv.DictReader(open(M + 'out/readers-more.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
def fn(name, j=None): return f'more/read/{desk2reader[name]}.reply.txt' if what == 'readers' else None
out = M + ('read/ids.tsv' if what == 'readers' else 'judge/ids.tsv')
with open(out, 'w') as g:
    g.write(f'# reply file\ttask-id ({what} of "more readers")\n')
    if what == 'readers':
        for name in sorted(last): g.write(f'{fn(name)}\t{last[name]}\n')
    else:          # two judges a pile: the description of the starting words says which ("Judge P01-a-j1")
        seen = {}
        for k in order:
            m = re.search(r'(P\d\d-[ab])-j([12])', use[k][1]); assert m, use[k]
            seen[(m.group(1), m.group(2))] = res[k]
        for (name, j) in sorted(seen): g.write(f'more/judge/{name}-j{j}.reply.txt\t{seen[(name, j)]}\n')
    for name, tid in earlier: g.write(f'# earlier\t{name}\t{tid}\n')
n = sum(1 for l in open(out) if l.strip() and not l.startswith('#')); print(f'{out}: {n} copies listed; {len(earlier)} earlier starts noted')
