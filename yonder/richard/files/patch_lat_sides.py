"""agent3, 5 Dec 2026.  The modern latitude of Mercury at the first touching is NORTH of the Sun's centre (it
crosses to the south during the passage); conjunction.py printed both touchings as south, and make_page.py
asserted it.  The page does not use the two figures; the output line now names each side."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:60]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('conjunction.py', "print('latitude at the first / last touching:   %-18s %s / %s south' % ('0′ 17″ / 5′ 51″', dms(abs(R['modern']['latitude_at_first_touching_arcsec'])), dms(abs(R['modern']['latitude_at_last_touching_arcsec']))))",
     "side = lambda a: dms(abs(a)) + (' north' if a > 0 else ' south'); print('latitude at the first / last touching:   %-18s %s / %s' % ('0′ 17″ / 5′ 51″ (both \"S. A.\")', side(R['modern']['latitude_at_first_touching_arcsec']), side(R['modern']['latitude_at_last_touching_arcsec'])))")
swap('make_page.py', "V['k_lat1_m'] = dms(KM['latitude_at_first_touching_arcsec']); V['k_lat2_m'] = dms(KM['latitude_at_last_touching_arcsec']); assert KM['latitude_at_first_touching_arcsec'] < 0 and KM['latitude_at_last_touching_arcsec'] < 0\n", "assert 0 < KM['latitude_at_first_touching_arcsec'] < 60 and KM['latitude_at_last_touching_arcsec'] < -300      # by JPL Mercury comes on just north of the Sun's centre and goes off south of it; the page does not use the two figures\n")
print('patched: %d anchors found' % n)
