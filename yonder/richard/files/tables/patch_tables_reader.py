"""agent3, 5 Dec 2026.  tables.py after the reader's findings 2, 3, 4, 14 and 22:
 - Halley's mean motion to the moment is taken from the rows of his own table (1 May, and 1 to 8 May for seven
   days), not from one day's difference of two rounded rows carried over 115 days (that made 12.9' of 12.0');
 - the estimate of what Halley's tables would give is made from the PLACE, not the mean anomaly: Halley's mean
   longitude and aphelion, Kepler's rule on the orbit his table of distances holds (38710, 7970), against
   Leadbetter's place; with the two terms the first form left out (the aphelions differ; Street's table of the
   equation is not Kepler's rule) shown each by itself;
 - Street's precession and his Earth's place at the moment are reckoned, as a third check that the time of
   conjunction itself is Street's;
 - the docstring names the scan of the 1728 tables and says what was read in it."""
p = 'tables.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new); n += 1
def cut(a, b, new):
    global s, n; i = s.index(a); j = s.index(b); assert s.count(a) == 1 and s.count(b) == 1 and i < j; s = s[:i] + new + s[j:]; n += 1
swap('"Mercury\'s Mean Motion in Years Current", the row for 1753 (the same table stands in the edition of 1728)', '"Mercury\'s Mean Motion in Years Current", the row for 1753.  In the printing of 1728 (item\n           bim_eighteenth-century_new-tables-of-the-motion_leadbetter-charles_1728, leaf 93, p. 90) I read the page before,\n           which ends at 1728 and runs on into this one')
swap("leaf 177 \"Epochae mediorum motuum Mercurii\";", "leaf 177 \"Epochae mediorum motuum Mercurii\"; leaf 179 \"Medius motus Mercurii ad dies mensium\" (1 May 4s 15 10' 39\", 8 May 5s 13 49' 27\");")
cut("rateH = (dms(4, 19, 16, 12)", "logH_sun = 5.004377", '''may1, may8 = dms(4, 15, 10, 39), dms(5, 13, 49, 27); week = may8 - may1; rateH = week / 7.0      # Halley's table for the days of the months: the rows for 1 and 8 May
start = (1752, 12, 31, 0, 0, 0); dT = days(start, T); frac = dT - 114.0; assert 0 < frac < 1      # 24 April is seven days before 1 May: the motion to its noon is the row for 1 May less the week's
motionH = (may1 - week) + rateH * frac; aphH_now = {k: H1753[k] + 52.6 / 3600 * dT / 365.25 for k in ('aphelion_as_headed_left', 'aphelion_as_the_run_wants')}
longH = (H1753['longitude'] + motionH) % 360.0; HM = {k: (longH - aphH_now[k]) % 360.0 for k in aphH_now}; LM = (L1753 + 360.0 / per * dT) % 360.0
''')
cut("# what 12' of mean anomaly are worth in time", "# Halley's own list of 1691", '''# ---------------------------------------------------------------- what Halley's tables would have given: the place, not the mean anomaly
a, e = 0.38710, 7970 / 38710.0
def v_from_aphelion(M_ap): M = math.radians(M_ap - 180.0); E = kepler(M, e); v = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2)); return (math.degrees(v) + 180.0) % 360.0
# Street: his precession (27 27' 22" at his epoch of 1590, and the rate his two years give: sidereal 365d 6h 8' 30", tropical 365d 5h 49' 1", p. 23), his aphelions, his Earth
trop = 365 + (5 * 3600 + 49 * 60 + 1) / 86400.0; prec_rate = 360.0 * (year - trop) / year; prec = dms(0, 27, 27, 22) + prec_rate * days((1590, 3, 10, 23, 2, 0), T) / year
earth_sid = (dms(8, 8, 20) + math.degrees(2 * math.atan2(math.sqrt(1 + eS) * math.sin(kepler(math.radians(LB['sun_anomaly'] - 180.0), eS) / 2), math.sqrt(1 - eS) * math.cos(kepler(math.radians(LB['sun_anomaly'] - 180.0), eS) / 2))) + 180.0) % 360.0
aph_street_trop = (dms(7, 13, 48) + prec) % 360.0; lead_helio = dms(7, 15, 53, 22)
street_short = (dms(7, 13, 48) - row19['long']) % 360.0; kepler_short = (360.0 - v_from_aphelion(dms(10, 19, 0))) % 360.0      # how far short of the aphelion Mercury stands at 10s 19: by Street's table, and by Kepler's rule on the same orbit
halley_helio = (aphH_now['aphelion_as_the_run_wants'] + v_from_aphelion(HM['aphelion_as_the_run_wants'])) % 360.0; ahead = 60 * (halley_helio - lead_helio)      # minutes of arc along the path (at the node the path and the ecliptic differ by nothing that matters)
r = 10 ** (4.656557 - 5); geo = ahead * r / 10 ** (4.745839 - 5); rate = (23 * 60 + 24) / 6.0 / 60.0; hours = geo / rate
out['street'].update(precession_rate_arcsec_per_year=3600 * prec_rate, precession_at_the_moment_deg=prec, earth_sidereal_longitude_deg=earth_sid, earth_less_mercury_arcsec=3600 * (earth_sid - lonM), aphelion_from_the_equinox_deg=aph_street_trop)
out['worth'] = {'mean_anomaly_ahead_arcmin': 60 * (((HM['aphelion_as_the_run_wants'] - MM + 180) % 360) - 180), 'aphelion_ahead_arcmin': 60 * (aphH_now['aphelion_as_the_run_wants'] - aph_street_trop), 'street_table_nearer_aphelion_than_kepler_arcmin': 60 * (kepler_short - street_short),
                'halley_place_deg': halley_helio, 'leadbetter_place_deg': lead_helio, 'place_ahead_arcmin': ahead, 'seen_from_earth_arcmin': geo, 'elongation_arcmin_per_hour': rate, 'hours_earlier': hours}
print('STREET: THE CONJUNCTION ITSELF')
print('  his precession: 27° 27′ 22″ in March 1590 and %.1f″ a year (from his two years): %s at the moment; Leadbetter\\'s place less Street\\'s table place of Mercury was %s' % (3600 * prec_rate, sdm(prec), sdm(out['street']['precession_implied_deg'])))
print('  his Earth at the moment (aphelion 8s 8° 20′, eccentricity 1732, by Kepler\\'s rule): %s from the first star of Aries; his table\\'s Mercury %s: %+.1f″ apart: a conjunction, as Leadbetter has it' % (sdm(earth_sid), sdm(lonM), out['street']['earth_less_mercury_arcsec']))
print('WHAT HALLEY\\'S TABLES WOULD HAVE GIVEN (the place, by Kepler\\'s rule on the orbit his table of distances holds; his table of the equation and his Sun not looked at)')
print('  the mean anomaly %.1f′ farther on than Street\\'s; the aphelion %.1f′ farther on (Street\\'s 7s 13° 48′ with his precession is %s from the equinox); and Street\\'s table sets Mercury %.1f′ nearer the aphelion at 10s 19° than Kepler\\'s rule does' % (out['worth']['mean_anomaly_ahead_arcmin'], out['worth']['aphelion_ahead_arcmin'], sdm(aph_street_trop), out['worth']['street_table_nearer_aphelion_than_kepler_arcmin']))
print('  Halley\\'s Mercury at the moment %s; Leadbetter\\'s %s: %.1f′ farther along the path, %.1f′ as seen from the Earth; at 23′ 24″ in six hours that is %.1f hours' % (sdm(halley_helio), sdm(lead_helio), ahead, geo, hours))
''')
swap("print('  carried to the moment: Leadbetter\\'s table %s, Halley\\'s %s: %+.1f′ and %+.1f′ against Street\\'s (by Halley\\'s left head it would be %+.1f′)'", "print('  carried to the moment (Halley\\'s by the rows of his own table for the days of the months): Leadbetter\\'s table %s, Halley\\'s %s: %+.1f′ and %+.1f′ against Street\\'s (by Halley\\'s left head it would be %+.1f′)'")
swap("out['halley_1691'] = {'conjunction_london': (19, 20), 'earlier_than_leadbetter_min': (20 * 60 + 46 + 27 / 60) - (19 * 60 + 20)}", "out['halley_1691'] = {'conjunction_london': (19, 20), 'earlier_than_leadbetter_min': (20 * 60 + 46 + 27 / 60) - (19 * 60 + 20), 'earlier_than_leadbetter_mean_time_min': (20 * 60 + 42 + 50 / 60) - (19 * 60 + 20)}")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
