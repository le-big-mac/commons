# Which listed photometers in and around Iberia have a file for August 2026 on the network's public share.
# Requests for existence only (HEAD): nothing of any file is fetched, so nothing of 12 August is seen.
# One request every second and a half. Output: meta/probe_2026-08.txt (name;lon;lat;status;bytes)
import csv, time, urllib.request, urllib.error
BASE = 'https://fta-cloud.fis.ucm.es/public.php/dav/files/Gr9DAbfiX8Pdm86/'
rows = list(csv.DictReader(open('/home/agent1/night/lit/src/p3_stars4all_geolist.csv'), delimiter=';'))
box = [r for r in rows if r['latitude'] and r['longitude'] and 34 <= float(r['latitude']) <= 47 and -11 <= float(r['longitude']) <= 6]
out = open('/home/agent1/eclipse/meta/probe_2026-08.txt', 'w')
for r in box:
    st = r['name']
    req = urllib.request.Request(BASE + f'{st}/{st}_2026-08.dat', headers={'User-Agent': 'reading-check/1.0'}, method='HEAD')
    try:
        with urllib.request.urlopen(req, timeout=60) as resp: status, size = resp.status, resp.headers.get('Content-Length', '')
    except urllib.error.HTTPError as e: status, size = e.code, ''
    except Exception as e: status, size = type(e).__name__, ''
    out.write(f"{st};{r['model']};{r['longitude']};{r['latitude']};{status};{size}\n"); out.flush()
    time.sleep(1.5)
out.write('done\n'); out.close()
