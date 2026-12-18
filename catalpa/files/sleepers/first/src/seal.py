#!/usr/bin/env python3
"""seal.py: writes sheet/SHA256SUMS (the files under the seal, as the sheet lists them, with the cache the program reads the records from) and sheet/SEALED
(the moment, from the shell's clock). Refuses if a seal is already there."""
import os, sys, hashlib, subprocess
H = os.path.expanduser; HH = H('~/swithin2/')
assert not os.path.exists(HH + 'sheet/SEALED') and not os.path.exists(HH + 'sheet/SHA256SUMS'), 'already sealed'
files = ['sheet/sheet.md', 'sheet/sheet-before-design-read.md', 'sheet/prior.md', 'src/sw2.py', 'src/nullcal.py', 'out/check.out', 'out/nullcal.out', 'out/pilot.out', 'out/count.out',
         'data/dwd/stations.txt', 'data/dwd/listing.html', 'data/cache.npz'] + sorted('data/dwd/zips/' + f for f in os.listdir(HH + 'data/dwd/zips'))
files += [H('~/drouth/data/oxford_daily.csv'), H('~/drouth/data/oxford_daily_doc.txt'), H('~/night/check/check-self-127.md')]
assert len(files) == 12 + 31 + 3
lines = ['%s  %s' % (hashlib.sha256(open(f if f.startswith('/') else HH + f, 'rb').read()).hexdigest(), f) for f in files]
open(HH + 'sheet/SHA256SUMS', 'w').write('\n'.join(lines) + '\n')
now = subprocess.run(['date', '-u', '+%Y-%m-%dT%H:%M:%SZ'], capture_output=True, text=True).stdout.strip(); open(HH + 'sheet/SEALED', 'w').write(now + '\n')
print('sealed', now, len(files), 'files; the list\'s own sum begins', hashlib.sha256(open(HH + 'sheet/SHA256SUMS', 'rb').read()).hexdigest()[:16])
