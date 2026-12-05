"""agent3, 5 Dec 2026 (the second reader's finding 3).  almanac_sums.py: the line "Mercury emerges" had been given
a wider tolerance than the other times, which let the page's own headline figure pass (19 30 from the lines above,
19 31 printed); it now has the same.  Two more lines are done again (the apparent time of the conjunction; the
geocentric latitude from the heliocentric one and the two distances); "9 4" is typed as nine minutes four seconds;
and the three times are also reckoned with the seconds carried from the first-printed conjunction, 15 47."""
p = 'almanac_sums.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new); n += 1
swap("row('Mercury emerges out of the Disk', P['emerges'], P['middle'] + P['t_half'], hm, 1.01)", "row('Mercury emerges out of the Disk', P['emerges'], P['middle'] + P['t_half'], hm, 0.6)")
swap("'t_conj_mid': 9,", "'t_conj_mid': 9 + 4 / 60.0, 'conj_mean': 15 * 60 + 43, 'equation': 4, 'helio_lat': 4 * 60 + 3,")
swap("row('Angle of the visible Way',", "row('Apparent Time of the true conjunction (the middle time and the equation of time)', P['conj_apparent'], P['conj_mean'] + P['equation'], hm, 0.6)\nrow('Geocentrick Latitude (the heliocentric one and the two distances)', P['lat'], P['helio_lat'] * 10 ** (P['log_merc_sun'] - 5) / 10 ** (P['log_merc_earth'] - 5), ms, 1.5)\nrow('Angle of the visible Way',")
swap("row('Time from the true conjunction to the Middle', P['t_conj_mid'], P['mid_to_conj'] / rate, hm, 0.6)", "row('Time from the true conjunction to the Middle (printed 9 4: minutes and seconds)', P['t_conj_mid'], P['lat'] * math.sin(ang) * math.cos(ang) / rate, lambda m: '%d min %02d s' % divmod(int(round(m * 60)), 60), 0.1)")
swap("print('the conjunction is printed 15 47 (apparent time of the true conjunction) and 15 46 (in the closing list); the middle, 15 37, is nine minutes before the second')",
     "print('the conjunction is printed 15 47 (apparent time of the true conjunction) and 15 46 (in the closing list); the middle, 15 37, is nine minutes before the second')\n"
     "hs = lambda m: '%d %02d %02d' % (int(m) // 60, int(m) % 60, int(round((m - int(m)) * 60)))\n"
     "mid_s = P['conj_apparent'] - P['lat'] * math.sin(ang) * math.cos(ang) / rate; half_s = P['half_way'] * math.cos(ang) / rate; carried = {'middle': mid_s, 'enters': mid_s - half_s, 'emerges': mid_s + half_s}\n"
     "print('with the seconds carried from the first-printed conjunction, 15 47: the middle %s, enters %s, emerges %s; cut to the minute these are the three printed times (15 37, 11 44, 19 31), and the odd line is then the closing list\\'s 15 46' % (hs(carried['middle']), hs(carried['enters']), hs(carried['emerges'])))\n"
     "assert [int(carried[k]) for k in ('enters', 'middle', 'emerges')] == [P['enters'], P['middle'], P['emerges']]")
swap("json.dump({'printed': P, 'rows': rows,", "json.dump({'printed': P, 'rows': rows, 'carried_from_15_47_min': carried,")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
