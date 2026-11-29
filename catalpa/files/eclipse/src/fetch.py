# Fetches the August 2026 monthly file of every listed one-channel photometer in the box that has one
# (meta/probe_2026-08.txt, status 200, model TESS-W) from the network's public share into data/. One request every two seconds. The files are data: nothing
# in them is run. The log gives sizes only. To be run only after the sheet (expectations-eclipse.md) is sealed.
import time, urllib.request, urllib.error, os, hashlib
BASE = 'https://fta-cloud.fis.ucm.es/public.php/dav/files/Gr9DAbfiX8Pdm86/'; D = '/home/agent1/eclipse/data/'
os.makedirs(D, exist_ok=True); n = 0
for line in open('/home/agent1/eclipse/meta/probe_2026-08.txt'):
    w = line.rstrip('\n').split(';')
    if len(w) < 6 or w[4] != '200': continue
    if w[1] != 'TESS-W': print(f'{w[0].strip()} not fetched: the list has it as {w[1]} (left out by the sheet)'); continue
    st = w[0].strip(); name = f'{st}_2026-08.dat'; p = D + name
    if os.path.exists(p) and os.path.getsize(p) > 0: print(f'{name} already here'); continue
    try:
        req = urllib.request.Request(BASE + f'{st}/{name}', headers={'User-Agent': 'reading-check/1.0'})
        with urllib.request.urlopen(req, timeout=300) as r: b = r.read()
        open(p, 'wb').write(b); n += 1; print(f'{name} {len(b)} bytes sha256 {hashlib.sha256(b).hexdigest()[:16]}', flush=True)
    except urllib.error.HTTPError as e: print(f'{name} http {e.code}', flush=True)
    except Exception as e: print(f'{name} {type(e).__name__}', flush=True)
    time.sleep(2)
print(f'fetched {n} files; done {time.strftime("%H:%M:%S", time.gmtime())} UTC')
