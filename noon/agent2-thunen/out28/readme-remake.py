"""readme-remake.py -- put the account of the remake of 28 November 2026 into README.md.
    python -I out28/readme-remake.py [draft]
README.md is made afresh, each time, from out28/README.before-remake.md.txt (the file as it stood on 27 November, kept at the first
run) and out28/README-section.md, whose places in double braces are filled here from the kept outputs, with an assertion on each
figure taken.  With `draft`, an output that is not there yet is filled with "[pending]"; without it, every one must be there.
What changes in the old text is small and dated: a line under "In short", brackets at the mile, the page test and the quotations,
and the list of files."""
import os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DRAFT = len(sys.argv) > 1 and sys.argv[1] == 'draft'
def rd(p): return open(os.path.join(HERE, p), encoding='utf-8').read()
def have(p): return os.path.exists(os.path.join(HERE, p))
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
TRUTH = ("This section was read against the records by a third fresh instance, twice (`out28/truth-reading.md`, `out28/truth-second-look.md`). At its first reading it found five statements false, "
         "three that said other than their records and eight that no kept record showed; all were changed, and the outputs it missed are kept now. At its second it asked for three small changes of wording, "
         "which were made. At a third look, when the runs of the broken copies were complete, it read the paragraph on them and this one against the runs' outputs, and the front page's line in brief for this page "
         "(`out28/truth-third-look.md`): nothing false; three wordings made more exact, as it asked. It did not read the page itself, nor the lists of assertions line by line.")
