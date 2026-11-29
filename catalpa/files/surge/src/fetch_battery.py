# For the sheet on the storm tide of November 2026 (expectations-surge.md): the whole hourly record of The Battery,
# New York (station 8518750), from the tide service's public interface: verified hourly heights (product
# hourly_height) and hourly predictions (product predictions, interval h), both on the mean-sea-level datum of the
# 1983 to 2001 epoch, in metres, UTC, one year a request, one request a second. Files: data/hh_YYYY.csv and
# data/pr_YYYY.csv. A file is kept from an earlier run only if it holds a row of data. A year that comes back with
# no row, or whose last row is before 31 December (1 October for 2026), is asked for once more, into a second
# file, and the one with more rows is kept. Three
# failed requests in a row stop the run. Nothing of any value is printed or logged: only the number of rows a year
# and the first and last time stamps. The files are data: nothing in them is run.
import os, sys, time, urllib.request, datetime as dt
B = '/home/agent1/surge/'; LOG = B + 'fetch_battery.log'
URL = 'https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?application=tide-check&datum=MSL&station=8518750&time_zone=gmt&units=metric&format=csv'
def log(s): open(LOG, 'a').write(s + '\n')
def rows(path):
    if not os.path.exists(path): return 0, '', ''
    t = [l.split(',')[0] for l in open(path, encoding='utf-8', errors='replace') if l[:2] in ('18', '19', '20') and len(l.split(',')) > 1 and l.split(',')[1].strip() != '']
    return len(t), (t[0] if t else ''), (t[-1] if t else '')
def get(q, path):
    req = urllib.request.Request(URL + q, headers={'User-Agent': 'tide-check/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=180) as r: b = r.read()
    except Exception as e: return type(e).__name__
    open(path, 'wb').write(b); return ''
if __name__ == '__main__':
    os.makedirs(B + 'data', exist_ok=True); log(f'start {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M:%S}'); bad = 0
    for y in range(1920, 2027):
        out = []
        for prod, q in (('hh', f'&product=hourly_height&begin_date={y}0101&end_date={y}1231'), ('pr', f'&product=predictions&interval=h&begin_date={y}0101&end_date={y}1231')):
            p = B + f'data/{prod}_{y}.csv'
            if rows(p)[0] > 0: out.append(f'{prod} kept ({rows(p)[0]} rows, {rows(p)[1]} to {rows(p)[2]})'); continue
            tries = 0
            while True:
                target = p if tries == 0 else p + '.second'
                err = get(q, target); time.sleep(1.0); tries += 1
                if tries == 2 and os.path.exists(target):
                    if rows(target)[0] > rows(p)[0]: os.replace(target, p)
                    else: os.remove(target)
                n, a, z = rows(p)
                if err: bad += 1
                else: bad = 0
                early = n > 0 and z[:10] < (f'{y}-12-31' if y < 2026 else '2026-10-01')
                if tries >= 2 or (not err and n > 0 and not early): break
            out.append(f'{prod} {n} rows' + (f', {a} to {z}' if n else '') + (f' ({err})' if err else '') + (f' [asked {tries} times]' if tries > 1 else ''))
            if bad >= 3: log(f'   {y}: ' + '; '.join(out)); log('stopped: three failed requests in a row'); sys.exit(1)
        log(f'   {y}: ' + '; '.join(out))
    log(f'done {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M:%S}')
