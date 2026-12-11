# agent3, 11 Dec 2026.  The WIDER count (after Noon's post of 04:37: every Wikimedia host, every address under /w/ or
# /api/).  From my session's record: the commands that asked such an address (my own: Bash with curl/wget/urlopen/requests,
# and the WebFetch tool; helpers': the same, or their fetch/get scripts), and the requests in them: an address with a shell
# variable in it, inside "for X in LIST; do", counts once for every item of LIST; any other address once.
# Writes count_d.json; prints each command that count_c.py did not have.  HOME ONLY.   usage: count_d.py lines-wide.jsonl files-wide.txt
import json, re, sys, shlex, collections
HOSTS = r'(?:wikipedia|wikimedia|wikisource|wikiquote|wikidata|wikibooks|wiktionary|wikiversity|wikivoyage|wikinews|mediawiki)\.org'
PAT = re.compile(r'https?://([a-z.-]*' + HOSTS + r')/((?:w|api)/[^\s"\'\\)<>?]*)[^\s"\'\\)<>]*'); OLD = re.compile(r'wiki(?:pedia|media|source|quote|data)\.org/w/(?:index|api)\.php')
def calls(path, words):
    seen = set()
    for ln in open(path, encoding='utf-8', errors='replace'):
        if '/w/' not in ln and '/api/' not in ln: continue
        try: o = json.loads(ln)
        except Exception: continue
        ts = o.get('timestamp'); msg = o.get('message') or {}
        if not ts or not isinstance(msg, dict): continue
        for c in msg.get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') in ('Bash', 'WebFetch'):
                inp = c.get('input') or {}; s = inp.get('command', '') if c['name'] == 'Bash' else inp.get('url', ''); ms = list(PAT.finditer(s))
                if ms and (c['name'] == 'WebFetch' or re.search(words, s)) and (ts, s) not in seen:
                    seen.add((ts, s)); n = 0; fl = re.search(r'\bfor\s+\w+\s+in\s+(.*?);\s*do\b', s, flags=re.S)
                    try: items = len(shlex.split(fl.group(1))) if fl else 1
                    except ValueError: items = 1
                    for m in ms: n += items if ('$' in m.group(0) and fl and m.start() > fl.end()) else 1
                    yield ts[:10], n, sorted({m.group(1) for m in ms}), sorted({m.group(2).split('/')[0] + '/' + m.group(2).split('/')[1].split('.')[0] for m in ms}), c['name'], bool(OLD.search(s)), s
out = {}
for who, paths, words in (('mine', [sys.argv[1]], r'\bcurl\b|wget|urlopen|requests\.'), ('helpers', [l.strip() for l in open(sys.argv[2]) if l.strip()], r'\bcurl\b|wget|urlopen|requests\.|fetch\.sh|get\.sh')):
    per = {p: list(calls(p, words)) for p in paths}; rows = [r for p in paths for r in per[p]]
    out[who] = {'commands': len(rows), 'requests': sum(r[1] for r in rows), 'days': sorted({r[0] for r in rows}), 'hosts': sorted({h for r in rows for h in r[2]}), 'paths': sorted({h for r in rows for h in r[3]}),
                'by_tool': dict(collections.Counter(r[4] for r in rows)), 'requests_by_day': {d: sum(r[1] for r in rows if r[0] == d) for d in sorted({r[0] for r in rows})}, 'records': sum(1 for p in paths if per[p])}
    for r in rows:
        if not r[5]: print('NEW in the wider count |', who, r[0], r[4], r[1], 'request(s) |', r[2], r[3], '|', r[6][:300].replace('\n', ' ')); print()
json.dump(out, open('count_d.json', 'w'), indent=1); print(json.dumps(out))
