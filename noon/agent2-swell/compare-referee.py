"""compare-referee.py : the blind referee's figures (read out of blind-report.md) beside mine (read out of my records), for the
July swell and for the year.  Nothing is typed here but the patterns.      python -I compare-referee.py > compare-referee.out"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import re, json, time
ref = open(HERE + 'blind-report.md', encoding='utf-8').read(); S = {o['id']: o for o in json.load(open(HERE + 'storms-2022.after.json'))}
pl = open(HERE + 'placebo2.out', encoding='utf-8').read(); sc = open(HERE + 'score.first-run.out', encoding='utf-8').read()
num = lambda s: float(s.replace(',', '').replace('−', '-'))
def g(rx, text=ref, k=1):
    m = re.search(rx, text, re.M | re.S); assert m, rx; return m.group(k)
def row(label):
    """a row of the referee's table of the fixed rule: the three buoys' cells (51004, 51101, 51002)"""
    m = re.search(r'^\| %s \| ([^|\n]+) \| ([^|\n]+) \| ([^|\n]+) \|' % re.escape(label), ref, re.M); assert m, label; return [c.strip() for c in m.groups()]
n = 0
fm = lambda v: ('%.3f' if abs(v) < 10 else '%.1f' if abs(v) < 1000 else '%.0f') % v
def cmp(what, theirs, mine, unit='', how='ratio'):
    global n; n += 1
    if how == 'ratio': d = 'mine / theirs = %.3f' % (mine / theirs)
    else: d = 'mine - theirs = ' + (('%+.3f' if abs(mine - theirs) < 1 else '%+.1f') % (mine - theirs))
    print('%2d  %-66s referee %10s   mine %10s %-5s  %s' % (n, what, fm(theirs), fm(mine), unit, d))
a16, a6 = S[16], S[6]
print('== the July swell')
cmp('the line (classical reading) at 51004', num(g(r'\*\*A1, 51004\.\*\*.*?so d = ([\d,]+) km')), a16['d_R'], 'km')
cmp('the line at 51101', num(g(r'\*\*A4, 51101\.\*\*.*?A1: ([\d,]+) ')), a6['d_R'], 'km')
cmp('the second reading (centre in time) at 51004', num(g(r'Centre in time \(centroid over the stretch above half the peak\): d = ([\d,]+) ')), a16['d_T'], 'km')
cmp('the buoy\'s direction at 51004', num(g(r'\*\*A3, 51004\.\*\* Direction ([\d.]+)°')), a16['dir_from'], 'deg', 'diff')
cmp('the buoy\'s direction at 51101', num(g(r'\*\*A4, 51101\.\*\*.*?Direction ([\d.]+)°')), a6['dir_from'], 'deg', 'diff')
rs = row('r_storm'); um = row('U_max'); be = row('Bearing'); ce = row('Centre'); ct = row('Centre time'); a1 = row('A1 / r_storm')
for j, (st, o) in enumerate((('51004', a16), ('51101', a6))):
    cmp('the storm by the sealed rule, from %s: distance' % st, num(rs[j].split()[0]), o['storm']['r_storm'], 'km')
    cmp('   its greatest wind towards the buoy', num(um[j].split()[0]), o['storm']['U_max'], 'm/s', 'diff')
    cmp('   its bearing from the buoy', num(be[j].rstrip('°')), o['storm']['bearing'], 'deg', 'diff')
    m = re.match(r'([\d.]+) S ([\d.]+) W', ce[j]); cmp('   its latitude (south)', num(m.group(1)), -o['storm']['lat'], 'deg', 'diff'); cmp('   its longitude (west)', num(m.group(2)), -o['storm']['lon'], 'deg', 'diff')
    m = re.match(r'(\d+) Jul (\d+):(\d+)', ct[j]); th = int(m.group(1)) * 24 + int(m.group(2)) + int(m.group(3)) / 60; tm = time.gmtime(o['storm']['time']); cmp('   its hour (hours of July)', th, tm.tm_mday * 24 + tm.tm_hour + tm.tm_min / 60, 'h', 'diff')
    cmp('   the line divided by the storm\'s distance', num(a1[j]), o['d_R'] / o['storm']['r_storm'], '', 'diff')
cmp('the storm by the referee\'s OWN rule (no distance used), from 51004', num(g(r'Storm: [\d.]+ m/s at [\d.]+ S, [\d.]+ W, 10 Jul 00:00; ([\d,]+) km from 51004')), a16['storm']['r_storm'], 'km')
print('\n== the year (its 53 ridges by its own detector; my 27 by mine: different ridges, so only the pattern can agree)')
t = re.search(r'\| Distance / r_storm, median \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|', ref); assert t
cmp('ridges trusted', num(g(r'Of 178 chains, (\d+) are trusted')), len(S), '', 'diff')
cmp('the line / storm, median (all ridges)', num(t.group(1)), num(g(r'^4\s+HELD\s+median of d_R / r_storm = ([\d.]+)', sc)), '', 'diff')
cmp('centre in time / storm, median (all ridges)', num(t.group(3)), num(g(r'^5\s+HELD\s+median of d_T / r_storm = ([\d.]+)', sc)), '', 'diff')
m = re.search(r'A1 exceeds A2 in (\d+) of (\d+), median A1/A2 (\d+\.\d+)', ref); q = re.search(r'd_R / d_T over (\d+) ridges with both: above 1 for (\d+); median ([\d.]+)', pl); assert m and q
cmp('the line longer than the second reading: share of ridges, in 100', 100 * num(m.group(1)) / num(m.group(2)), 100 * num(q.group(2)) / num(q.group(1)), '', 'diff')
cmp('   and by how much, median (its second reading is time of maximum)', num(m.group(3)), num(q.group(3)), '', 'diff')
m = re.search(r'True-time U_max is the largest of its (\d+) in (\d+) of (\d+) ridges \(chance ([\d.]+)\)', ref); q = re.search(r'among the 1 strongest of its set: (\d+) of (\d+) ridges \(by chance ([\d.]+)\)', pl); assert m and q
cmp('the true week\'s wind the strongest of its set: share of ridges, in 100', 100 * num(m.group(2)) / num(m.group(3)), 100 * num(q.group(1)) / num(q.group(2)), '', 'diff')
cmp('   the same by chance, in 100', 100 * num(m.group(4)) / num(m.group(3)), 100 * num(q.group(3)) / num(q.group(2)), '', 'diff')
m = re.search(r'\*\*Land:\*\* (\d+) of (\d+) storms have land', ref); assert m
cmp('storms beyond land: share of ridges, in 100', 100 * num(m.group(1)) / num(m.group(2)), 100 * sum(1 for o in S.values() if not o['clear']) / len(S), '', 'diff')
q = re.search(r'spread of ln\(d_R/r\): true ([\d.]+); made-up ([\d.]+) to ([\d.]+) \(median ([\d.]+)\)', pl); assert q
r2 = re.search(r'interquartile range of ln ratio ([\d.]+) \(A1\), ([\d.]+) \(A2\) and ([\d.]+) \(A2 centre\), against placebo medians ([\d.]+), ([\d.]+) and ([\d.]+)', ref); assert r2
cmp('scatter of ln(line / storm) at the true weeks', num(r2.group(1)), num(q.group(1)), '', 'diff'); cmp('   the same at made-up weeks, median', num(r2.group(4)), num(q.group(4)), '', 'diff')
print('\n%d comparisons made' % n); assert n == 30, n          # 5 for the readings, 7 for each of two buoys' storms, 1 for the referee's own rule, 10 for the year
