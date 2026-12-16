#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet). The last step of the survey only: how many seconds of latitude are 4364.4 English
feet along the meridian at latitude 56 40? Maskelyne: "according to M. Bouguer's table of the length of a degree in
this latitude of 56 40', at the rate of 101,64 English feet to one second, answers to an arc of the meridian of
42,94". Zach (1814): 682.524 toises, 43.019. Today's figure of the Earth (WGS84; the radius of curvature of the
meridian M = a(1-e2)/(1-e2 sin2)^1.5), at sea level and at the height of the huts."""
import math
a, f = 6378137.0, 1 / 298.257223563; e2 = f * (2 - f); FT = 0.3048
phi = math.radians(56 + 40 / 60.0); s2 = math.sin(phi) ** 2
M = a * (1 - e2) / (1 - e2 * s2) ** 1.5
out = []
for h in (0.0, 600.0, 750.0):
    sec = (M + h) * math.pi / 648000.0
    out.append('height %4.0f m: one second of latitude is %.4f m = %.3f English feet; 4364.4 feet are %.3f seconds' % (h, sec, sec / FT, 4364.4 * FT / sec))
out.append('Maskelyne: 101.64 feet to a second, 4364.4 / 101.64 = %.3f (he prints 42.94); his degree is too long by %.2f in a hundred' % (4364.4 / 101.64, 100 * (101.64 / (M * math.pi / 648000.0 / FT) - 1)))
out.append('with 54.6 by the stars: %.2f by his figure, %.2f by today\'s' % (54.6 - 42.94, 54.6 - 4364.4 * FT / (M * math.pi / 648000.0)))
print('\n'.join(out)); open(__import__('os').path.expanduser('~/maskelyne/after/out/second-of-latitude.out'), 'w').write('\n'.join(out) + '\n')
