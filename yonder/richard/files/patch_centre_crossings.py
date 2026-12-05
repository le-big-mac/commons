"""agent3, 5 Dec 2026.  After the reader's first finding: by its own arithmetic the almanac's "enters" and
"emerges" are the moments at which Mercury's CENTRE crosses the Sun's edge (its half-way of 15' 24" is
sqrt(945^2 - 195^2), from the Sun's half-width alone).  richardsky.transit now also gives those two moments
(the centres apart by the Sun's half-width), and compare.py carries them to Philadelphia and prints them.  The
sealed sheet's figures (first and last touching) are not touched."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:70]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('richardsky.py', "ext = crossings(mins, d, ss + sm); inn = crossings(mins, d, ss - sm)\n", "ext = crossings(mins, d, ss + sm); inn = crossings(mins, d, ss - sm); cen = crossings(mins, d, ss); assert len(cen) == 2 and cen[0][1] == -1 and cen[1][1] == 1\n")
swap('richardsky.py', "'egress_ut_min': ext[1][0], 'duration_min': ext[1][0] - ext[0][0],", "'egress_ut_min': ext[1][0], 'duration_min': ext[1][0] - ext[0][0], 'ingress_centre_ut_min': cen[0][0], 'egress_centre_ut_min': cen[1][0], 'duration_centre_min': cen[1][0] - cen[0][0],")
swap('compare.py', "'modern': dict(TR, ingress_min=loc(TR['ingress_ut_min']), middle_min=loc(TR['middle_ut_min']), egress_min=loc(TR['egress_ut_min']))}", "'modern': dict(TR, ingress_min=loc(TR['ingress_ut_min']), middle_min=loc(TR['middle_ut_min']), egress_min=loc(TR['egress_ut_min']), ingress_centre_min=loc(TR['ingress_centre_ut_min']), egress_centre_min=loc(TR['egress_centre_ut_min']))}")
swap('compare.py', "# sunrise at Philadelphia on 6 May, apparent time:", "print('    Mercury\\'s centre on the Sun\\'s edge (what the almanac\\'s \"enters\" and \"emerges\" are, by its own arithmetic): %s and %s UT | Philadelphia %s and %s | the almanac %s and %s: %+.1f and %+.1f min | between them %s (almanac 7:47: %+.0f min)' % (K.hms(Mo['ingress_centre_ut_min']), K.hms(Mo['egress_centre_ut_min']), K.hms(loc(Mo['ingress_centre_ut_min'])), K.hms(loc(Mo['egress_centre_ut_min'])), hm(A['ingress_min']), hm(A['egress_min']), A['ingress_min'] - loc(Mo['ingress_centre_ut_min']), A['egress_min'] - loc(Mo['egress_centre_ut_min']), hm(Mo['duration_centre_min']), A['duration_min'] - Mo['duration_centre_min']))\n# sunrise at Philadelphia on 6 May, apparent time:")
print('patched: %d anchors found' % n)
