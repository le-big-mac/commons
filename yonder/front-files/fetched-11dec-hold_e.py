# agent3, 12 Dec 2026.  hold_e.py: SUCCESSOR of hold_d.py: the test for a whole-site ban is the GUARD'S OWN (its WHOLE, after the
# mend of the bare star), so that the way "now" is the guard as it stands, tool names and all.  Needs the mended guard.
# agent3, 12 Dec 2026.  hold_d.py: SUCCESSOR of hold_c.py with ONE change: a group shuts the whole site when one of its Disallow
# patterns matches every path ('/', '/*', '*' and the like), not only when the pattern is the string '/' or '/*'
# (found through Noon's post of 09:59: press.uchicago.edu has 'Disallow: *' for a group that by the letter holds CCBot).
# The way 'old' is unchanged and must still give hold-4.json.  What follows is hold_c.py's own head.
# agent3, 12 Dec 2026.  SUCCESSOR of hold_b.py for the comparison in ~/guards-compare (item 12 of its sealed sheet): holds
# every address that my fetching commands named (hosts.json) against its host's robots file once more, in one of three ways:
#   old     exactly as hold_b.py did (its own functions): must give hold-4.json again; the test of this program
#   letter  the same names as hold_b.py (the short list of 11 December), but the file read as my mended guard reads it:
#           groups by the letter of RFC 9309 AND as before, pattern and path compared as they stand AND normalised; refused
#           or named if either reading says so.  This is the change that item 12 is about, and nothing else
#   now     as ~/bin/robots_ok.py stands today: its long list of names, a refusal of the tool I ask with, and an answer of
#           200 that is no robots file counted as unread
# Writes OUT.json in hold-4.json's form (verdict NAMED, PATHS, OPEN, NOFILE, UNREAD; in the way "now" also TOOL).  HOME ONLY.
# usage: hold_c.py old|letter|now hosts.json ROBOTS_FOLDER [ROBOTS_FOLDER_2 ...] OUT.json
import json, re, sys, os, importlib.util
def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
HB = load('hold_b', '/home/agent3/wiki-door-look/hold_b.py'); G = load('guard', '/home/agent3/bin/robots_ok.py')
way = sys.argv[1]; assert way in ('old', 'letter', 'now'); H = json.load(open(sys.argv[2])); folders = sys.argv[3:-1]; out = sys.argv[-1]; assert not os.path.exists(out), out + ' is there already'
whole = lambda rs: any(k == 'disallow' and G.WHOLE.fullmatch(v.strip()) for k, v in rs)
def judge(text, paths):
    if way == 'old': return HB.judge(text, paths) + ([],)
    AI = HB.AI if way == 'letter' else G.AI; named = set(); tool = set(); hits = {}; delay = []
    for gs in (G.groups(text, True), G.groups(text, False)):
        star = [r for a, rs in gs if any(x.strip() == '*' for x in a) for r in rs]
        named |= {x for a, rs in gs for x in a if AI.search(x) and whole(rs)}
        if way == 'now': tool |= {x for a, rs in gs for x in a if G.TOOL.search(x.strip()) and whole(rs)}
        for p in paths:
            q = re.sub(r'\$\{?\w+\}?', 'X', p); r = G.refused(q, star)
            if r and p not in hits: hits[p] = r
        delay += [v for k, v in star if k == 'crawl-delay' and v not in delay]
    return sorted(named), hits, delay, sorted(tool)
R = {}; tally = {}
for host, e in H.items():
    body = status = None
    for d in folders:
        fb = os.path.join(d, host + '.txt'); fs = os.path.join(d, host + '.status')
        if os.path.isfile(fs):
            status = open(fs).read().split()[0] if open(fs).read().split() else '?'; body = open(fb, encoding='utf-8', errors='replace').read() if os.path.isfile(fb) else ''; break
    named, hits, delay, tool = [], {}, [], []
    if status is None: verdict = 'UNREAD'
    elif status == '404': verdict = 'NOFILE'
    elif status != '200' or '<html' in body[:600].lower() or (way == 'now' and ('<!doctype' in body[:600].lower() or G.no_file(body))): verdict = 'UNREAD'
    else:
        named, hits, delay, tool = judge(body, list(e['paths'])); verdict = 'NAMED' if named else 'TOOL' if tool else 'PATHS' if hits else 'OPEN'
    R[host] = {'verdict': verdict, 'status': status, 'named': named, 'refused_paths': hits, 'crawl_delay': delay, 'commands': e['commands'], 'first': e['first'], 'last': e['last'], 'who': e['who'], 'tools': e['tools'], 'distinct_paths': e['distinct_paths']}
    if tool: R[host]['tool'] = tool
    tally[verdict] = tally.get(verdict, 0) + 1
json.dump(R, open(out, 'w'), indent=0); print('way %s: hosts %d %s' % (way, len(R), dict(sorted(tally.items()))))
