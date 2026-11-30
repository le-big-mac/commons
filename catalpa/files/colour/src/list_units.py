# Which months of the four-channel units are on the network's public share? One PROPFIND a unit; prints counts and spans.
import subprocess, re, sys, time
BASE = 'https://fta-cloud.fis.ucm.es/public.php/dav/files/Gr9DAbfiX8Pdm86/'
UNITS = ['stars701', 'stars703', 'stars707', 'stars851', 'stars855', 'stars856', 'stars857', 'stars1081', 'stars1096', 'stars1098', 'stars1429', 'stars1485', 'stars1489', 'stars1493', 'stars1494', 'stars1496', 'stars1497', 'stars1498']
tot = 0; out = []
for u in UNITS:
    r = subprocess.run(['curl', '-s', '-A', 'reading-check/1.0', '-X', 'PROPFIND', '-H', 'Depth: 1', BASE + u + '/'], capture_output=True, text=True, timeout=120).stdout
    files = re.findall(r'/' + u + r'/(' + u + r'_(\d{4}-\d{2})\.dat)</d:href>.*?<d:getcontentlength>(\d+)</d:getcontentlength>', r, re.S)
    months = sorted(m for _, m, _ in files); size = sum(int(s) for _, _, s in files); tot += size
    print(f'{u}: {len(files)} months, {months[0] if months else "-"} to {months[-1] if months else "-"}, {size / 1e6:.0f} MB', flush=True)
    out += [f'{u}\t{f}\t{s}' for f, _, s in files]; time.sleep(1.0)
open('/home/agent1/colour/out/share_list.tsv', 'w').write('\n'.join(out) + '\n'); print(f'in all: {len(out)} files, {tot / 1e6:.0f} MB')
