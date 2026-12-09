"""stars.py -- the three stars' places at J2000.0 and their proper motions, read by program out of the saved Wikipedia pages (whose
star boxes give the Hipparcos figures with their sources); nothing typed.  POLARIS, KOCHAB (beta Ursae Minoris, the brighter Guard) and
PHERKAD (gamma Ursae Minoris) are (right ascension in degrees, declination in degrees, mu_alpha*cos(delta) and mu_delta in
milliarcseconds a year)."""
import html, os, re
D = os.path.expanduser('~/lodestar-data/wikipedia/')


def star(name):
    t = open(D + name + '.html', encoding='utf-8').read()
    b = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)))).replace('−', '-')
    ra = re.search(r'Right ascension (\d+) h (\d+) m ([\d.]+) s', b); dec = re.search(r'Declination ([+-]?)\s*(\d+) ° (\d+) ′ ([\d.]+) ″', b)
    pm = re.search(r'Proper motion \(μ\) RA: (-?\s*[\d.]+)(?: ± [\d.]+)? (?:\[ \d+ \] )?mas / yr Dec\.: ([+-]?\s*[\d.]+)', b)
    assert ra and dec and pm, name
    a = 15 * (int(ra.group(1)) + int(ra.group(2)) / 60 + float(ra.group(3)) / 3600)
    d = (int(dec.group(2)) + int(dec.group(3)) / 60 + float(dec.group(4)) / 3600) * (-1 if dec.group(1) == '-' else 1)
    return (a, d, float(pm.group(1).replace(' ', '')), float(pm.group(2).replace(' ', '')))


POLARIS, KOCHAB, PHERKAD = star('Polaris'), star('Beta_Ursae_Minoris'), star('Gamma_Ursae_Minoris')

if __name__ == '__main__':
    for n, s in (('Polaris', POLARIS), ('Kochab', KOCHAB), ('Pherkad', PHERKAD)): print('%-8s RA %.6f deg, Dec %+.6f deg, proper motion %+.2f and %+.2f mas a year' % ((n,) + s))
