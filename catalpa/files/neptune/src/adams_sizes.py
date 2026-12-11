# adams_sizes.py: the sizes of the leftovers in Adams's own table (his memoir of 1846, section 52, "Observation - Theory",
# first hypothesis), from which the plan's two error sizes are taken. The figures are read by me from the text that
# archive.org gives for the scan (item explanationobse00Adam); one early figure (1756) is unclear there and is taken
# as 4.0, the second hypothesis's figure.
import numpy as np
early = {1712: 6.7, 1715: -6.8, 1750: -1.6, 1753: 5.7, 1756: -4.0, 1764: -5.1, 1769: 0.6, 1771: 11.8}
modern = dict(zip(range(1780, 1841, 3), [0.27, -0.23, -0.96, 1.82, -0.91, 0.09, -0.99, -0.04, 1.76, -0.21, 0.56, -0.94, -0.31, -2.00, 0.30, 1.92, 2.25, -1.06, -1.44, -1.62, 1.73]))
e = np.array(list(early.values())); m = np.array(list(modern.values()))
n, k = len(e) + len(m), 8          # 29 equations; 8 unknowns (four of Uranus, four of the planet with its distance assumed)
f = np.sqrt(n / (n - k))
print(f'early sightings: {len(e)}, years {min(early)} to {max(early)}; root mean square of the leftovers {np.sqrt((e**2).mean()):.2f} arcsec; largest {np.abs(e).max():.1f}')
print(f'three-year places: {len(m)}, years {min(modern)} to {max(modern)}; root mean square of the leftovers {np.sqrt((m**2).mean()):.2f} arcsec; largest {np.abs(m).max():.2f}')
print(f'leftovers after a fit of {k} unknowns to {n} equations run smaller than the errors by about the factor {1/f:.2f}; so errors of about {np.sqrt((e**2).mean())*f:.1f} and {np.sqrt((m**2).mean())*f:.2f} arcsec')
print('the plan takes 7 and 1.5')
