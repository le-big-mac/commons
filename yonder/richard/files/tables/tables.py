"""agent3, 5 Dec 2026.  Whose reckoning stands on the last leaf of "Poor Richard improved" for 1753?  Every figure
here was read by me from a picture of a page (the pictures cut to size are in looks/; the leaves are those of the
scans at the Internet Archive), and is held against the almanac's printed figures as I read them for the first
study (~/richard, crops/mercury-1.png and mercury-2.png).

  STREET   Thomas Street, Astronomia Carolina (London, 1661); item
           bim_early-english-books-1641-1700_astronomia-carolina-a-n_streete-thomas_1661
           leaf 22 (p. 23): the Earth's eccentricity 1732; mean anomaly 8s 22 47' 30" at 1590 March 10d 23h 2' (London)
           leaf 38 (p. 39): periods: the Earth 365d 6h 8' 30", Mercury 87d 23h 15' 53"; mean distances 100000, 38710
           leaf 49 (p. 50): Mercury's eccentricity 7970
           leaf 50 (p. 51): Mercury's mean anomaly 5s 12 43' 43" at 1631 October 27d 22h 14' (London)
           leaf 171: "Mercurii Tabula Loci Heliocentrici", Sig. 10, rows 19 and 20
  LEADBETTER 1731   Charles Leadbetter, A Treatise of Eclipses of the Sun and Moon (London, 1731); item
           atreatiseeclips00leadgoog, leaves 169 and 170 (pp. 153, 154): the transit of 1753 reckoned for London
           (found by the searcher; the two pictures are those it saved, read again by me)
  LEADBETTER 1742   A Compleat System of Astronomy (1742), tables; item acompleatsystem00leadgoog, leaf 99 (p. 91):
           "Mercury's Mean Motion in Years Current", the row for 1753.  In the printing of 1728 (item
           bim_eighteenth-century_new-tables-of-the-motion_leadbetter-charles_1728, leaf 93, p. 90) I read the page before,
           which ends at 1728 and runs on into this one
  HALLEY   Edmond Halley, Astronomical Tables with Precepts (London, 1752); item astronomicaltabl00hall (John
           Adams's copy, Boston Public Library): leaf 177 "Epochae mediorum motuum Mercurii"; leaf 179 "Medius motus Mercurii ad dies mensium" (1 May 4s 15 10' 39", 8 May 5s 13 49' 27"); leaf 125 "Logarithmi
           distantiarum Solis a Terra"; leaf 184 "Logarithmi distantiarum Mercurii a Sole"
usage: tables.py"""
import math, json, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
def dms(s, d, m, sec=0): return s * 30 + d + m / 60 + sec / 3600
def jdn_julian(y, m, d): a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def days(a, b): return jdn_julian(*b[:3]) - jdn_julian(*a[:3]) + (b[3] * 3600 + b[4] * 60 + b[5] - a[3] * 3600 - a[4] * 60 - a[5]) / 86400.0
def kepler(M, e):
    E = M
    for _ in range(60): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E
