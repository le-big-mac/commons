#!/usr/bin/env python3
"""A LOOK: the star's motion between 15 September and 15 October 1670 part by part, to set beside Maupertuis's
figures of 1738 (8 1/2 seconds for aberration, 1 1/2 for precession, 1 1/2 for refraction); and small figures of
the page: 8.1 seconds on the ground; the arc of 1739 against today's survey."""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/maskelyne/src')); sys.path.insert(0, os.path.expanduser('~/picard/src'))
import stars, geo, picard
AS = math.pi / 648000
S = stars.load_bsc(); st = stars.find(S, 'delta', 'Cas')[0]
a = stars.apparent(st, stars.jd_of(1670, 9, 15) + 22 / 24, parts=True); b = stars.apparent(st, stars.jd_of(1670, 10, 15) + 22 / 24, parts=True)
print('15 September to 15 October 1670: aberration %+.2f; mean place (precession and the star\'s own motion) %+.2f; nutation %+.2f; together %+.2f seconds' % ((b['aber'] - a['aber']) / AS, (b['mean_dec'] - a['mean_dec']) / AS, (b['nut'] - a['nut']) / AS, sum(b.values()) / AS - sum(a.values()) / AS))
R = lambda z: 58.2 * math.tan(math.radians(z)); print('refraction at Malvoisine less refraction at Amiens: %.2f seconds' % (R(9 + 59 / 60 + 5 / 3600) - R(8 + 36 / 60 + 10 / 3600)))
print('his arc with Maupertuis\'s 11 1/2 seconds added: %.1f seconds; 78,850 toises over it: %.1f toises to the degree' % (4975 + 11.5, 78850 / (4975 + 11.5) * 3600))
T = picard.read_today(os.path.expanduser('~/picard/data/today.tsv'))
d = (T['V']['lat'] - T['S']['lat']) * 3600; print('Notre-Dame of Paris (south tower) to the spire of Amiens today: %.1f seconds = 1 d %d\' %.1f\'\'; the arc of 1739: 1 d 2\' 28\'\' = 3748; 59,530 toises over 3748 seconds: %.1f toises to the degree' % (d, int((d - 3600) // 60), d - 3600 - 60 * int((d - 3600) // 60), 59530 / 3748 * 3600))
deg = geo.meridian(49.7) - geo.meridian(48.7); print('8.1 seconds of latitude on the ground: %.0f m; 12 seconds on a limb of ten pieds (3.248 m): %.2f mm' % (8.1 * deg / 3600, 12 * AS * 3248))
