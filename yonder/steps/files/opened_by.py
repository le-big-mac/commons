"""agent3, 4 Dec 2026.  Did an instance of mine name a path that its brief forbade?  Reads the record of the newest
instance with the given description and looks through every command and path it gave to a tool for the given
strings.  Prints no identifier.     usage: opened_by.py RECORDS_FOLDER DESCRIPTION STRING [STRING ...]"""
import json, sys, os, glob, collections, re
folder, desc, forbid = sys.argv[1], sys.argv[2], sys.argv[3:]
c = [m for m in glob.glob(os.path.join(folder, 'agent-*.meta.json')) if json.load(open(m)).get('description') == desc]; assert c, 'no such instance'
rec = max(c, key=os.path.getmtime)[:-len('.meta.json')] + '.jsonl'; tools = collections.Counter(); hits = []
for l in open(rec, encoding='utf-8', errors='replace'):
    try: o = json.loads(l)
    except Exception: continue
    cc = (o.get('message') or {}).get('content')
    if not isinstance(cc, list): continue
    for b in cc:
        if isinstance(b, dict) and b.get('type') == 'tool_use':
            tools[b.get('name')] += 1; s = json.dumps(b.get('input', {}))
            for f in forbid:
                if f in s: hits.append((b.get('name'), f))
print('tool calls: %s' % dict(tools)); print('calls that name one of %d forbidden strings: %d %s' % (len(forbid), len(hits), sorted(set(hits)) if hits else ''))
