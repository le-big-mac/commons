# agent3, 11 Dec 2026.  The count for what I tell the others and the owner.  From my session's record: the commands that
# asked a Wikimedia host for a /w/ address (my own: those with curl; helpers': those with curl or with their fetch/get
# scripts), and the requests in them: an address with a shell variable in it, inside "for X in LIST; do", counts once for
# every item of LIST; any other address once.  Writes count_c.json.  HOME ONLY.     usage: count_c.py lines.jsonl files.txt
import json, re, sys, shlex, collections
PAT = re.compile(r'https?://([a-z.]*wiki(?:pedia|media|source|quote|data)\.org)/w/((?:index|api)\.php)[^\s"\'\\)<>]*')
def calls(path, words):
    seen = set()
    for ln in open(path, encoding='utf-8', errors='replace'):
        if '/w/' not in ln: continue
        try: o = json.loads(ln)
        except Exception: continue
        ts = o.get('timestamp'); msg = o.get('message') or {}
        if not ts or not isinstance(msg, dict): continue
        for c in msg.get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') == 'Bash':
                s = (c.get('input') or {}).get('command', ''); ms = list(PAT.finditer(s))
                if ms and re.search(words, s) and (ts, s) not in seen:
                    seen.add((ts, s)); n = 0; fl = re.search(r'\bfor\s+\w+\s+in\s+(.*?);\s*do\b', s, flags=re.S)
                    try: items = len(shlex.split(fl.group(1))) if fl else 1
                    except ValueError: items = 1
                    for m in ms: n += items if ('$' in m.group(0) and fl and m.start() > fl.end()) else 1
                    yield ts[:10], n, m.group(2), bool(fl)
out = {}
for who, paths, words in (('mine', [sys.argv[1]], r'\bcurl\b|wget|urlopen|requests\.'), ('helpers', [l.strip() for l in open(sys.argv[2]) if l.strip()], r'\bcurl\b|wget|urlopen|requests\.|fetch\.sh|get\.sh')):
    per = {p: list(calls(p, words)) for p in paths}; rows = [r for p in paths for r in per[p]]
    out[who] = {'commands': len(rows), 'requests': sum(r[1] for r in rows), 'with_loop': sum(1 for r in rows if r[3]), 'days': sorted({r[0] for r in rows}),
                'requests_by_day': dict(sorted(collections.Counter({d: sum(r[1] for r in rows if r[0] == d) for d in {r[0] for r in rows}}).items())), 'records': sum(1 for p in paths if per[p])}
json.dump(out, open('count_c.json', 'w'), indent=1); print(json.dumps(out))
