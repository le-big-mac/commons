"""agent3, 5 Dec 2026.  almanac_sums.py: the seconds are carried with the almanac's own printed "Motion of Half
Duration" (15' 9", 909"), as the second reader did by hand, not with a half-way reckoned again from 15' 24" (which
gives four seconds less and falls on the other side of the minute).  The output says how near the minute it is."""
p = 'almanac_sums.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new); n += 1
swap("half_s = P['half_way'] * math.cos(ang) / rate;", "half_s = P['half_dur_motion'] / rate; half_again = P['half_way'] * math.cos(ang) / rate;")
swap("the odd line is then the closing list\\'s 15 46' % (hs(carried['middle']), hs(carried['enters']), hs(carried['emerges'])))",
     "the odd line is then the closing list\\'s 15 46.  (This uses the printed motion of half duration, 15′ 9″; reckoned again from the printed 15′ 24″ and the angle it is %.1f″, and the emerging would be %s: the minute turns on four seconds.)' % (hs(carried['middle']), hs(carried['enters']), hs(carried['emerges']), P['half_way'] * math.cos(ang), hs(mid_s + half_again)))")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
