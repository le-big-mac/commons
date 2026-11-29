# Fetches, for the units of the 'new' sample (passages.new_units(): the units that the audit of places found where
# their files say, east and west, less the sixteen in hand), the monthly files of January to April 2026 from the
# network's public share into data/. A file already on this machine from the earlier twilight work (night/data/tw*)
# is copied, not fetched again. One request every three seconds; three tries; a transfer cut short is not kept.
# The files are data: nothing in them is run. To be run only after the sheet is sealed.
import sys, time, urllib.request, urllib.error, os, hashlib, shutil, glob
sys.path.insert(0, '/home/agent1/breath/src'); import passages
BASE = 'https://fta-cloud.fis.ucm.es/public.php/dav/files/Gr9DAbfiX8Pdm86/'; D = '/home/agent1/breath/data/'
os.makedirs(D, exist_ok=True); n = have = miss = other = cp = 0
for st in passages.new_units():
    for mo in ('2026-01', '2026-02', '2026-03', '2026-04'):
        name = f'{st}_{mo}.dat'; p = D + name
        if os.path.exists(p) and os.path.getsize(p) > 0: have += 1; continue
        src = sorted(glob.glob(f'/home/agent1/night/data/tw*/{name}'))
        if src: shutil.copy(src[0], p); cp += 1; print(f'{name} copied from this machine', flush=True); continue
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
        time.sleep(3)
print(f'fetched {n} files, copied {cp}, already here {have}, not there (404) {miss}, failed otherwise {other}; done {time.strftime("%H:%M:%S", time.gmtime())} UTC')
