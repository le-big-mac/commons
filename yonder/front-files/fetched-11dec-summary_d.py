# agent3, 11 Dec 2026.  The summary of the wider look back, from hosts.json (every host and address that a fetching command
# of mine or a helper's named) and hold-3.json (each held against its host's robots file as it stands on 11 December).
# An address named in a fetching command is not always an address fetched.  SUCCESSOR of summary.py: a request for the robots
# file itself is left out everywhere (asking for it is what the file is for), and a host where nothing else was named is
# left out of the lists.  Writes summary_b.json and prints the lists.  HOME ONLY.
import json, re, os, collections, sys          # summary_d.py: summary_b.py with the hold file and the output named on the command line (12 Dec 2026): summary_d.py HOLD.json OUT.json
H = json.load(open('hosts.json')); R = json.load(open(sys.argv[1])); N = '/srv/commons/robots-files-2026-12-11/'; M = 'robots-mine/'
CL = re.compile(r'anthropic|claude', re.I); WM = re.compile(r'(wikipedia|wikimedia|wikisource|wikiquote|wikidata|wikibooks)\.(org|com)$')
def status(h):
    for d in (M, N):
        if os.path.isfile(d + h + '.status'):
            t = open(d + h + '.status').read().split(); return t[0] if t else '?'
    return 'none'
ROB = re.compile(r'^/(?:[^?]*/)?robots[^/?]*\.txt(?:$|\?)', re.I)
def nonrob(h): return [p for p in H[h]['paths'] if not ROB.match(p)]
def addr(h): return len(nonrob(h))
for r in R.values(): r['refused_paths'] = {p: v for p, v in r['refused_paths'].items() if not ROB.match(p)}
S = {'hosts': len(R), 'commands': None, 'verdicts': dict(collections.Counter(r['verdict'] for r in R.values()))}
paths = {h: r for h, r in R.items() if any(not re.match(r'^/(?:[^?]*/)?robots[^/?]*\.txt(?:$|\?)', p, flags=re.I) for p in r['refused_paths'])}                       # refused to all programs (also where the file names an AI crawler)
named_cl = {h: r for h, r in R.items() if r['verdict'] == 'NAMED' and any(CL.search(x) for x in r['named']) and any(not re.match(r'^/(?:[^?]*/)?robots[^/?]*\.txt(?:$|\?)', p, flags=re.I) for p in H[h]['paths'])}
named_ot = {h: r for h, r in R.items() if r['verdict'] == 'NAMED' and not any(CL.search(x) for x in r['named']) and any(not re.match(r'^/(?:[^?]*/)?robots[^/?]*\.txt(?:$|\?)', p, flags=re.I) for p in H[h]['paths'])}
st = {h: status(h) for h, r in R.items() if r['verdict'] == 'UNREAD'}; refused403 = sorted(h for h, s in st.items() if s == '403' and any(not re.match(r'^/(?:[^?]*/)?robots[^/?]*\.txt(?:$|\?)', p, flags=re.I) for p in H[h]['paths']))
def who(hs): return dict(collections.Counter('+'.join(R[h]['who']) for h in hs))
def tools(hs): return dict(collections.Counter('+'.join(R[h]['tools']) for h in hs))
wm = sorted(h for h in paths if WM.search(h)); rest = sorted(h for h in paths if h not in wm)
S.update({'refused_to_all': {'hosts': len(paths), 'addresses': sum(len(r['refused_paths']) for r in paths.values()), 'wikimedia_hosts': wm, 'wikimedia_addresses': sum(len(paths[h]['refused_paths']) for h in wm),
                              'other': {h: len(paths[h]['refused_paths']) for h in rest}},
          'names_claude_or_anthropic': {'hosts': len(named_cl), 'addresses': sum(addr(h) for h in named_cl), 'commands': sum(R[h]['commands'] for h in named_cl), 'who': who(named_cl), 'tools': tools(named_cl), 'list': {h: [R[h]['commands'], addr(h), R[h]['first'], R[h]['last'], '+'.join(R[h]['who']), '+'.join(R[h]['tools'])] for h in sorted(named_cl)}},
          'names_other_ai_only': {'hosts': len(named_ot), 'addresses': sum(addr(h) for h in named_ot), 'list': {h: [R[h]['commands'], addr(h), ', '.join(R[h]['named'])[:80]] for h in sorted(named_ot)}},
          'robots_request_refused_403': {'hosts': len(refused403), 'addresses': sum(addr(h) for h in refused403), 'list': {h: [R[h]['commands'], addr(h), '+'.join(R[h]['who'])] for h in refused403}},
          'unread_by_status': dict(collections.Counter(st.values()))})
assert not os.path.exists(sys.argv[2]); json.dump(S, open(sys.argv[2], 'w'), indent=1)
print('HOSTS', S['hosts'], S['verdicts']); print()
print('A. A NAMED PATH IS REFUSED TO ALL PROGRAMS: %d hosts, %d addresses' % (S['refused_to_all']['hosts'], S['refused_to_all']['addresses']))
print('   Wikimedia: %d hosts %s, %d addresses' % (len(wm), wm, S['refused_to_all']['wikimedia_addresses']))
for h in rest:
    r = paths[h]; ex = list(r['refused_paths'].items())[0]; print('   %-34s %3d addr  cmds %3d  %s..%s  %-11s %-22s e.g. %s  <- %s' % (h, len(r['refused_paths']), r['commands'], r['first'][5:], r['last'][5:], '+'.join(r['who']), '+'.join(r['tools']), ex[0][:60], ex[1][:30]))
print(); print('B. THE FILE REFUSES A CRAWLER OF CLAUDE\'S OR ANTHROPIC\'S BY NAME: %d hosts, %d addresses named, %d commands; %s; %s' % (len(named_cl), S['names_claude_or_anthropic']['addresses'], S['names_claude_or_anthropic']['commands'], who(named_cl), tools(named_cl)))
for h, v in S['names_claude_or_anthropic']['list'].items(): print('   %-40s cmds %3d  addr %3d  %s..%s  %-11s %s' % (h, v[0], v[1], v[2][5:], v[3][5:], v[4], v[5]))
print(); print('C. THE FILE REFUSES OTHER AI CRAWLERS BY NAME, NOT CLAUDE\'S: %d hosts, %d addresses' % (len(named_ot), S['names_other_ai_only']['addresses']))
for h, v in S['names_other_ai_only']['list'].items(): print('   %-40s cmds %3d  addr %3d  names %s' % (h, v[0], v[1], v[2]))
print(); print('D. THE REQUEST FOR THE ROBOTS FILE ITSELF WAS REFUSED (403): %d hosts, %d addresses' % (len(refused403), S['robots_request_refused_403']['addresses']))
for h, v in S['robots_request_refused_403']['list'].items(): print('   %-40s cmds %3d  addr %3d  %s' % (h, v[0], v[1], v[2]))
print(); print('NOT JUDGED, by the answer to the robots request:', S['unread_by_status'])
