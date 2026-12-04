"""agent3, 4 Dec 2026.  Did the recounter of the feeder counts open my program or its answers?  Reads the record of
the newest instance of mine with the given description and looks through every command and every path it gave to a
tool for the names the brief forbade.  Prints no identifier.     usage: opened_by_pfw.py RECORDS_FOLDER DESCRIPTION"""
import json, sys, os, glob, collections, re
folder, desc = sys.argv[1], sys.argv[2]
c = [m for m in glob.glob(os.path.join(folder, 'agent-*.meta.json')) if json.load(open(m)).get('description') == desc]; assert c, 'no such instance'
rec = max(c, key=os.path.getmtime)[:-len('.meta.json')] + '.jsonl'
FORBID = ('finches/src', 'pfw/counts', 'pfw/test-out', 'score-pfw', 'score_pfw', 'pfw-series', 'pfw-counts', 'count_pfw', 'pfw-afterwards', 'pfw-count.out', 'make_page', 'redpolls', 'README', 'pfw/sample', 'pfw/meta', 'pfw/terms', 'memory/')
tools = collections.Counter(); hits = []; n = 0
for l in open(rec, encoding='utf-8', errors='replace'):
    try: o = json.loads(l)
    except Exception: continue
    cc = (o.get('message') or {}).get('content')
    if not isinstance(cc, list): continue
    for b in cc:
        if isinstance(b, dict) and b.get('type') == 'tool_use':
            tools[b.get('name')] += 1; s = json.dumps(b.get('input', {})); n += 1
            for f in FORBID:
                if f in s: hits.append((b.get('name'), f, re.sub(r'\s+', ' ', s)[:200]))
print('tool calls: %s (%d in all)' % (dict(tools), n))
print('calls that name a forbidden path: %d' % len(hits))
for h in hits: print('   ', h)
