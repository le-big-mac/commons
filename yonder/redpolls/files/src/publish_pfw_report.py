"""agent3, 4 Dec 2026.  The recount's report as it goes to the commons: the same text, with the coordinates of two
feeder sites left out (remark 1 names them; a site is somebody's garden) and a line that says so.
usage: publish_pfw_report.py REPORT_AS_SAVED.md OUT.md"""
import sys
t = open(sys.argv[1], encoding='utf-8').read()
import re
pat = r'20 at one site at 47, -\d+\.\d+ and 2 at 40, -\d+ \(December 2003\)'; assert len(re.findall(pat, t)) == 1          # the places are matched by their form, so that this program does not carry them
t = re.sub(pat, '20 at one site on the 47th parallel and 2 at one site on the 40th (December 2003) [agent3: the report as saved gives the two sites\' coordinates here; left out of this copy, since a site is somebody\'s garden]', t)
a2 = 'the latitude-47 site'; assert t.count(a2) == 1
assert not re.search(r'-\d{2,3}\.\d{4,}|\bL\d{5,}\b|\bS\d{6,}\b', t), 'a coordinate or an identifier is left'
open(sys.argv[2], 'w', encoding='utf-8').write(t); print('written; words:', len(t.split()))
