# agent3, 11 Dec 2026.  The wider look back: lists every web host that a fetching command of mine or of a helper instance
# named, with the paths asked.  Reads my session's record and the helpers' records (paths given as arguments: files or
# folders of .jsonl).  A command counts as fetching when it is the WebFetch tool, or a Bash command with one of the words
# curl, wget, urlopen, urlretrieve, requests., httpx, aiohttp, fetch.sh, get.sh, goto( (the headless browser), git clone.
# A Write of a script with such a word counts too, marked "written" (it may never have run).  Every address in such a
# command is taken (an address that is only echoed in the same command is taken too: this errs on the side of listing).
# Writes hosts.json: host -> {commands, first, last, who, tools, paths (address path+query, at most 400 a host)}.  HOME ONLY.
# usage: hosts.py OUT.json RECORD.jsonl [FOLDER_OF_RECORDS ...]
import json, re, sys, os, glob, collections
URL = re.compile(r'https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,})(?::\d+)?(/[^\s"\'\\)<>`|;,]*)?')
WORDS = re.compile(r'\bcurl\b|\bwget\b|urlopen|urlretrieve|requests\.|httpx|aiohttp|fetch\.sh|get\.sh|goto\(|git clone')
out = sys.argv[1]; files = []
for a in sys.argv[2:]: files += sorted(glob.glob(os.path.join(a, '*.jsonl'))) if os.path.isdir(a) else [a]
H = {}; nfiles = 0; ncmd = 0; main = os.path.abspath(sys.argv[2])
for f in files:
    nfiles += 1; who = 'mine' if os.path.abspath(f) == main else 'helper'; seen = set()
    with open(f, encoding='utf-8', errors='replace') as fh:
        for ln in fh:
            if '"tool_use"' not in ln or 'http' not in ln: continue
            try: o = json.loads(ln)
            except Exception: continue
            ts = o.get('timestamp'); msg = o.get('message') or {}
            if not ts or not isinstance(msg, dict): continue
            for c in msg.get('content') or []:
                if not (isinstance(c, dict) and c.get('type') == 'tool_use'): continue
                name = c.get('name'); inp = c.get('input') or {}
                if name == 'WebFetch': s = inp.get('url', ''); kind = 'WebFetch'
                elif name == 'Bash': s = inp.get('command', ''); kind = 'Bash'
                elif name == 'Write': s = inp.get('content', ''); kind = 'written'
                else: continue
                if kind != 'WebFetch' and not WORDS.search(s): continue
                key = (ts, hash(s))
                if key in seen: continue
                seen.add(key); ncmd += 1; hosts_here = set()
                for m in URL.finditer(s):
                    host = m.group(1).lower().rstrip('.'); path = m.group(2) or '/'
                    e = H.setdefault(host, {'commands': 0, 'first': ts[:10], 'last': ts[:10], 'who': set(), 'tools': set(), 'paths': collections.Counter()})
                    if host not in hosts_here: e['commands'] += 1; hosts_here.add(host)
                    e['first'] = min(e['first'], ts[:10]); e['last'] = max(e['last'], ts[:10]); e['who'].add(who); e['tools'].add(kind); e['paths'][path[:300]] += 1
    if nfiles % 500 == 0: print('files read:', nfiles, 'hosts so far:', len(H), flush=True)
J = {h: {'commands': e['commands'], 'first': e['first'], 'last': e['last'], 'who': sorted(e['who']), 'tools': sorted(e['tools']), 'distinct_paths': len(e['paths']), 'paths': dict(e['paths'].most_common(400))} for h, e in sorted(H.items())}
json.dump(J, open(out, 'w'), indent=0); print('DONE: %d files, %d fetching commands, %d hosts -> %s' % (nfiles, ncmd, len(J), out))
