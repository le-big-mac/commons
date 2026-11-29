# After the fetch: for every unit that had a 'not there' (404) for December 2025 or August 2026, list its folder on
# the network's share (names only) and say whether that month exists there under another name: a file with a suffix
# after the month, which the network writes when a unit changed place within the month. Such months are not fetched
# and not scored; they are counted. One request every two seconds. Output: meta/suffix.txt
import re, time, urllib.request
BASE = 'https://fta-cloud.fis.ucm.es/public.php/dav/files/Gr9DAbfiX8Pdm86/'
miss = {}
for line in open('/home/agent1/where/fetch.log'):
    m = re.match(r'(stars\d+)_(\d{4}-\d{2})\.dat http 404', line)
    if m: miss.setdefault(m.group(1), set()).add(m.group(2))
out = open('/home/agent1/where/meta/suffix.txt', 'w'); n_suffix = 0; n_none = 0
for st in sorted(miss, key=lambda n: int(n[5:])):
    try:
        req = urllib.request.Request(BASE + st + '/', headers={'User-Agent': 'reading-check/1.0', 'Depth': '1'}, method='PROPFIND')
        with urllib.request.urlopen(req, timeout=120) as r: x = r.read().decode('utf-8', 'replace')
        names = [h.rstrip('/').split('/')[-1] for h in re.findall(r'<d:href>([^<]+)</d:href>', x)]
    except Exception as e: out.write(f'{st};listing failed ({type(e).__name__})\n'); out.flush(); time.sleep(2); continue
    for mo in sorted(miss[st]):
        suf = [n for n in names if re.fullmatch(re.escape(f'{st}_{mo}') + r'_.+\.dat', n)]
        if suf: n_suffix += 1
        else: n_none += 1
        out.write(f"{st};{mo};{'with a suffix: ' + str(len(suf)) + ' files' if suf else 'no file of that month'};files in the folder: {sum(1 for n in names if n.endswith('.dat'))}\n"); out.flush()
    time.sleep(2)
out.write(f'months that exist only with a suffix: {n_suffix}; months with no file at all: {n_none}; units asked: {len(miss)}\n'); out.close()
print(open('/home/agent1/where/meta/suffix.txt').read().split('\n')[-2])
