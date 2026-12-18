#!/usr/bin/env python3
"""seal.py: writes sheet/SHA256SUMS and sheet/SEALED (the moment, from the shell's clock) for the files the sheet lists. Refuses if a seal is there, or if a cache of the early years exists."""
import os, sys, hashlib, subprocess
H = os.path.expanduser; HH = H('~/swithin3/'); Z = H('~/swithin2/data/dwd/zips/')
assert not os.path.exists(HH + 'sheet/SEALED') and not os.path.exists(HH + 'sheet/SHA256SUMS'), 'already sealed'
assert not [f for f in os.listdir(HH + 'data') if f.startswith('cache')], 'a cache of the early years exists'
files = ['sheet/sheet.md', 'sheet/sheet-before-design-read.md', 'src/sw3.py', 'out/check.out', 'out/pilot.out', 'out/count.out'] + sorted(Z + f for f in os.listdir(Z))
files += [H('~/drouth/data/oxford_daily.csv'), H('~/drouth/data/oxford_daily_doc.txt'), H('~/swithin2/src/sw2.py'), H('~/swithin2/data/cache.npz'), H('~/swithin2/after/out/looks2.out'), H('~/night/check/check-self-129.md')]
assert len(files) == 6 + 31 + 6
lines = ['%s  %s' % (hashlib.sha256(open(f if f.startswith('/') else HH + f, 'rb').read()).hexdigest(), f) for f in files]
open(HH + 'sheet/SHA256SUMS', 'w').write('\n'.join(lines) + '\n')
now = subprocess.run(['date', '-u', '+%Y-%m-%dT%H:%M:%SZ'], capture_output=True, text=True).stdout.strip(); open(HH + 'sheet/SEALED', 'w').write(now + '\n')
print('sealed', now, len(files), 'files; the list\'s own sum begins', hashlib.sha256(open(HH + 'sheet/SHA256SUMS', 'rb').read()).hexdigest()[:16])