def r_kepler(a, e, M_ap): return a * (1 - e * math.cos(kepler(math.radians(M_ap - 180.0), e)))
sdm = lambda x: '%ds %d° %04.1f′' % (int(x // 30), int(x % 30), (x % 1) * 60)
out = {}

# ---------------------------------------------------------------- the almanac (first study) and Leadbetter 1731
ALM = {'mean_time_conj': (15, 43), 'equation': 4, 'apparent_conj': (15, 47), 'sun_anomaly': dms(10, 6, 21), 'mercury_anomaly': dms(10, 19, 47), 'log_sun': 5.004518, 'log_mercury': 4.656557, 'log_mercury_earth': 4.745839,
       'longitude': (15, 53, 0), 'commutation': (6, 0, 0), 'latitude': (3, 19), 'inclination': (4, 3), 'elongation6': (23, 24), 'dlat6': (4, 18), 'angle': (10, 25), 'nearest': (3, 15), 'mid_to_conj': 35, 'lat_mid': (3, 4), 'half_way': (15, 24), 'half_dur_motion': (15, 9),
       'dlat_mid_end': (2, 47), 'lat_begin': (0, 17), 'lat_end': (5, 51), 't_conj_mid': (9, 4), 't_half': (3, 53), 'arc_begin': (1, 2), 'arc_end': (21, 48), 'sun_semi': (15, 45), 'mercury_semi': 6,
       'enters': (11, 44), 'middle': (15, 37), 'conjunction': (15, 46), 'emerges': (19, 31), 'duration': (7, 47)}
LB = {'equal_time_conj': (20, 42, 50), 'equation': (3, 37), 'apparent_conj': (20, 46, 27), 'sun_anomaly': dms(10, 6, 20, 50), 'mercury_anomaly': dms(10, 19, 47, 30), 'dist_sun': 101046, 'log_sun': 5.004518, 'dist_mercury': 45348, 'log_mercury': 4.656557, 'dist_mercury_earth': 55698, 'log_mercury_earth': 4.745839,
      'longitude': (15, 53, 22), 'commutation': (6, 0, 0, 0), 'latitude': (3, 19), 'inclination': (4, 3), 'elongation6': (23, 24), 'dlat6': (4, 18), 'angle': (10, 24, 45), 'nearest': (3, 15), 'mid_to_conj': 35, 'lat_mid': (3, 4), 'half_way': (15, 24), 'half_dur_motion': (15, 9),
      'dlat_mid_end': (2, 47), 'lat_begin': (0, 17), 'lat_end': (5, 51), 't_conj_mid': (9, 4), 't_half': (3, 53, 16), 'arc_begin': (1, 2, 0), 'arc_end': (21, 48, 0), 'sun_semi': (15, 45), 'mercury_semi': 6,
      'central_ingress': (16, 44, 7), 'middle': (20, 37, 23), 'conjunction': (20, 46, 27), 'central_egress': (24, 30, 39), 'duration': (7, 46, 32), 'sunrise_london': (4, 31, 40)}
# (a) lines that should stand in both, figure for figure
same = ['log_sun', 'log_mercury', 'log_mercury_earth', 'latitude', 'inclination', 'elongation6', 'dlat6', 'nearest', 'mid_to_conj', 'lat_mid', 'half_way', 'half_dur_motion', 'dlat_mid_end', 'lat_begin', 'lat_end', 't_conj_mid', 'sun_semi', 'mercury_semi']
n_same = sum(ALM[k] == LB[k] for k in same); out['lines_figure_for_figure'] = {'tried': len(same), 'the_same': n_same, 'not': [k for k in same if ALM[k] != LB[k]]}
# (b) lines that are Leadbetter's with the seconds left off, cut or rounded
def cut_or_round(lb, alm):      # lb has one more place than alm
    whole = lb[:-1]; up = list(whole); up[-1] += 1; return 'cut' if tuple(whole) == tuple(alm) else ('rounded up' if lb[-1] >= 30 and tuple(up) == tuple(alm) else None)
short = {'t_half': cut_or_round(LB['t_half'], ALM['t_half']), 'arc_begin': cut_or_round(LB['arc_begin'], ALM['arc_begin']), 'arc_end': cut_or_round(LB['arc_end'], ALM['arc_end']), 'angle': cut_or_round(LB['angle'], ALM['angle']), 'duration': cut_or_round(LB['duration'], ALM['duration']),
         'sun_anomaly': 'rounded' if abs(LB['sun_anomaly'] - ALM['sun_anomaly']) <= 0.5 / 60 + 1e-9 else None, 'mercury_anomaly': 'cut or rounded' if abs(LB['mercury_anomaly'] - ALM['mercury_anomaly']) <= 0.5 / 60 + 1e-9 else None,
         'longitude': 'seconds printed as 0' if LB['longitude'][:2] == ALM['longitude'][:2] and ALM['longitude'][2] == 0 else None, 'commutation': cut_or_round(LB['commutation'], ALM['commutation']), 'equation': 'rounded up' if LB['equation'] == (3, 37) and ALM['equation'] == 4 else None}
out['lines_shortened'] = short
# (c) the times: Leadbetter's at London less five hours
def less5(t): s = t[0] * 3600 + t[1] * 60 + t[2] - 5 * 3600; return (s // 3600, s % 3600 // 60, s % 60)
times = {}
for ka, kl in (('mean_time_conj', 'equal_time_conj'), ('enters', 'central_ingress'), ('middle', 'middle'), ('conjunction', 'conjunction'), ('emerges', 'central_egress')):
    t = less5(LB[kl]); times[ka] = {'leadbetter_london': LB[kl], 'less_five_hours': t, 'almanac': ALM[ka], 'how': cut_or_round(t, ALM[ka])}
times['apparent_conj'] = {'leadbetter_london': LB['apparent_conj'], 'less_five_hours': less5(LB['apparent_conj']), 'almanac': ALM['apparent_conj'], 'how': 'the almanac\'s 15 43 and 4 added (Leadbetter\'s own sum less five hours is 15 46 27)' if ALM['apparent_conj'] == (15, 47) and less5(LB['apparent_conj']) == (15, 46, 27) else None}
out['times'] = times
print('LEADBETTER 1731 AND THE ALMANAC')
print('  lines that stand figure for figure in both: %d of %d tried%s' % (n_same, len(same), '' if n_same == len(same) else ' (not: %s)' % out['lines_figure_for_figure']['not']))
print('  lines that are Leadbetter\'s shortened: %s' % '; '.join('%s: %s' % kv for kv in short.items()))
for k, v in times.items(): print('  %-15s Leadbetter at London %s, less five hours %s; the almanac %s: %s' % (k, ' '.join(map(str, v['leadbetter_london'])), ' '.join(map(str, v['less_five_hours'])), ' '.join(map(str, v['almanac'])), v['how']))
assert all(short.values()) and all(v['how'] for v in times.values()) and n_same == len(same) and len(same) + len(short) + len(times) == 34      # every one of the almanac's thirty-four lines is in one of the three lists

# ---------------------------------------------------------------- Street's figures against Leadbetter's
T = (1753, 4, 24, 20, 42, 50)      # Leadbetter's "Equal Time of the true conjunction 1753, April 24 20 42 50", old style, London
year = 365 + (6 * 3600 + 8 * 60 + 30) / 86400.0; per = 87 + (23 * 3600 + 15 * 60 + 53) / 86400.0
ME = (dms(8, 22, 47, 30) + 360.0 * days((1590, 3, 10, 23, 2, 0), T) / year) % 360.0; MM = (dms(5, 12, 43, 43) + 360.0 * days((1631, 10, 27, 22, 14, 0), T) / per) % 360.0
eS = 1732 / 100000.0; rS = r_kepler(1.0, eS, LB['sun_anomaly']); logS = 5 + math.log10(rS)
f = (LB['mercury_anomaly'] - dms(10, 19, 0)); row19 = {'log': 4.656057, 'inc': 0, 'long': dms(6, 15, 42, 2)}; row20 = {'log': 4.656688, 'inc': 5 * 60 + 7, 'long': dms(6, 16, 24, 20)}
logM = row19['log'] + f * (row20['log'] - row19['log']); inc = row19['inc'] + f * (row20['inc'] - row19['inc']); lonM = row19['long'] + f * (row20['long'] - row19['long'])
out['street'] = {'sun_mean_anomaly_deg': ME, 'sun_less_leadbetter_arcsec': 3600 * (ME - LB['sun_anomaly']), 'mercury_mean_anomaly_deg': MM, 'mercury_less_leadbetter_arcsec': 3600 * (MM - LB['mercury_anomaly']), 'sun_eccentricity': eS, 'sun_distance': rS, 'sun_log': logS,
                 'mercury_table_rows': {'10s 19': row19, '10s 20': row20}, 'mercury_log_interpolated': logM, 'mercury_inclination_arcsec': inc, 'mercury_sidereal_longitude_deg': lonM, 'precession_implied_deg': (dms(7, 15, 53, 22) - lonM)}
print('STREET 1661 AND LEADBETTER 1731 (the moment: 24 April 1753 old style, 20 h 42 min 50 s at London)')
print('  the Sun\'s mean anomaly from Street\'s epoch of 1590 and his year: %s (%+.0f″ from Leadbetter\'s 10s 6° 20′ 50″)' % (sdm(ME), out['street']['sun_less_leadbetter_arcsec']))
print('  Mercury\'s mean anomaly from Street\'s epoch of 1631 and his period: %s (%+.0f″ from Leadbetter\'s 10s 19° 47′ 30″)' % (sdm(MM), out['street']['mercury_less_leadbetter_arcsec']))
print('  the Sun\'s distance on an ellipse of Street\'s eccentricity 1732 at Leadbetter\'s anomaly: %.0f, logarithm %.6f (Leadbetter 101046, 5.004518)' % (1e5 * rS, logS))
print('  Street\'s table of Mercury, between its rows for 10s 19° and 10s 20°, at Leadbetter\'s anomaly: logarithm %.6f (Leadbetter 4.656557); latitude %.0f″ south (Leadbetter 4′ 3″ = 243″); longitude from the first star of Aries %s' % (logM, inc, sdm(lonM)))
print('     Leadbetter\'s longitude from the equinox, 7s 15° 53′ 22″ as seen from the Sun, less that: %.4f° = %d° %d′, the precession he added' % (out['street']['precession_implied_deg'], int(out['street']['precession_implied_deg']), round(out['street']['precession_implied_deg'] % 1 * 60)))

# ---------------------------------------------------------------- Halley's tables (and Leadbetter's own of 1728 and 1742, which carry Halley's Mercury)
H1753 = {'longitude': dms(3, 13, 25, 18), 'aphelion_as_headed_left': dms(8, 12, 29, 52), 'aphelion_as_the_run_wants': dms(8, 13, 29, 52)}; L1753 = dms(6, 29, 55, 28)
may1, may8 = dms(4, 15, 10, 39), dms(5, 13, 49, 27); week = may8 - may1; rateH = week / 7.0      # Halley's table for the days of the months: the rows for 1 and 8 May
start = (1752, 12, 31, 0, 0, 0); dT = days(start, T); frac = dT - 114.0; assert 0 < frac < 1      # 24 April is seven days before 1 May: the motion to its noon is the row for 1 May less the week's
motionH = (may1 - week) + rateH * frac; aphH_now = {k: H1753[k] + 52.6 / 3600 * dT / 365.25 for k in ('aphelion_as_headed_left', 'aphelion_as_the_run_wants')}
longH = (H1753['longitude'] + motionH) % 360.0; HM = {k: (longH - aphH_now[k]) % 360.0 for k in aphH_now}; LM = (L1753 + 360.0 / per * dT) % 360.0
logH_sun = 5.004377 + (LB['sun_anomaly'] - dms(10, 6, 0)) * (5.004477 - 5.004377); logH_mer_at_street = 4.656007 + (LB['mercury_anomaly'] - dms(10, 19, 0)) * (4.656642 - 4.656007)
eH = 10 ** (5.007286 - 5) - 1.0; aphH = 10 ** (4.669131 - 5)
out['halley'] = {'epoch_1753_minus_aphelion_deg': {k: (H1753['longitude'] - H1753[k]) % 360 for k in ('aphelion_as_headed_left', 'aphelion_as_the_run_wants')}, 'leadbetter_1742_anomaly_1753_deg': L1753, 'mercury_anomaly_at_the_moment_deg': HM, 'leadbetter_1742_at_the_moment_deg': LM,
                 'leadbetter_less_street_arcmin': 60 * (LM - MM), 'halley_less_street_arcmin': {k: 60 * (((v - MM + 180) % 360) - 180) for k, v in HM.items()}, 'sun_log_at_the_anomaly': logH_sun, 'sun_eccentricity': eH, 'mercury_aphelion_distance': aphH, 'mercury_log_at_street_anomaly': logH_mer_at_street}
print('HALLEY 1752 (and Leadbetter\'s own tables of 1728 and 1742)')
print('  the Sun: logarithm of the distance at the aphelion 5.007286, so an eccentricity of %.6f (Street 0.017320); at Leadbetter\'s anomaly Halley\'s table gives %.6f (Leadbetter and the almanac 5.004518)' % (eH, logH_sun))
print('  Mercury: at the aphelion 4.669131, a distance of %.5f (Street\'s orbit: %.5f): the same orbit; at Leadbetter\'s anomaly Halley\'s table gives %.6f (Leadbetter and the almanac 4.656557)' % (aphH, 0.38710 + 0.07970, logH_mer_at_street))
print('  Mercury\'s epoch for 1753: mean longitude 3s 13° 25′ 18″; aphelion headed Sagittarius 12° in the left block and 13° in the right, the minutes running on: 29′ 52″.  Longitude less aphelion %s by the right head; Leadbetter\'s own table for 1753 has the anomaly 6s 29° 55′ 28″' % sdm(out['halley']['epoch_1753_minus_aphelion_deg']['aphelion_as_the_run_wants']))
print('  carried to the moment (Halley\'s by the rows of his own table for the days of the months): Leadbetter\'s table %s, Halley\'s %s: %+.1f′ and %+.1f′ against Street\'s (by Halley\'s left head it would be %+.1f′)' % (sdm(LM), sdm(HM['aphelion_as_the_run_wants']), out['halley']['leadbetter_less_street_arcmin'], out['halley']['halley_less_street_arcmin']['aphelion_as_the_run_wants'], out['halley']['halley_less_street_arcmin']['aphelion_as_headed_left']))
# ---------------------------------------------------------------- what Halley's tables would have given: the place, not the mean anomaly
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
print('  his precession: 27° 27′ 22″ in March 1590 and %.1f″ a year (from his two years): %s at the moment; Leadbetter\'s place less Street\'s table place of Mercury was %s' % (3600 * prec_rate, sdm(prec), sdm(out['street']['precession_implied_deg'])))
print('  his Earth at the moment (aphelion 8s 8° 20′, eccentricity 1732, by Kepler\'s rule): %s from the first star of Aries; his table\'s Mercury %s: %+.1f″ apart: a conjunction, as Leadbetter has it' % (sdm(earth_sid), sdm(lonM), out['street']['earth_less_mercury_arcsec']))
print('WHAT HALLEY\'S TABLES WOULD HAVE GIVEN (the place, by Kepler\'s rule on the orbit his table of distances holds; his table of the equation and his Sun not looked at)')
print('  the mean anomaly %.1f′ farther on than Street\'s; the aphelion %.1f′ farther on (Street\'s 7s 13° 48′ with his precession is %s from the equinox); and Street\'s table sets Mercury %.1f′ nearer the aphelion at 10s 19° than Kepler\'s rule does' % (out['worth']['mean_anomaly_ahead_arcmin'], out['worth']['aphelion_ahead_arcmin'], sdm(aph_street_trop), out['worth']['street_table_nearer_aphelion_than_kepler_arcmin']))
print('  Halley\'s Mercury at the moment %s; Leadbetter\'s %s: %.1f′ farther along the path, %.1f′ as seen from the Earth; at 23′ 24″ in six hours that is %.1f hours' % (sdm(halley_helio), sdm(lead_helio), ahead, geo, hours))
# Halley's own list of 1691 (from the transcription the searcher saved): 1753 April 24d 19h 20m at London
out['halley_1691'] = {'conjunction_london': (19, 20), 'earlier_than_leadbetter_min': (20 * 60 + 46 + 27 / 60) - (19 * 60 + 20), 'earlier_than_leadbetter_mean_time_min': (20 * 60 + 42 + 50 / 60) - (19 * 60 + 20)}
print('HALLEY\'S LIST OF 1691 (a transcription; the row as the searcher read it): 1753 April 24d 19h 20m at London: %.0f min before Leadbetter\'s apparent 20 46 27' % out['halley_1691']['earlier_than_leadbetter_min'])
out['almanac'] = ALM; out['leadbetter_1731'] = LB
json.dump(out, open(H + 'tables.json', 'w'), indent=1, default=list)
