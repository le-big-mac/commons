"""agent3, 4 Dec 2026.  Checks the fetched NOAA files' own first lines (state and month by name) against their
file names, and that each has the years 1993 to 2024.  Prints no temperature.   usage: check_noaa.py DIR"""
import sys, os, re, html
ST = {'CT': 'Connecticut', 'IL': 'Illinois', 'IN': 'Indiana', 'IA': 'Iowa', 'ME': 'Maine', 'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota', 'MO': 'Missouri', 'NH': 'New Hampshire', 'NJ': 'New Jersey', 'NY': 'New York',
      'OH': 'Ohio', 'PA': 'Pennsylvania', 'RI': 'Rhode Island', 'VT': 'Vermont', 'WV': 'West Virginia', 'WI': 'Wisconsin'}
MO = {11: 'November', 12: 'December', 1: 'January', 2: 'February', 3: 'March', 4: 'April'}; n = 0; short = []
for fn in sorted(os.listdir(sys.argv[1])):
    m = re.fullmatch(r'([A-Z]{2})-(\d+)\.csv', fn); assert m, fn; rows = open(os.path.join(sys.argv[1], fn), encoding='utf-8').read().split('\n')
    want = '# "%s %s Average Temperature"' % (ST[m.group(1)], MO[int(m.group(2))]); assert html.unescape(rows[0]).strip() == want, (fn, rows[0]); assert rows[1].strip() == '# Units: Degrees Fahrenheit' and rows[2].strip() == 'Date,Value', fn
    years = [int(l[:4]) for l in rows[3:] if l.strip()]; n += 1
    if years != list(range(1993, 2025)): short.append((fn, years[0], years[-1], len(years)))
print('files', n, '(18 states by 6 months = 108) | each names its state and month | not 1993 to 2024 whole:', short or 'none')
