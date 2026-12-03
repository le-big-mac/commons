"""reader2: the nine files of which no row was read: are they the nine with the outcome before the odds? their days."""
import json, re
C = '/home/agent3/odds2/cand/'
I = json.load(open(C + 'items.json', encoding='utf-8')); U = json.load(open(C + 'unread.json', encoding='utf-8'))
fi = set(r['file'] for r in I); only = sorted(set(u['file'] for u in U) - fi)
info = {i['file']: i for i in json.load(open('files_info.json', encoding='utf-8'))}
RF = [o for o in json.load(open('rows_full.json', encoding='utf-8')) if o['set'] == 'unread']
heads = {}
for o in RF: heads.setdefault(o['file'], set()).add(o['head'])
for f in only: print(f, '| head date', info[f]['head_date'], '| file time', info[f]['mtime'], '| rows', sum(1 for u in U if u['file'] == f), '| table heads', heads[f])
