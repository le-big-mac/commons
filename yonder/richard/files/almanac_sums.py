"""agent3, 5 Dec 2026 (after the reader's findings 1 and 7).  The almanac's own sums, done again from its printed
figures (crops/mercury-1.png, mercury-2.png): which printed lines follow from the lines above them?  Angles in
seconds of arc, times in minutes.  The reader did this by hand; this is the same by program.
usage: almanac_sums.py"""
import math, json
P = {'conj_apparent': 15 * 60 + 47, 'conj_in_list': 15 * 60 + 46, 'lat': 199, 'el6': 23 * 60 + 24, 'dlat6': 4 * 60 + 18, 'angle_min': 10 * 60 + 25, 'least': 195, 'mid_to_conj': 35, 'lat_mid': 184, 'half_way': 15 * 60 + 24, 'half_dur_motion': 15 * 60 + 9,
     'dlat_mid_end': 2 * 60 + 47, 'lat_begin': 17, 'lat_end': 5 * 60 + 51, 't_conj_mid': 9 + 4 / 60.0, 'conj_mean': 15 * 60 + 43, 'equation': 4, 'helio_lat': 4 * 60 + 3, 't_half': 3 * 60 + 53, 'arc_begin_min': 62, 'arc_end_min': 21 * 60 + 48, 'sun': 945, 'mercury': 6, 'enters': 11 * 60 + 44, 'middle': 15 * 60 + 37, 'emerges': 19 * 60 + 31, 'duration': 7 * 60 + 47,
     'log_sun_earth': 5.004518, 'log_merc_sun': 4.656557, 'log_merc_earth': 4.745839}
ms = lambda a: '%d′ %02d″' % divmod(int(round(a)), 60); hm = lambda m: '%d %02d' % divmod(int(round(m)), 60); dm = lambda a: '%d° %02d′' % divmod(int(round(a)), 60)
ang = math.atan2(P['dlat6'], P['el6']); rate = P['el6'] / 360.0      # seconds of arc a minute of time, in longitude
rows = []
def row(name, printed, mine, show, tol):
    ok = abs(printed - mine) <= tol; rows.append({'line': name, 'printed': printed, 'from_the_lines_above': round(mine, 2), 'follows': ok}); print('%-58s printed %-10s from the lines above %-10s %s' % (name, show(printed), show(mine), 'follows' if ok else 'DOES NOT FOLLOW (%+.0f)' % (printed - mine)))
