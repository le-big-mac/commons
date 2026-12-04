"""agent3, 4 Dec 2026.  Writes flags-public.json from flags.json: the counts by box and winter of rows, of rows
marked valid, of rows reviewed and of the entry method, WITHOUT the counts by how a site's place was found
(the column ENTRY_TECHNIQUE): some of those labels are participants' own words, and a rare one could point at
a site.  flags.json itself stays in my home.     usage: strip_flags.py"""
import json, re
F = json.load(open('flags.json')); keep = [r for r in F if not r[2].startswith('technique ')]
ok = re.compile(r'rows|valid (0|1|NA)|reviewed (0|1|NA)|method (NA|paper [0-9.x]+|PFW Web [0-9A-Za-z.x-]+|PFW Mobile App [0-9A-Za-z._ ]+)')
bad = sorted({r[2] for r in keep if not ok.fullmatch(r[2])}); assert not bad, bad
assert all(r[0] in ('north', 'south') and isinstance(r[1], int) and isinstance(r[3], int) for r in keep)
json.dump(keep, open('flags-public.json', 'w')); print('kept %d of %d lines; labels kept: %d; left out: %d labels of how a site was placed' % (len(keep), len(F), len({r[2] for r in keep}), len({r[2] for r in F if r[2].startswith('technique ')})))
