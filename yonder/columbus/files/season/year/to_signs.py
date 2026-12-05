"""agent3, 5 Dec 2026.  Turns the year's agreed reading (moons-agreed.json: degrees and minutes at four noons, no
signs) into the form that ../syzygies/syz.py reads: for each Moon the two inner noons with their signs, found as
year.py finds them (the Sun's from a short modern formula for the day, the Moon's from its standing near the Sun
or opposite it).     usage: to_signs.py MOONS.json OUT_TRANSCRIPTION.json"""
import sys, json, math
SIGNS = 'Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split()
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
def sun_modern(jd):
    n = jd - 2451545.0; L = (280.460 + 0.9856474 * n) % 360.0; g = math.radians((357.528 + 0.9856003 * n) % 360.0); T = n / 36525.0
    return (L + (1.9146 - 0.004817 * T) * math.sin(g) + 0.019993 * math.sin(2 * g)) % 360.0
def sign_of(deg, minute, near, lo, hi):
    fits = [s for s in range(12) if lo <= wrap(30.0 * s + deg + minute / 60.0 - near) <= hi]; assert len(fits) == 1, (deg, minute, near, fits); return fits[0]
out = []
for mo in json.load(open(sys.argv[1]))['rows']:
    y, m, d = [int(v) for v in mo['key'].split('-')]; target = 180.0 if mo['kind'] == 'opposition' else 0.0; j1 = jdn(y, m, d) - 44.0 / 1440.0; r1, r2 = mo['noons'][1], mo['noons'][2]
    s1 = sign_of(r1['sun_deg'], r1['sun_min'], sun_modern(j1), -1.5, 1.5); s2 = sign_of(r2['sun_deg'], r2['sun_min'], sun_modern(j1 + 1), -1.5, 1.5); S1 = 30.0 * s1 + r1['sun_deg'] + r1['sun_min'] / 60.0
    m1 = sign_of(r1['moon_deg'], r1['moon_min'], S1 + target - 7.5, -15.0, 15.0); M1 = 30.0 * m1 + r1['moon_deg'] + r1['moon_min'] / 60.0; m2 = sign_of(r2['moon_deg'], r2['moon_min'], M1 + 13.5, -2.5, 2.5)
    for r, ss, ms in ((r1, s1, m1), (r2, s2, m2)): out.append({'page': '%04d-%02d' % (y, m), 'day': d if r is r1 else d + 1, 'sun_sign': SIGNS[ss], 'sun_deg': r['sun_deg'], 'sun_min': r['sun_min'], 'moon_sign': SIGNS[ms], 'moon_deg': r['moon_deg'], 'moon_min': r['moon_min']})
json.dump(out, open(sys.argv[2], 'w'), indent=1); print('rows written: %d' % len(out))
