# Read the Ap column of the two long official outlooks as saved: the 27-day outlook table and the 45-day forecast.
import re, datetime as dt
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
def outlook27(path):
    """{date: Ap} from the 27-day outlook table (rows 'YYYY Mon DD  flux  A  Kp')"""
    out = {}
    for l in open(path, encoding='latin-1'):
        m = re.match(r'^\s*(\d{4})\s+([A-Z][a-z]{2})\s+(\d{1,2})\s+(\d+)\s+(\d+)\s+(\d+)\s*$', l)
        if m and m.group(2) in MON: out[dt.date(int(m.group(1)), MON[m.group(2)], int(m.group(3)))] = float(m.group(5))
    return out
def forecast45(path):
    """{date: Ap} from the 45-day forecast (pairs 'DDMonYY NNN' under the heading for Ap)"""
    out = {}; on = False
    for l in open(path, encoding='latin-1'):
        u = l.upper()
        if 'AP FORECAST' in u and not l.startswith(('#', ':')): on = True; continue
        if 'F10.7' in u and not l.startswith(('#', ':')): on = False
        if on:
            for d, mon, y, v in re.findall(r'(\d{2})([A-Z][a-z]{2})(\d{2})\s+(\d{1,3})', l):
                if mon in MON: out[dt.date(2000 + int(y), MON[mon], int(d))] = float(v)
    return out
if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        a = forecast45(p) if '45' in p else outlook27(p); ds = sorted(a); print(p.split('/')[-1], ': days read', len(a), 'from', ds[0] if ds else None, 'to', ds[-1] if ds else None)   # prints no value
