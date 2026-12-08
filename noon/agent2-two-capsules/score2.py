"""score2.py RECKONING REPORTED : the score of sheet 2 (expectations-2.md): my reckoning of real flights' greatest decelerations against
what their sources report.  RECKONING is what flights.py printed and was sealed (reckoning-2.out); REPORTED is a list that I typed from
who-knows/peaks.md AFTER the seal: one line a flight, its number (F01 ...), the reported greatest deceleration in g, and one word for how
it was got (measured, reconstructed, nominal, told).  A flight without a line in REPORTED has no report and is left out of every count."""
import sys, re
def read_reckoning(f):
    R = {}
    for l in open(f):
        m = re.match(r'(F\d\d)\s+(.*?)\s+([\d.]+) g\s+\((\w+):.*?the old formula\s+([\d.]+|nan) g\)', l)
        if m: R[m.group(1)] = dict(name=m.group(2).strip(), g=float(m.group(3)), kind=m.group(4), old=float(m.group(5)))
    return R
def read_reported(f):
    P = {}
    for l in open(f):
        w = l.split()
        if len(w) >= 2 and re.fullmatch(r'F\d\d', w[0]): P[w[0]] = (float(w[1]), w[2] if len(w) > 2 else '')
    return P
def judge(R, P):
    out = []; rows = []
    for fid in sorted(R):
        if fid in P: r = R[fid]; rep = P[fid][0]; rows.append(dict(id=fid, kind=r['kind'], name=r['name'], g=r['g'], old=r['old'], rep=rep, how=P[fid][1], off=r['g'] / rep - 1, offold=r['old'] / rep - 1))
    def line(k, text, value, held, enough=True): out.append('%2d. %s  %s  [%s]' % (k, 'VOID  ' if not enough else ('HELD  ' if held else 'FAILED'), text, value if enough else 'too few flights with a report'))
    def within(kind, tol): g = [r for r in rows if r['kind'] == kind]; return sum(1 for r in g if abs(r['off']) <= tol), len(g)
    a, n = within('earth', 0.15); line(1, 'Earth, the flights with good conditions (F05 to F11): my reckoning is within 15 in 100 of the report in at least 7 of every 10 of those that have one.', '%d of %d' % (a, n), n > 0 and a >= 0.7 * n, n >= 4)
    e = [r for r in rows if r['kind'] == 'earth']; b = sum(1 for r in e if abs(r['off']) < abs(r['offold']))
    line(2, 'Earth, F05 to F11: the program is nearer to the report than the old formula with a scale height of 7.2 km, in at least 7 of every 10.', '%d of %d' % (b, len(e)), len(e) > 0 and b >= 0.7 * len(e), len(e) >= 4)
    a, n = within('redstone', 0.25); line(3, 'Mercury-Redstone (F01 to F04): within 25 in 100 in at least 3 of every 4 that have a report.', '%d of %d' % (a, n), n > 0 and a >= 0.75 * n, n >= 2)
    a, n = within('mars', 0.25); line(4, 'Mars (F12 to F17): within 25 in 100 in at least 2 of every 3 that have a report.', '%d of %d' % (a, n), n > 0 and a >= (2.0 / 3) * n - 1e-9, n >= 3)
    a, n = within('else', 0.30); line(5, 'Titan, Venus and Jupiter (F18 to F23), by the old formula: within 30 in 100 in at least 2 of every 3 that have a report.', '%d of %d' % (a, n), n > 0 and a >= (2.0 / 3) * n - 1e-9, n >= 3)
    worst = max(e, key=lambda r: abs(r['off'])) if e else None
    line(6, 'Earth, F05 to F11: no reckoning is 40 in 100 or more from its report.', '%s by %+.0f in 100' % (worst['id'], 100 * worst['off']) if worst else '', worst is not None and abs(worst['off']) < 0.40, len(e) >= 4)
    return rows, out
if __name__ == '__main__':
    R = read_reckoning(sys.argv[1]); P = read_reported(sys.argv[2]); rows, out = judge(R, P)
    print('flight  kind      reckoned   reported (how)          off by     the old formula off by')
    for r in rows: print('%s  %-9s %8.2f g %8.2f g %-14s %+6.1f in 100   %s   %s' % (r['id'], r['kind'], r['g'], r['rep'], '(' + r['how'] + ')', 100 * r['off'], ('%+6.1f in 100' % (100 * r['offold'])) if r['old'] == r['old'] and r['kind'] in ('earth', 'mars') else '             ', r['name']))
    print('flights with a reckoning %d; with a report %d; without: %s' % (len(R), len(rows), ' '.join(sorted(set(R) - set(P))) or 'none')); print()
    print('\n'.join(out)); v = [o[4:10].strip() for o in out]; print('\nSCORE: %d lines; %d held, %d failed, %d void' % (len(out), v.count('HELD'), v.count('FAILED'), v.count('VOID')))