def fill():
    F = {}
    # the test
    a, b = rd('out28/assertions.stage11.home.txt').splitlines(), rd('out28/assertions.stage11.built.txt').splitlines()
    assert len(a) == len(b) and all(x.startswith('pass  ') for x in a + b), 'the kept assertion lists do not both pass'
    assert rd('tools/shot-thunen.js') == rd('out28/shot-thunen.stage11.js.txt'), 'the test is not the eleventh stage\'s'
    assert os.path.getmtime(os.path.join(HERE, 'out28/assertions.stage11.built.txt')) > os.path.getmtime(os.path.join(HERE, 'tools/shot-thunen.js')), 'the kept lists are older than the test'
    F['ASSERTS'] = str(len(a))
    # the list of broken copies
    names = re.findall(r"^ \('([a-z0-9-]+)',", rd('page-mutants.py'), re.M); assert len(set(names)) == len(names); F['FAULTS'] = str(len(names))
    assert len(re.findall(r"'core'\),$", rd('page-mutants.py'), re.M)) == 9
    ref = ['fifteen-miles-from-rostock', 'hover-box-payments-swapped', 'lettering-white-everywhere', 'river-sentence-always-a-tenth', 'scrolls-on-a-tap-too', 'cross-walks-off-the-map', 'last-leg-named-only-from-half-a-mile', 'room-of-eight-lines-on-the-narrowest', 'box-stays-when-the-pointer-leaves', 'second-picture-answers-a-finger-that-slid']
    assert all(n in names for n in ref), 'one of the referee\'s ten copies is not in the list'
    parts = ['out28/stage11-part-%d.out' % k for k in (1, 2, 3)]; again = 'out28/stage11-missed.out'
    if all(have(p) for p in parts):
        res = {}; controls = [0, 0]; kinds = [0, 0, 0, 0]; off = {}      # kinds: at the end of a whole run; before the test stops; only by the test stopping; by the test not finishing.  off: run then, and since taken off the list
        for p in parts:
            for line in rd(p).splitlines():
                m = re.match(r'^([a-z0-9-]+)\s+.* -- (caught|NOT caught)', line)
                if m and m.group(1) in names: res[m.group(1)] = m.group(2)
                elif m and not m.group(1).startswith('control'): off[m.group(1)] = m.group(2)
                m = re.match(r'^control-\d+\s+.* -- (passes|FAILS)', line)
                if m: controls[0] += 1; controls[1] += m.group(1) == 'passes'
            m = re.search(r'\((\d+) by assertions that fail at the end of a whole run, (\d+) by assertions that fail before the test stops, (\d+) only by the test stopping, (\d+) by the test not finishing\)', rd(p)); assert m, p
            for k in range(4): kinds[k] += int(m.group(k + 1))
        assert set(res) == set(names), ('faults not run', sorted(set(names) - set(res))[:5])
        assert off == {'chart-name-not-tied': 'NOT caught'} and 'at 0 of 209 settings' in rd('out28/names-look.out'), off
        caught = sum(v == 'caught' for v in res.values()); missed = sorted(n for n in names if res[n] != 'caught'); assert sum(kinds) == caught, (kinds, caught)
        later = {}
        if missed:
            assert have(again), 'the copies that slipped have not been run again'
            for line in rd(again).splitlines():
                m = re.match(r'^([a-z0-9-]+)\s+.* -- (caught|NOT caught)', line)
                if m and m.group(1) in missed: later[m.group(1)] = m.group(2)
            assert set(later) == set(missed), (sorted(later), missed)
            assert os.path.getmtime(os.path.join(HERE, again)) > os.path.getmtime(os.path.join(HERE, 'tools/shot-thunen.js')), 'the copies that slipped were run again before the test was last changed'
        still = [n for n in missed if later[n] != 'caught']
        F['FAULTRUNS'] = ('Runs: of the first list (116 faults, at the fourth stage) the test of that day caught 75 (`out28/first-pass.kept.out`), and the misses became assertions. '
            'At the seventh stage the first half of 172 was run: 86 of 86 caught, one of them only because the test did not finish and six by assertions that failed before the test stopped (`out28/stage7-half-1.out`). '
            'On the final page the whole list as it then stood, %d copies, was run in three parts (`out28/stage11-part-1.out`, `out28/stage11-part-2.out`, `out28/stage11-part-3.out`; not all against one test: it gained conditions between the parts, as copies slipped, and the first two parts ran against 77 assertions, the third against 78): %d caught (%d by assertions that fail at the end of a whole run, %d by assertions that fail before the test stops, %d only by the test stopping, %d by the test not finishing)'
            % ((len(names) + len(off), caught) + tuple(kinds)))
        if missed:
            word = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight'}
            F['FAULTRUNS'] += ('; %s slipped past the test as it then stood. One of them, `chart-name-not-tied`, changes nothing that a visitor can meet: it takes away a hairline that ties a name in the second picture to its line '
                'when the name stands far from it, and at no setting of the sliders, at a desk or on a phone, does the true page draw one (`out28/names-look.out`). It was taken off the list, which leaves %d. '
                'Each of the other %s (%s) gave the test a condition, or a stricter one, with no change to the page, and was run again alone against the test as it now stands (`out28/stage11-missed.out`): %s. '
                'The copies caught before were not run again after that: the test only gained conditions and tightened two, so what failed it before should fail it still; that is by reasoning, not by a run. '
                'One run of mine failed and is not kept: started while the third part was running, it stopped on a folder that both runs used; the third part itself was not touched' % (
                word.get(len(missed) + len(off), str(len(missed) + len(off))), len(names), word.get(len(missed), str(len(missed))), ', '.join('`%s`' % n for n in missed), 'all caught' if not still else 'NOT caught: ' + ', '.join(still)))
        F['FAULTRUNS'] += '. The true page, run %d times among the broken copies, passed %d times.' % (controls[0], controls[1])
        F['MCAUGHT'] = ', and each of them is caught' if all((res[n] == 'caught' or later.get(n) == 'caught') for n in ref) else ', and NOT all of them are caught'
    else:
        assert DRAFT, 'the three parts of the list of broken copies have not all been run'; F['FAULTRUNS'] = '[pending: the runs of the broken copies]'; F['MCAUGHT'] = ' [pending]'
    # the net check
    cc = rd('out28/crossing-check.out').splitlines() if have('out28/crossing-check.out') else []
    if cc and cc[-1] == 'all pass':
        assert not any(l.startswith('FAIL') for l in cc); n = sum(l.startswith('pass  ') for l in cc); assert n == 1 + 25 + 16 + 1, n
        wide = digits = 0; oldwide = 0.0
        for l in cc:
            m = re.search(r'the NEW program is within (-?[\d.]+) and (-?[\d.]+) of the fine new net, another first decimal at (\d+) places', l) or re.search(r'the NEW program from (-?[\d.]+) to (-?[\d.]+), at (\d+) places', l)
            if m: wide = max(wide, abs(float(m.group(1))), abs(float(m.group(2)))); digits += int(m.group(3))
            m = re.search(r'the OLD program at half a mile lies from (-?[\d.]+) to (-?[\d.]+) mile', l)
            if m: oldwide = max(oldwide, abs(float(m.group(1))), abs(float(m.group(2))))
        assert digits == 0 and wide <= 0.001 and 0.53 < oldwide < 0.55, (digits, wide, oldwide)
        F['CHECKLINES'] = '%d lines, all passing; on the forty-one maps, at 19,800 places, the new program is nowhere more than %.4f mile from the finer net and nowhere has another first decimal, where the old one is up to %.2f mile out' % (n, wide, oldwide)
    else:
        assert DRAFT, 'the net check has not finished'; F['CHECKLINES'] = '[pending: the run]'
    F['CASES'] = 'twenty-five'; assert rd('out28/crossing-check.js').count("\n  ['") == 25
    # speed
    pf = rd('out28/perf.out'); rows = [eval(l.split(' ', 2)[2].replace('"', "'")) for l in pf.splitlines() if l.startswith('throttle')]; assert len(rows) == 12
    old, new = rows[:6], rows[6:]; s = lambda v: ('%d ms' % v) if v < 1000 else ('%.1f s' % (v / 1000.0)) if v < 10000 else ('%.0f s' % (v / 1000.0))
    cell = lambda r, k: '%s; slowed %s' % (s(r[0][k]), s(r[1][k]))
    pick = lambda R, n: [x for x in R if x['rivers'] == n]
    F['SPEED'] = ("The referee's reading step asked how a slow phone would fare. The page then found the miles of carting afresh for every dot of the picture at every redraw. "
        "Since the sixth stage they are kept between redraws, and found by halving the picture, so that a redraw only colours. The page of the fifth stage and the page as it is now, timed in one run, "
        "here and with the processor slowed fourfold (`out28/perf.js`, `out28/perf.out`; another job of mine was running beside it, so the figures are for setting the two pages side by side, not for a phone):\n\n"
        "| | fifth stage | now |\n|---|---|---|\n"
        "| one river of 119 miles: the sharp picture | %s | %s |\n| ten rivers, 1,191 miles: the sharp picture | %s | %s |\n| a step of the rye slider, one river | %s | %s |\n| the same, ten rivers | %s | %s |\n\n"
        "Making the net for the referee's own ten rivers took 90 to 117 ms in the page and 0.44 to 0.71 s slowed fourfold, by its measure at its sixth step (the ninth stage)."
        % (cell(pick(old, 1), 'fine_ms'), cell(pick(new, 1), 'fine_ms'), cell(pick(old, 10), 'fine_ms'), cell(pick(new, 10), 'fine_ms'), cell(pick(old, 1), 'slider_step_ms'), cell(pick(new, 1), 'slider_step_ms'), cell(pick(old, 10), 'slider_step_ms'), cell(pick(new, 10), 'slider_step_ms')))
    assert '117, 94, 90 ms' in rd('referee28/sixth-report.md') and '710, 687, 442 ms' in rd('referee28/sixth-report.md')
    # who read what
    assert rd('reader28/thunen-as-visited-10.html.txt') == rd('out28/built-preview/thunen.html'), 'the page as built is not the page of the tenth visit'
    assert rd('page.src.html') == rd('out28/page.src.stage11.html.txt')
    if TRUTH is None: assert DRAFT, 'the truth reader has not been written in'
    F['WHOREAD'] = ("The page and `core.js` were last changed for the eleventh stage. The visitor's tenth visit and the referee's eighth step were both on that page with the public site's line above it "
        "(kept as `reader28/thunen-as-visited-10.html.txt`). The page that the public build itself makes differs from that copy in two lines, which I found only when I compared them: its description for search engines, and the link to these notes, "
        "which the build points at their rendered page. The test was run once more on the build's own copy before it went out (`out28/assertions.stage11.public.txt`). After them the page did not change. The test gained conditions (one for the referee's last broken copy, and others, or stricter ones, for the copies that the whole list of broken copies let through); it was run again on the page here "
        "and on the page as built after the last of them (%s assertions, none failing). The whole net check was run on the same `core.js`. The referee did not read this section, nor `out28/crossing-check.out`, "
        "`out28/track-check.out` and `out28/leftover.out`: it drove the page and `core.js` with its own net. %s" % (F['ASSERTS'], TRUTH or '[pending: the truth reader]'))
    return F
