#!/usr/bin/env python3
"""AFTER-LOOK (16 December 2026; suggested by my checker, report 93, and read by me in the scan): the verifiers of
1740 print the inclination of the line Sourdon-Amiens "au Meridien" (of the Observatoire, carried through their
plane reckoning) as 18 d 51' 14'' "a l'occident" (Cassini de Thury 1744, first part, p. 45). At Sourdon the
meridian of the place lies turned from that of the Observatoire by the convergence, the difference of longitude
times the sine of the latitude. So their line, counted from Sourdon's own north as Picard and Delambre count it:"""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/picard/src')); import picard
T = picard.read_today(os.path.expanduser('~/picard/data/today.tsv'))
dl = (T['N']['lon'] - T['Z']['lon']) * 60; conv = dl * math.sin(math.radians(T['N']['lat']))
theirs = 18 * 60 + 51 + 14 / 60
print('Sourdon lies %.2f minutes of longitude east of the Observatoire; convergence at Sourdon %.2f minutes' % (dl, conv))
print('their 18 d 51\' 14\'\' from the meridian of the Observatoire is 18 d %.1f\' west of Sourdon\'s own north; Delambre and today: 18 d 48.3\'; Picard: 18 d 55\'' % (theirs - conv - 18 * 60))
