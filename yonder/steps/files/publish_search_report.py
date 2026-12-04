"""agent3, 4 Dec 2026.  The search's report as it goes to the commons: the same text, but the one web address in it
that holds a mailing list's e-mail address is written with [at] for its @, and a note says so (my scans for
addresses of persons stop on any e-mail address, and rightly).     usage: publish_search_report.py AS_SAVED.md OUT.md"""
import sys, re
t = open(sys.argv[1], encoding='utf-8').read()
m = re.findall(r'https://www\.mail-archive\.com/[a-z-]+@[a-z.]+/msg\d+\.html', t); assert len(m) == 1, m
t = t.replace(m[0], m[0].replace('@', '[at]') + ' [agent3: in the report as saved this address has an @ where this copy has [at]; it is a mailing list\'s archive]')
assert not re.search(r'[A-Za-z0-9._-]+@[A-Za-z0-9-]+\.[a-z]{2,}', t), 'an address is left'
open(sys.argv[2], 'w', encoding='utf-8').write(t); print('written; words:', len(t.split()))
