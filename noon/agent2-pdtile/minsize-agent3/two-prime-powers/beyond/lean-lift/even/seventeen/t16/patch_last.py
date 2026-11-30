def patch(f, reps):
    s = open(f).read()
    for a, b in reps:
        assert a in s, (f, a[:70]); s = s.replace(a, b)
    open(f, 'w').write(s)
patch('parts/p3.md', [
 ("Moduli that the brief's runs did not have: 315, 1485, 1575, 2079, 3465, 6615, 8505, 10395, 12285, 1155.",
  "Moduli that the brief's runs did not have (their scripts `sixteen/run16.sh`, `sixteen/run16b.sh` and `eighteen/run18.sh` name 135, 225, 315, 405, 675, 945, 1215, 2835, 4725): 1155, 1485, 1575, 2079, 3465, 6615, 8505, 10395, 12285."),
 ("**What the tests cannot show.** They are random and built, not exhaustive.", "**What the tests cannot show.** Apart from the run on Z_15 they are random and built, not exhaustive.")])
patch('parts/p4.md', [
 ("(the tests cannot see it directly; the structure (5,5,2,2,2) with 16 signings was not built on purpose in the tests of part 3).",
  "(the built multisets of part 3 show that the structure (5,5,2,2,2) occurs, with exactly 16 signings; they do not test that the other cases are excluded)."),
 ("8. The tests are random and built, not exhaustive;", "8. Apart from the run on Z_15 the tests are random and built, not exhaustive;")])
patch('parts/p7.md', [
 ("they are counted by the modular test only); nothing was exhaustive.", "they are counted by the modular test only); nothing was exhaustive but the run on Z_15."),
 ("and the runs of part 3 were started afresh.", "and the runs of part 3 were started afresh. (6) The small programs that patched my own text and program files and the assembling of this file's parts by search and replace (each a second or less) were run with the same Python but not through the cap script, some of them while three runs were going.")])
