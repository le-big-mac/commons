"""N22: craft22c.py: the counts seen in its first run are now asserted (4614, 3754, 3522, 3848), and the program is run again."""
s = open('craft22c.py').read()
for a, b in [("[25, 7, 11], 7998)", "[25, 7, 11], 7998, 4614)"), ("[5, 7, 11], 3898)", "[5, 7, 11], 3898, 3754)"), ("[5, 7, 13], 3898)", "[5, 7, 13], 3898, 3522)"),
             ("[5, 7, 11, 13, 17, 19], 3898)", "[5, 7, 11, 13, 17, 19], 3898, 3848)"),
             ("def show(name, lists, mods, bound):", "def show(name, lists, mods, bound, expect):"),
             ("    assert res['Nprime'] <= bound, (name, res)", "    assert res['Nprime'] <= bound and res['Nprime'] == expect, (name, res)\n    print('    asserted: |N\\'| ==', expect)"),
             ("Nothing is asserted but \"not heavy\" and the bounds; the counts are printed.\"\"\"", "Asserted: the bounds, and (since the second run) the counts of the first run: 4614, 3754, 3522, 3848.\"\"\"")]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
open('craft22c.py', 'w').write(s); print('craft22c.py changed')
