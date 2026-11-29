# Fetches NASA's daily level-3 total ozone grids (OMPS on NOAA-20, version 2.0; 1 degree; text) from NASA Ozone Watch
# for 15 December 2023 to 15 November 2026 into ozone/ as o3_YYYYMMDD.txt. A day's file name carries the time it was
# processed, which cannot be foreseen, so each year's folder listing is read first and the first date in a name is
# matched (the later of two files for one day is taken). One request every two seconds; three tries; a transfer cut
# short is not kept. The files are data: nothing in them is run. To be run only after the sheet is sealed.
import re, time, urllib.request, urllib.error, os, hashlib, datetime as dt
BASE = 'https://ozonewatch.gsfc.nasa.gov/data/omps_n20/'; D = '/home/agent1/breath/ozone/'; UA = {'User-Agent': 'reading-check/1.0'}
FIRST, LAST = dt.date(2023, 12, 15), dt.date(2026, 11, 15)
os.makedirs(D, exist_ok=True); names = {}
for y in (2023, 2024, 2025, 2026):
    with urllib.request.urlopen(urllib.request.Request(f'{BASE}Y{y}/', headers=UA), timeout=120) as r: page = r.read().decode('utf-8', 'replace')
    for nm, day, stamp in re.findall(r'href="(OMPS-N20_NMTO3-L3-DAILY-Ozone-ASCII_v2\.0_(\d{4}m\d{4})_(\d{4}m\d{4}t\d{6})\.txt)"', page):
        d = dt.datetime.strptime(day, '%Ym%m%d').date()
        if FIRST <= d <= LAST and (d not in names or stamp > names[d][1]): names[d] = (f'Y{y}/{nm}', stamp)
    print(f'listing of {y}: read', flush=True); time.sleep(2)
want = [FIRST + dt.timedelta(days=i) for i in range((LAST - FIRST).days + 1)]
print(f'days wanted {len(want)}; with a file in the listings {sum(1 for d in want if d in names)}', flush=True); n = have = miss = other = 0
for d in want:
    p = f'{D}o3_{d:%Y%m%d}.txt'
    if os.path.exists(p) and os.path.getsize(p) > 100000: have += 1; continue
    if d not in names: miss += 1; print(f'{d} no file in the listing', flush=True); continue
    for attempt in (1, 2, 3):
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + names[d][0], headers=UA), timeout=120) as r: b = r.read(); wantlen = r.headers.get('Content-Length')
            if wantlen is not None and int(wantlen) != len(b): print(f'{d} cut short, try {attempt}', flush=True); time.sleep(5); continue
            open(p, 'wb').write(b); n += 1; print(f'{d} {names[d][0].split("/")[1]} {len(b)} bytes sha256 {hashlib.sha256(b).hexdigest()[:16]}', flush=True); break
        except urllib.error.HTTPError as e: print(f'{d} http {e.code}, try {attempt}', flush=True); time.sleep(10)
        except Exception as e: print(f'{d} {type(e).__name__}, try {attempt}', flush=True); time.sleep(10)
    else: other += 1; print(f'{d} NOT FETCHED after three tries', flush=True)
    time.sleep(2)
print(f'fetched {n}, already here {have}, not in the listings {miss}, failed {other}; done {time.strftime("%H:%M:%S", time.gmtime())} UTC')
