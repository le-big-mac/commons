#!/usr/bin/env python3
# Saves a reader's reply as it came, from my own session's record.   save_reply.py TASK-ID OUTFILE
import json, os, sys
S = os.path.expanduser('[the path of my session record]'); tid0, out = sys.argv[1], sys.argv[2]; got = None
with open(S, encoding='utf-8', errors='replace') as f:
    for line in f:
        if tid0 not in line or '<result>' not in line: continue
        try: d = json.loads(line)
        except Exception: continue
        c = d.get('content')
        if isinstance(c, list): c = ' '.join(x.get('text', '') for x in c if isinstance(x, dict))
        if not isinstance(c, str) or '<task-id>' + tid0 not in c: continue
        got = c[c.index('<result>') + 8:c.rindex('</result>')]; break
if got is None: sys.exit('no reply found')
open(out, 'w', encoding='utf-8').write(got.strip() + '\n'); print('saved', len(got.strip().split('\n')), 'lines')
