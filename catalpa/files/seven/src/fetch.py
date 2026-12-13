# fetch.py: the airports' weather reports from the Iowa Environmental Mesonet's archive, one station and one year a request,
# with a pause between requests (the service is offered to programs and asks them to go gently). NOT run before the sheet is sealed.
# Run: nohup setsid ~/ipd/.venv/bin/python -I -B fetch.py > ../out/fetch.out 2>&1 &
import os, subprocess, sys, time
H = os.path.expanduser; B = H('~/seven/'); RAW = B + 'data/raw/'; os.makedirs(RAW, exist_ok=True)
assert os.path.exists(B + 'SEALED-AT'), 'the sheet is not sealed'
sys.path.insert(0, B + 'src'); from seven import STATIONS, Y0, Y1
BASE = 'https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py'; UA = 'reading-check/1.0'; PAUSE = 6
ok = subprocess.run([H('~/ipd/.venv/bin/python'), '-I', '-B', H('~/bin/robots_ok.py'), BASE + '?station=EGLL'], capture_output=True, text=True).stdout
assert ok.startswith('open') or ok.startswith('no robots file'), ok
n = 0
for st in STATIONS:
    for y in range(Y0, Y1 + 1):
        f = RAW + f'{st}-{y}.csv'
        if os.path.exists(f) and os.path.getsize(f) > 200: continue
        url = (f'{BASE}?station={st}&data=wxcodes&data=metar&year1={y}&month1=1&day1=1&year2={y + 1}&month2=1&day2=1&tz=Europe%2FLondon&format=onlycomma&latlon=no&elev=no&missing=M&trace=T&direct=no&report_type=3&report_type=4')
        for attempt in range(3):
            r = subprocess.run(['curl', '-s', '-A', UA, '--max-time', '300', '-o', f + '.part', '-w', '%{http_code}', url], capture_output=True, text=True); code = r.stdout.strip()
            size = os.path.getsize(f + '.part') if os.path.exists(f + '.part') else 0; head = open(f + '.part', encoding='utf-8', errors='replace').readline().strip() if size else ''
            if code == '200' and head.startswith('station,valid'): os.replace(f + '.part', f); break
            print(f'{st} {y}: answer {code}, {size} bytes, first line {head[:60]!r}; attempt {attempt + 1}', flush=True); time.sleep(30)
        else:
            print(f'{st} {y}: GIVEN UP after three attempts', flush=True)
        n += 1; print(f'{time.strftime("%H:%M:%S", time.gmtime())} {st} {y}: {os.path.getsize(f) if os.path.exists(f) else 0} bytes', flush=True); time.sleep(PAUSE)
print('done', n, 'requests', flush=True)