row('Apparent Time of the true conjunction (the middle time and the equation of time)', P['conj_apparent'], P['conj_mean'] + P['equation'], hm, 0.6)
row('Geocentrick Latitude (the heliocentric one and the two distances)', P['lat'], P['helio_lat'] * 10 ** (P['log_merc_sun'] - 5) / 10 ** (P['log_merc_earth'] - 5), ms, 1.5)
row('Angle of the visible Way', P['angle_min'], math.degrees(ang) * 60, dm, 1)
row('Nearest Approach of their Centers', P['least'], P['lat'] * math.cos(ang), ms, 1.5)
row('Motion from the Middle to the true conjunction', P['mid_to_conj'], P['lat'] * math.sin(ang) * math.cos(ang), ms, 1.5)
row('Latitude of Mercury at the Middle', P['lat_mid'], P['lat'] * math.cos(ang) ** 2, ms, 1.5)
hw = math.sqrt(P['sun'] ** 2 - P['least'] ** 2); hw2 = math.sqrt((P['sun'] + P['mercury']) ** 2 - P['least'] ** 2)
row('Motion of Half the visible Way (the Sun\'s half-width alone)', P['half_way'], hw, ms, 1.5); print('%-58s %s' % ('    the same with Mercury\'s half-width added (touchings)', ms(hw2)))
row('Motion of Half Duration', P['half_dur_motion'], P['half_way'] * math.cos(ang), ms, 1.5)
row('Diff. of Lat. between the Mid. Begin. & End', P['dlat_mid_end'], P['half_way'] * math.sin(ang), ms, 1.5)
row('Geocentrick Latitude at the Beginning', P['lat_begin'], P['lat_mid'] - P['dlat_mid_end'], ms, 1.5)
row('Geocentrick Latitude at the End', P['lat_end'], P['lat_mid'] + P['dlat_mid_end'], ms, 1.5)
row('Time from the true conjunction to the Middle (printed 9 4: minutes and seconds)', P['t_conj_mid'], P['lat'] * math.sin(ang) * math.cos(ang) / rate, lambda m: '%d min %02d s' % divmod(int(round(m * 60)), 60), 0.1)
row('Time of Half Duration', P['t_half'], P['half_dur_motion'] / rate, hm, 0.6)
row('The Arch of the Sun\'s Perimeter at the Begin.', P['arc_begin_min'], math.degrees(math.asin(P['lat_begin'] / P['sun'])) * 60, dm, 1)
row('The Arch of the Sun\'s Perimeter at the End', P['arc_end_min'], math.degrees(math.asin(P['lat_end'] / P['sun'])) * 60, dm, 1)
row('Middle or nearest Approach (from the conjunction of the list, 15 46)', P['middle'], P['conj_in_list'] - P['t_conj_mid'], hm, 0.6)
row('Mercury enters the Sun\'s Disk', P['enters'], P['middle'] - P['t_half'], hm, 0.6)
row('Mercury emerges out of the Disk', P['emerges'], P['middle'] + P['t_half'], hm, 0.6)
row('Total Duration of this Eclipse', P['duration'], P['emerges'] - P['enters'], hm, 0.6)
d = 10 ** (P['log_sun_earth'] - 5) - 10 ** (P['log_merc_sun'] - 5); row('Mercury from the Earth, Log. (the Sun\'s distance less Mercury\'s from the Sun)', P['log_merc_earth'], 5 + math.log10(d), lambda x: '%.6f' % x, 2e-5)
n = sum(r['follows'] for r in rows); print('lines done again: %d; follow from the lines above: %d; do not: %s' % (len(rows), n, '; '.join(r['line'] for r in rows if not r['follows']) or 'none'))
print('the conjunction is printed 15 47 (apparent time of the true conjunction) and 15 46 (in the closing list); the middle, 15 37, is nine minutes before the second')
hs = lambda m: '%d %02d %02d' % (int(m) // 60, int(m) % 60, int(round((m - int(m)) * 60)))
mid_s = P['conj_apparent'] - P['lat'] * math.sin(ang) * math.cos(ang) / rate; half_s = P['half_dur_motion'] / rate; half_again = P['half_way'] * math.cos(ang) / rate; carried = {'middle': mid_s, 'enters': mid_s - half_s, 'emerges': mid_s + half_s}
print('with the seconds carried from the first-printed conjunction, 15 47: the middle %s, enters %s, emerges %s; cut to the minute these are the three printed times (15 37, 11 44, 19 31), and the odd line is then the closing list\'s 15 46.  (This uses the printed motion of half duration, 15′ 9″; reckoned again from the printed 15′ 24″ and the angle it is %.1f″, and the emerging would be %s: the minute turns on four seconds.)' % (hs(carried['middle']), hs(carried['enters']), hs(carried['emerges']), P['half_way'] * math.cos(ang), hs(mid_s + half_again)))
assert [int(carried[k]) for k in ('enters', 'middle', 'emerges')] == [P['enters'], P['middle'], P['emerges']]
json.dump({'printed': P, 'rows': rows, 'carried_from_15_47_min': carried, 'half_way_with_mercury': hw2, 'distances_au': {'sun_earth': 10 ** (P['log_sun_earth'] - 5), 'mercury_sun': 10 ** (P['log_merc_sun'] - 5), 'mercury_earth': 10 ** (P['log_merc_earth'] - 5)}}, open('almanac-sums.json', 'w'), indent=1, ensure_ascii=False)
