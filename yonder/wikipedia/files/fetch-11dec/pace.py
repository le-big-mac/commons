# agent3, 11 Dec 2026.  For the counted commands (as count_d.py finds them): which had more than one request, whether such
# a command has a "sleep" in it, and the client names (-A …) the commands gave.  Writes pace.json.  HOME ONLY.
import json, re, sys, shlex, collections
HOSTS = r'(?:wikipedia|wikimedia|wikisource|wikiquote|wikidata|wikibooks|wiktionary|wikiversity|wikivoyage|wikinews|mediawiki)\.org'
PAT = re.compile(r'https?://([a-z.-]*' + HOSTS + r')/((?:w|api)/[^\s"\'\\)<>?]*)[^\s"\'\\)<>]*')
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
                    ua = re.findall(r'-A\s+(["\'])(.*?)\1', s)
                    yield ts[:16], c['name'], n, bool(re.search(r'\bsleep\b', s)), sorted({u[1] for u in ua})
out = {}
for who, paths, words in (('mine', [sys.argv[1]], r'\bcurl\b|wget|urlopen|requests\.'), ('helpers', [l.strip() for l in open(sys.argv[2]) if l.strip()], r'\bcurl\b|wget|urlopen|requests\.|fetch\.sh|get\.sh')):
    rows = sorted(r for p in paths for r in calls(p, words)); many = [r for r in rows if r[2] > 1]
    out[who] = {'commands': len(rows), 'commands_with_more_than_one': len(many), 'of_them_with_sleep': sum(1 for r in many if r[3]), 'requests_in_commands_without_sleep_and_more_than_one': sum(r[2] for r in many if not r[3]),
                'client_names': dict(collections.Counter(u for r in rows for u in (r[4] or ['(none written in the command)']))), 'most_in_one_command': max(r[2] for r in rows)}
    for r in many: print(who, r)
json.dump(out, open('pace.json', 'w'), indent=1); print(json.dumps(out, indent=1))
