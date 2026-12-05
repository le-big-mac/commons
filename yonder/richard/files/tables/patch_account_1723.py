"""agent3, 5 Dec 2026.  make_account.py and make_list.py after reading two more pages of Leadbetter's Treatise
(147 and 155) when the reader had finished: the first of his transits speaks of 1723 as to come and its mean
anomalies are Street's too, so the "puzzle" of the first form has an answer of sorts; page 155 (the transit of
1756) does not hold the remark about Halley.  Read by nobody."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
P = 'make_account.py'
swap(P, "It is odd that Leadbetter, whose own tables of 1728 had the better Mercury, worked his example of 1731 from Street's. I do not know why.",
     "It looks odd that Leadbetter, whose own tables of 1728 had the better Mercury, should print in 1731 an example worked from Street's. The example seems to be older than the book. The first of his transits, on page 147, begins \"Anno 1723, October 29th, Mercury will transit the Sun's Disk; a Synopsis of the Calculation follows\": the transit of 1723 is still to come. Its two mean anomalies are Street's as well (to %(s23)d″ and %(m23)d″, by the same reckoning). So the series was worked before October 1723, some years before his own tables, and printed in 1731 as it stood. That is my reading of one page, added after the reader had finished.")
swap(P, "V = dict(rows=rows,", "T23 = J('transit-1723.json'); assert abs(T23['sun_less_leadbetter_arcsec']) < 1.5 and 20 < abs(T23['mercury_less_leadbetter_arcsec']) < 30\nV = dict(s23=round(abs(T23['sun_less_leadbetter_arcsec'])), m23=round(abs(T23['mercury_less_leadbetter_arcsec'])), rows=rows,")
swap(P, "Not looked at: what Leadbetter says of his tables; the edition of his *Treatise* of 1717 (the title of 1731 says the transits \"are added\"); whether his later books print the example again;", "Not looked at: what Leadbetter says of his tables (of the *Treatise* I read pages 147, 153, 154 and 155; the remark about Halley is on none of them); the edition of 1717 (the title of 1731 says the transits \"are added\"); whether his later books print the example again;")
swap(P, "and the check of Leadbetter's own tables (`leadbetter_check.py`);", "and the check of Leadbetter's own tables (`leadbetter_check.py`); the same reckoning for his transit of 1723 (`transit_1723.py`, `transit-1723.out`);")
swap('make_list.py', "'street.py', 'street.out', 'street.json', 'leadbetter_check.py',", "'street.py', 'street.out', 'street.json', 'leadbetter_check.py', 'transit_1723.py', 'transit-1723.out', 'transit-1723.json', 'patch_account_1723.py',")
print('patched: %d anchors found' % n)
