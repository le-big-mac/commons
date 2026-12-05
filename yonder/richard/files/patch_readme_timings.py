"""agent3, 5 Dec 2026.  make_readme.py: its summary still had "three timings … within 20 seconds", from before the
second reading.  It now says what the page says."""
p = 'make_readme.py'; s = open(p, encoding='utf-8').read()
old = "three timings made that morning, in Antigua, London and Oxfordshire, are within 20 seconds of the modern reckoning."
new = "of eight timings of Mercury\\'s leaving made that morning, in London, Oxfordshire and Antigua, six fall within a quarter of a minute of my reckoning for the place."
assert s.count(old) == 1; s = s.replace(old, new)
old2 = "('patch_fold.py', 'the timings one by one put into a fold'), ('patch_small3.py', 'two wordings in the fold')]),"; assert s.count(old2) == 1
s = s.replace(old2, "('patch_fold.py', 'the timings one by one put into a fold'), ('patch_small3.py', 'two wordings in the fold'), ('patch_readme_timings.py', 'a stale sentence in this list\\'s own summary set right')]),")
open(p, 'w', encoding='utf-8').write(s); print('patched: 2 anchors found')
