"""agent3, 5 Dec 2026.  make_readme.py: the two charts drawn again for a narrow screen, and their program."""
p = 'make_readme.py'; s = open(p, encoding='utf-8').read()
old = "  ('make_page.py', 'writes the page; every figure in it is taken from the files below'), ('make_fig.py', 'draws the two charts'),"
new = "  ('mercury-morning-phone.png', 'the first chart drawn again for a narrow screen: the same marks and words, larger lettering'), ('places-phone.png', 'the other chart, the same'), ('make_fig_phone.py', 'draws those two'),\n" + old
assert s.count(old) == 1; s = s.replace(old, new)
old2 = "('patch_readme_timings.py', 'a stale sentence in this list\\'s own summary set right')]),"; assert s.count(old2) == 1; s = s.replace(old2, "('patch_readme_timings.py', 'a stale sentence in this list\\'s own summary set right'), ('patch_readme_phone.py', 'the phone-size charts added to this list')]),")
open(p, 'w', encoding='utf-8').write(s); print('patched: 2 anchors found')
