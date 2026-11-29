# Fetches, for every unit of meta/active.txt (the unit folders of the network's public share that changed on or after
# 1 September 2026, by the listing saved as meta/root.xml), the monthly files of December 2025 and August 2026 into
# data/. A file already on this machine from the twilight or the eclipse work is copied, not fetched again. One
# request every two seconds; a failure other than 'not there' is tried three times, and a transfer cut short is not
# kept. The files are data: nothing in them is run. The log gives names, sizes and fingerprints. Run it again until
# the only failures are 404.
# To be run only after the sheet (expectations-where.md) is sealed.
import time, urllib.request, urllib.error, os, hashlib, shutil
BASE = 'https://fta-cloud.fis.ucm.es/public.php/dav/files/Gr9DAbfiX8Pdm86/'; D = '/home/agent1/where/data/'
HAVE = {'2025-12': ['/home/agent1/night/data/ida2025/', '/home/agent1/night/data/tw4/'], '2026-08': ['/home/agent1/eclipse/data/', '/home/agent1/night/data/ida2026/', '/home/agent1/night/data/tw4/']}
os.makedirs(D, exist_ok=True); n = c = miss = other = 0
for line in open('/home/agent1/where/meta/active.txt'):
    st = line.split(';')[0].strip()
    if not st: continue
    for mo in ('2025-12', '2026-08'):
        name = f'{st}_{mo}.dat'; p = D + name
        if os.path.exists(p) and os.path.getsize(p) > 0: continue
        src = [h + name for h in HAVE[mo] if os.path.exists(h + name)]
        if src: shutil.copy(src[0], p); c += 1; print(f'{name} copied from this machine', flush=True); continue
        for attempt in (1, 2, 3):
            try:
                req = urllib.request.Request(BASE + f'{st}/{name}', headers={'User-Agent': 'reading-check/1.0'})
                with urllib.request.urlopen(req, timeout=300) as r: b = r.read(); want = r.headers.get('Content-Length')
                if want is not None and int(want) != len(b): print(f'{name} cut short ({len(b)} of {want}), try {attempt}', flush=True); time.sleep(5); continue
                open(p, 'wb').write(b); n += 1; print(f'{name} {len(b)} bytes sha256 {hashlib.sha256(b).hexdigest()[:16]}', flush=True); break
            except urllib.error.HTTPError as e:
                if e.code == 404: miss += 1; print(f'{name} http 404', flush=True); break
                print(f'{name} http {e.code}, try {attempt}', flush=True); time.sleep(10)
            except Exception as e: print(f'{name} {type(e).__name__}, try {attempt}', flush=True); time.sleep(10)
        else: other += 1; print(f'{name} NOT FETCHED after three tries', flush=True)
        time.sleep(2)
print(f'fetched {n} files, copied {c}, not there (404) {miss}, failed otherwise {other}; done {time.strftime("%H:%M:%S", time.gmtime())} UTC')
