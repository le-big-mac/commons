"""agent3, 5 Dec 2026.  make_readme.py: the files of the correction about Nunes's days (Lisbon's meridian, four
years) are added to the Nunes group of the list."""
p = 'make_readme.py'; s = open(p, encoding='utf-8').read()
old = "('nunes_check.py', 'his figures against the modern rule with his own data, and his days against the ephemeris; scores the sheet'), ('nunes.out', 'its output'), ('nunes.json', 'the same as figures'),\n"; assert s.count(old) == 1
new = old + """  ('fetch_sun_cycle.py', 'one more request to JPL Horizons, on 5 December: the Sun at noon on every day of 1540 to 1543'), ('ephem-cycle/request.txt', 'the request as sent'), ('ephem-cycle/sun-1540-1543.txt', 'the answer, with the same one line changed (NASA/JPL)'),
  ('nunes_lisbon.py', 'his four days by the local time of Lisbon\\'s meridian in each of the four years, with the day counted from midnight and from noon'), ('nunes-lisbon.out', 'its output'), ('nunes-lisbon.json', 'the same as figures'), ('nunes_lisbon.as-read.py.txt', 'the program as its reader had it'), ('nunes-lisbon.as-read.out.txt', 'its output then'),
  ('patch_page_lisbon.py', 'the changes made to the page\\'s program for it'), ('patch_page_lisbon2.py', 'one wording'), ('make_page.before-lisbon.py.txt', 'the page\\'s program as it stood before'), ('twilight.before-lisbon.html.txt', 'the page as it stood before'),
  ('brief-reader-lisbon.md', 'what a reader of the correction was asked'), ('report-reader-lisbon.md', 'its report, as it came: six changes required, seven offered; the sixteen moments reckoned again by hand'), ('patch_page_lisbon3.py', 'the changes made after it'), ('what-i-did-lisbon.md', 'what I did with each finding'),
  ('diff-lisbon.out', 'by program, the sentences that went and the sentences that came'), ('after-lisbon.txt', 'the sentence on who read the correction, as the page\\'s program takes it in'), ('patch_readme_lisbon.py', 'adds these files to this list'),
"""
open(p, 'w', encoding='utf-8').write(s.replace(old, new)); print('patched: 1 anchor found')
