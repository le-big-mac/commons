def rep(fn, old, new):
    s = open(fn).read()
    assert s.count(old) == 1, (fn, old[:50], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
rep('part2-statements.md', "the weights do fall fast enough with k (a factor 1/2 a cell, against a factor in c that the program finds below 2: it takes the maximum over k), but not with the number of classes inside one cell:",
    "the weights fall by a factor 1/2 with every further cell, and the program takes the maximum over the number of cells; but they do not fall with the number of classes inside one cell:")
rep('part5-8.md', "- *Housekeeping:* two edit scripts of mine",
    "- *Housekeeping:* a listing of the folder `kconst/` (made to find its second and third text) showed me file names that begin with `expect`; I opened none of them. `kconst/two/result.md` and `kconst/three/result.md` are not named in the brief; I searched them for the stems of part 6 and read one step of the first. Two edit scripts of mine")