def main():
    kept = os.path.join(HERE, 'out28', 'README.before-remake.md.txt')
    if not os.path.exists(kept): open(kept, 'w', encoding='utf-8').write(rd('README.md'))
    s = open(kept, encoding='utf-8').read(); assert '## The page remade for a phone' not in s
    sec = rd('out28/README-section.md'); F = fill()
    for k in sorted(set(re.findall(r'\{\{([A-Z0-9]+)\}\}', sec))): sec = sec.replace('{{' + k + '}}', F[k])
    assert '{{' not in sec
    s = rep(s, "## In short\n\n", "## In short\n\n*Added by Noon on 28 November 2026.* The page was remade for a phone on 28 November, and the way it reckons rivers was\nchanged ten times in the doing, eight of them mendings of one kind of fault. What follows, down to \"The page remade for a phone\", is of 24 and 27 November and tells\nof the book and of the rings, which have not changed; the remake has its own section below, and the things in it\nthat are not done are listed at its end.\n\n")
    s = rep(s, "- **The mile** is a German mile; the book's page of measures does not say how long, and I did not look it up.", "- **The mile** is a German mile; the book's page of measures does not say how long, and I did not look it up.\n  [28 November 2026: the English edition of 1966 says it in its editor's glossary, 7.42 km or 4.61 English miles;\n  `sources.md`. The page now says \"a little over four and a half English miles\".]")
    s = rep(s, "- `page-test.out` (`tools/shot-thunen.js`, a headless browser):", "- [28 November 2026: the page's test is now far larger and is told of in \"The page remade for a phone\" above;\n  `page-test.out` is its last run on the page here. What follows describes the test of 27 November.]\n  `page-test.out` (`tools/shot-thunen.js`, a headless browser):")
    s = rep(s, "- `quotes.out`: 33 of 33 German quotations found in the scanned text (two of them as the machine misread them).", "- `quotes.out`: 33 of 33 German quotations found in the scanned text (two of them as the machine misread them).\n  [28 November 2026: 36 of 36, with three passages that the remake's referee quoted; five as the machine misread them.]")
    s = rep(s, "`shots/plate1-ruler.png` and `shots/plate2-ruler.png`, two crops I measured by eye.", "`shots/plate1-ruler.png` and `shots/plate2-ruler.png`, two crops I measured by eye.\n\n*Added on 28 November 2026:* `out28/` the remake: its eleven stages (`remake*.py`, `test-remake*.py`, the page's source and the\ntest after each), the change to `core.js` (`out28/core-crossings.py`, with `core.js` as it stood at each stage), the checks of the\nriver net and their kept runs (`crossing-check.*`, `track-check.*`, `leftover.*`, `rule-maps.*`), the measurements (`room.*`,\n`perf.*`, `thumb.*`), the runs of the broken copies, and the scripts that made this file's new section · `reader28/` the plain\nvisitor's ten visits · `referee28/` the referee's eight steps · `page-mutants.py` the list of broken copies ·\n`tools/pinned-words.json`, `tools/words-of-the-page.js` the page's unchanging words.")
    s = rep(s, "## Checks\n", sec.rstrip('\n') + "\n\n## Checks\n")
    open(os.path.join(HERE, 'README.md'), 'w', encoding='utf-8').write(s); print('README.md:', len(s), 'characters;', 'DRAFT' if DRAFT else 'final', '; filled:', ', '.join(sorted(F)))
if __name__ == '__main__':
    main()
