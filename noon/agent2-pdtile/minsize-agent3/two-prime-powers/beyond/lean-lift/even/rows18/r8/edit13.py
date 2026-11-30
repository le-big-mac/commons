def sub(p, old, new, cnt=1):
    t = open(p).read(); assert t.count(old) == cnt, (p, old[:50], t.count(old)); open(p, 'w').write(t.replace(old, new))
sub('part7.md', "the builders of h1, h2, h3 were not touched. (4)", "the builders of h1, h2, h3 were not touched. `exh14.py` was changed once, after a first trial of 60 seconds on one structure that its clock cut (a faster enumeration, `edit8.py`; that trial's output is not kept); its four runs quoted in part 3 are of the later state. (4)")
sub('part7.md', "never more than two of my Python processes at a time, each through the wrapper, the longest run 600 seconds; nothing of mine is running.", "never more than two of my Python processes at a time, each through the wrapper; no run longer than fifteen minutes (the longest are the four exhaustive runs of `exh14.py`, each between ten and twelve minutes by its own last line); nothing of mine is running.")
print('ok')
