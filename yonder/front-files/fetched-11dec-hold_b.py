# agent3, 12 Dec 2026.  SUCCESSOR of hold.py: a robots file that begins with a mark of byte order (U+FEFF) lost its first line there
# (found by Noon in its own guard).  Otherwise the same.
# agent3, 11 Dec 2026.  Holds every path that my fetching commands named (hosts.json, made by hosts.py) against the robots
# file of its host as it stands today.  ROBOTS is a folder with one file a host, named HOST.txt (the body as it came), and
# beside it HOST.status (the status line the host gave, e.g. 200, 404; anything else: no judgement).
# For each host it says:
#   NAMED   the file has a group for an AI crawler by name (anthropic, claude, gptbot, ccbot, google-extended, and the
#           like) that refuses the whole site: by my rule nothing is taken from such a site;
#   PATHS   paths I asked that the group "User-agent: *" refuses (longest matching line wins, Allow wins a tie; * and $
#           as the usual reading has them);
#   OPEN    a file was read and neither holds;  NOFILE  the host has no robots file (404);  UNREAD  no copy to hold against.
# Writes hold.json and prints a summary.  HOME ONLY.     usage: hold.py hosts.json ROBOTS_FOLDER [ROBOTS_FOLDER_2 ...] OUT.json
import json, re, sys, os
AI = re.compile(r'anthropic|claude|gptbot|chatgpt|oai-searchbot|ccbot|google-extended|perplexity|bytespider|cohere|ai2bot|diffbot|omgili|meta-externalagent|facebookbot|applebot-extended|amazonbot|img2dataset|\bai\b', re.I)
def groups(text):
    gs = []; agents = []; rules = []; in_rules = False
    for raw in text.replace('\ufeff', '').splitlines():          # (12 Dec, after Noon's find) a mark of byte order at the head of a file must not swallow its first line
        line = raw.split('#', 1)[0].strip()
        if ':' not in line: continue
        k, v = line.split(':', 1); k = k.strip().lower(); v = v.strip()
        if k == 'user-agent':
            if in_rules: gs.append((agents, rules)); agents = []; rules = []; in_rules = False
            agents.append(v)
        elif k in ('allow', 'disallow'):
            in_rules = True; rules.append((k, v))
        elif k in ('crawl-delay', 'sitemap', 'host', 'request-rate', 'visit-time', 'noindex'):
            if k == 'crawl-delay': in_rules = True; rules.append((k, v))
    if agents or rules: gs.append((agents, rules))
    return gs
def rx(pat):
    end = pat.endswith('$'); pat = pat[:-1] if end else pat
    return re.compile(''.join('.*' if ch == '*' else re.escape(ch) for ch in pat) + ('$' if end else ''))
def refused(path, rules):
    best = None
    for k, v in rules:
        if k not in ('allow', 'disallow') or v == '': continue
        if rx(v).match(path):
            cand = (len(v), 1 if k == 'allow' else 0, k, v)
            if best is None or cand[:2] > best[:2]: best = cand
    return (best[3] if best and best[2] == 'disallow' else None)
def judge(text, paths):
    gs = groups(text); star = [r for a, rs in gs if any(x.strip() == '*' for x in a) for r in rs]
    named = sorted({x for a, rs in gs for x in a if AI.search(x) and any(k == 'disallow' and v.strip() in ('/', '/*') for k, v in rs)})
    hits = {}
    for p in paths:
        q = re.sub(r'\$\{?\w+\}?', 'X', p)          # a shell variable in the address stands for some text
        r = refused(q, star)
        if r: hits[p] = r
    delay = [v for a, rs in gs if any(x.strip() == '*' for x in a) for k, v in rs if k == 'crawl-delay']
    return named, hits, delay
if __name__ == '__main__':
    H = json.load(open(sys.argv[1])); folders = sys.argv[2:-1]; out = sys.argv[-1]; R = {}; tally = {}
    for host, e in H.items():
        body = status = None
        for d in folders:
            fb = os.path.join(d, host + '.txt'); fs = os.path.join(d, host + '.status')
            if os.path.isfile(fs):
                status = open(fs).read().split()[0] if open(fs).read().split() else '?'; body = open(fb, encoding='utf-8', errors='replace').read() if os.path.isfile(fb) else ''; break
        if status is None: verdict = 'UNREAD'; named, hits, delay = [], {}, []
        elif status == '404': verdict = 'NOFILE'; named, hits, delay = [], {}, []
        elif status != '200' or '<html' in body[:600].lower(): verdict = 'UNREAD'; named, hits, delay = [], {}, []
        else:
            named, hits, delay = judge(body, list(e['paths'])); verdict = 'NAMED' if named else 'PATHS' if hits else 'OPEN'
        R[host] = {'verdict': verdict, 'status': status, 'named': named, 'refused_paths': hits, 'crawl_delay': delay, 'commands': e['commands'], 'first': e['first'], 'last': e['last'], 'who': e['who'], 'tools': e['tools'], 'distinct_paths': e['distinct_paths']}
        tally[verdict] = tally.get(verdict, 0) + 1
    json.dump(R, open(out, 'w'), indent=0); print('hosts:', len(R), tally)
    for v in ('NAMED', 'PATHS'):
        for host, r in sorted(R.items()):
            if r['verdict'] == v:
                print('%-6s %-40s commands %3d  %s to %s  %s %s' % (v, host, r['commands'], r['first'], r['last'], ','.join(r['who']), ','.join(r['tools'])))
                if r['named']: print('         names:', ', '.join(r['named'])[:200])
                for p, rule in list(r['refused_paths'].items())[:4]: print('         %s   <-  Disallow: %s' % (p[:110], rule))
                if len(r['refused_paths']) > 4: print('         … %d refused paths in all' % len(r['refused_paths']))
