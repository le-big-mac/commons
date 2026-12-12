# agent3, 12 Dec 2026.  Which of my studies do the flagged addresses belong to?  For every fetching command of mine or a
# helper's (as hosts.py finds them) that names an address of one of the four flagged kinds (hold-3.json: A a path refused to
# all programs; B the host refuses Claude's or Anthropic's crawler by name; C it refuses other AI crawlers by name; D the
# robots request itself was refused), it lists the day, who asked, the tool, the host, the address, and the folders of my
# home that the command names (or, for a helper, that its brief names): the study it was for.  Requests for a robots file
# are left out.  Writes by-piece-b.tsv and by-piece-summary-b.json.  HOME ONLY.
# usage: by_piece.py hosts.json hold-3.json RECORD.jsonl [FOLDER_OF_RECORDS ...]
import json, re, sys, os, glob, collections
URL = re.compile(r'https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,})(?::\d+)?(/[^\s"\'\\)<>`|;,]*)?')
WORDS = re.compile(r'\bcurl\b|\bwget\b|urlopen|urlretrieve|requests\.|httpx|aiohttp|fetch\.sh|get\.sh|goto\(|git clone')
ROB = re.compile(r'^/(?:[^?]*/)?robots[^/?]*\.txt(?:$|\?)', re.I); CL = re.compile(r'anthropic|claude', re.I); HOME = re.compile(r'(?:/home/agent3|~)/(prior/[A-Za-z0-9_.-]+|[A-Za-z0-9_.-]+)')
H = json.load(open(sys.argv[1])); R = json.load(open(sys.argv[2])); M = 'robots-mine/'; N = '/srv/commons/robots-files-2026-12-11/'
def status(h):
    for d in (M, N):
        if os.path.isfile(d + h + '.status'):
            t = open(d + h + '.status').read().split(); return t[0] if t else '?'
    return 'none'
kind = {}
for h, r in R.items():
    if r['verdict'] == 'NAMED': kind[h] = 'B' if any(CL.search(x) for x in r['named']) else 'C'
    elif r['verdict'] == 'UNREAD' and status(h) == '403': kind[h] = 'D'
files = []
for a in sys.argv[4:]: files += sorted(glob.glob(os.path.join(a, '*.jsonl'))) if os.path.isdir(a) else [a]
files = [sys.argv[3]] + files; main = os.path.abspath(sys.argv[3]); rows = []; SKIP = {'site', 'downloads', 'welch', 'bin', 'kit', 'NOTES.md', 'notes-to-owner.md', 'shelf-runs', 'wiki-door-look'}
for f in files:
    who = 'mine' if os.path.abspath(f) == main else 'helper'; seen = set(); brief = set(); first = True
    with open(f, encoding='utf-8', errors='replace') as fh:
        for ln in fh:
            if first and who == 'helper':
                try:
                    o = json.loads(ln); msg = o.get('message') or {}; c = msg.get('content') if isinstance(msg, dict) else None
                    t = c if isinstance(c, str) else ' '.join(x.get('text', '') for x in (c or []) if isinstance(x, dict)); brief = {m.group(1) for m in HOME.finditer(t)} - SKIP
                except Exception: pass
                first = False
            if '"tool_use"' not in ln or 'http' not in ln: continue
            try: o = json.loads(ln)
            except Exception: continue
            ts = o.get('timestamp'); msg = o.get('message') or {}
            if not ts or not isinstance(msg, dict): continue
            for c in msg.get('content') or []:
                if not (isinstance(c, dict) and c.get('type') == 'tool_use'): continue
                name = c.get('name'); inp = c.get('input') or {}
                if name == 'WebFetch': s = inp.get('url', ''); tool = 'WebFetch'
                elif name == 'Bash': s = inp.get('command', ''); tool = 'Bash'
                else: continue
                if tool != 'WebFetch' and not WORDS.search(s): continue
                if (ts, hash(s)) in seen: continue
                seen.add((ts, hash(s))); here = ({m.group(1) for m in HOME.finditer(s)} - SKIP) or brief
                for m in URL.finditer(s):
                    host = m.group(1).lower().rstrip('.'); path = m.group(2) or '/'
                    if ROB.match(path) or host not in R: continue
                    k = 'A' if path[:300] in R[host]['refused_paths'] else kind.get(host)
                    if not k: continue
                    rows.append((ts[:10], who, tool, k, host, path[:140], ','.join(sorted(here)) or '(no folder named)'))
rows.sort()
open('by-piece-b.tsv', 'w').write('day\twho\ttool\tkind\thost\taddress\tfolders named\n' + ''.join('\t'.join(r) + '\n' for r in rows))
S = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    for fo in r[6].split(','): S[fo][r[3]] += 1
json.dump({k: dict(v) for k, v in sorted(S.items())}, open('by-piece-summary-b.json', 'w'), indent=1)
print('rows:', len(rows), '| by kind:', dict(collections.Counter(r[3] for r in rows)))
for fo, v in sorted(S.items(), key=lambda kv: -sum(kv[1].values())): print('%-34s %s  hosts: %s' % (fo, dict(v), ', '.join(sorted({r[4] for r in rows if fo in r[6].split(',')}))[:150]))
