"""test-remake10.py -- the page test for the tenth stage of the Thünen page's remake (out28/remake10.py, and core.js with a load
landing and leaving where it pays at any distance): tools/shot-thunen.js is made afresh from out28/shot-thunen.stage9.js.txt, kept
as out28/shot-thunen.stage10.js.txt and copied to ~/web, where it is run.
    python -I out28/test-remake10.py [NAME.js]        (NAME.js: the copy's name in ~/web; shot-thunen.js if not given)
What is new in the test, beside the page's new words:
  - a bend 3.6 miles from the next river, its landing midway between two nodes (the referee's sixth report), and the same turned
    round (a river passing 3.6 miles from a bend of the river to the town, the best point of leaving it midway between two of its
    nodes): the far end of the river, reckoned by hand to a thousandth of a mile, and the page against core.js at 600 places each;
  - the folded notes are shut after the page has been scrolled further down: the length kept is cut to the foot of the screen at
    once, a flick down then moves nothing, and at the top the page has its first length."""
import os, shutil, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(HERE, 'tools', 'shot-thunen.js')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:100]); return s.replace(a, b)
def main():
    s = open(os.path.join(HERE, 'out28', 'shot-thunen.stage9.js.txt'), encoding='utf-8').read()
    # ---- the answer's words: the third ring's width is not said of a place reached by water
    s = rep(s, "' His pictures give such a band to a third farming, with no fallow' + (own ? '.' : ': 2.9 miles wide on his plain.')", "' His pictures give such a band to a third farming, with no fallow' + (own || f.water ? '.' : ': 2.9 miles wide on his plain.')")
    # ---- a bend 3.6 miles from the next river, and the same turned round
    s = rep(s, "      const sums = [sumOf(Sm2), sumOf(Object.assign({}, Sm2, { w: 0.35 })), sumOf(Object.assign({}, Sm2, { w: 0.5 }))];\n",
r"""      // a bend 3.6 miles from the next river, its landing midway between two nodes (the referee's sixth report: the landing was on a node, 0.0085 mile too much, another first decimal at 5 places of 300), and the same turned round
      await p.evaluate(() => { const t = window.__thunen; t.state.rivers = [[[60, 40], [112, 40]], [[70, 10], [85.1118, 36.4], [100, 10]]]; t.state.preset = 'own'; t.all(true); }); await p.waitForTimeout(500); const rf = await D.ringsSame(), farGot = await p.evaluate(() => { const a = window.__thunen.at(70, 10); return [a.eq, a.land, a.more, a.wmiles]; });      /* the far end of the bent river */
      const fSlant = 3.6 / Math.sqrt(0.99), farWater = Math.hypot(15.1118, 26.4) + 85.1118 - 0.1 * fSlant - 60, farWant = 0.1 * farWater + fSlant;      /* down the bent river to its bend, aslant over land to the river to the town, and that river to the town */
      await p.evaluate(() => { const t = window.__thunen; t.state.rivers = [[[60, 40], [84.52, 36.4], [100, 60]], [[20, 32.8], [118, 32.8]]]; t.state.preset = 'own'; t.all(true); }); await p.waitForTimeout(500); const rg = await D.ringsSame(), offGot = await p.evaluate(() => { const a = window.__thunen.at(118, 32.8); return [a.eq, a.land, a.more, a.wmiles]; });      /* the eastern end of the river that passes the bend */
      const offWater = 118 - 84.52 - 0.1 * fSlant + Math.hypot(24.52, 3.6), offWant = 0.1 * offWater + fSlant;      /* along the river to the point from which the walk to the bend pays best, the walk, and the bent river to the town */
      const sums = [sumOf(Sm2), sumOf(Object.assign({}, Sm2, { w: 0.35 })), sumOf(Object.assign({}, Sm2, { w: 0.5 }))];
""")
    s = rep(s, "      must(rt.same === 600 && rt.exact === 900 && rt.sums === 600 && Math.abs(turnGot[0] - turnWant) < 0.005",
r"""      must(rf.same === 600 && rf.exact === 900 && rf.sums === 600 && Math.abs(farGot[0] - farWant) < 0.001 && farGot[1] < 1e-9 && Math.abs(farGot[2] - fSlant) < 0.001 && Math.abs(farGot[3] - farWater) < 0.01
        && rg.same === 600 && rg.exact === 900 && rg.sums === 600 && Math.abs(offGot[0] - offWant) < 0.001 && offGot[1] < 1e-9 && Math.abs(offGot[2] - fSlant) < 0.001 && Math.abs(offGot[3] - offWater) < 0.01,
        'where a river bends 3.6 miles from the river to the town, the far end of the bent river is ' + farGot[0].toFixed(4) + ' miles of carting from the town, as this test reckons it by hand (' + farWant.toFixed(4) + ': down the river to its bend, ' + fSlant.toFixed(3) + ' miles aslant over land, landing between two nodes of the other river, and that river to the town), to a thousandth of a mile (the referee: the landing was on a node beyond a walk of three miles, 0.0085 mile too much, another first decimal at 5 places of 300); and turned round, where a river passes 3.6 miles from a bend of the river to the town, its eastern end is ' + offGot[0].toFixed(4) + ' miles of carting from the town against ' + offWant.toFixed(4) + ' by hand (the load leaves the river between two of its nodes; before, at a node, 0.008 mile too much); on both maps the page agrees with core.js at 600 places and the parts of every way add up', JSON.stringify([farGot, farWant, offGot, offWant, rf.same, rf.exact, rf.sums, rg.same, rg.exact, rg.sums]));
      must(rt.same === 600 && rt.exact === 900 && rt.sums === 600 && Math.abs(turnGot[0] - turnWant) < 0.005""")
    # ---- the answer that grows as the rye slider moves: at 360 px the third ring's answer by water now has room at (114, 18), so the place there is
    # one on rich soil, (106, 22), whose answer says the soil as well and is a line longer (and which does not grow at 390 px)
    s = rep(s, "await tapMap(20, 20, 300); await tapMap(114, 18, 300); const g0 = await hgt(),", "await tapMap(20, 20, 300); await tapMap(w === 360 ? 106 : 114, w === 360 ? 22 : 18, 300); const g0 = await hgt(),")
    # ---- the folded notes: shut after the page was scrolled further down
    s = rep(s, "const d1 = await sumTop(), o1 = await isOpen(); await f2.tap('main details summary'); await f2.waitForTimeout(350); const d2 = await sumTop(), o2 = await isOpen(), lenShut = await lenOf(); await f2.evaluate(() => scrollTo(0, 0)); await f2.waitForTimeout(300); const lenTop = await lenOf(), fold = [Math.round(d0), Math.round(d1), Math.round(d2), o1, o2, len0, lenShut, lenTop]; await f2.close();",
               "const d1 = await sumTop(), o1 = await isOpen(), lenOpen = await lenOf(); await f2.evaluate(() => scrollBy(0, 150)); await f2.waitForTimeout(250); const d1b = await sumTop(); await f2.tap('main details summary'); await f2.waitForTimeout(350); const d2 = await sumTop(), o2 = await isOpen(), lenShut = await lenOf(), yShut = await f2.evaluate(() => scrollY), foot = yShut + (await f2.evaluate(() => innerHeight)); await f2.evaluate(() => scrollBy(0, 400)); await f2.waitForTimeout(250); const yFlick = await f2.evaluate(() => scrollY); await f2.evaluate(() => scrollTo(0, 0)); await f2.waitForTimeout(300); const lenTop = await lenOf(), fold = [Math.round(d0), Math.round(d1), Math.round(d1b), Math.round(d2), o1, o2, len0, lenOpen, lenShut, foot, yShut, yFlick, lenTop]; await f2.close();")
    s = rep(s, "&& o1 === true && o2 === false && Math.abs(d1 - d0) < 1 && Math.abs(d2 - d1) < 1 && lenShut > len0 + 100 && Math.abs(lenTop - len0) <= 1 &&",
               "&& o1 === true && o2 === false && Math.abs(d1 - d0) < 1 && Math.abs(d1b - (d1 - 150)) < 1 && Math.abs(d2 - d1b) < 1 && lenOpen > len0 + 200 && Math.abs(lenShut - Math.max(len0, foot)) <= 1.5 && lenShut > len0 + 100 && lenShut < lenOpen - 50 && yFlick - yShut <= 1 && Math.abs(lenTop - len0) <= 1 &&")
    s = rep(s, "; and the length kept for that is given back when the visitor scrolls up again: with the notes shut the page is ' + (lenShut - len0) + ' px longer than it was, and back at its top it has its first length to the pixel (the referee: the shut notes left blank space)'",
               "; shut after the page was scrolled 150 px further down, the length kept for that is cut at once to the foot of the screen (' + (lenOpen - lenShut) + ' px given back, ' + (lenShut - len0) + ' kept), a flick down then moves nothing, and back at its top the page has its first length to the pixel (the referee: the shut notes left 656, 728 and 824 px of blank; a visitor: a flick down after shutting them moved the page into a blank band)'")
    s = rep(s, "this is the test of the ninth stage, made by out28/test-remake9.py", "this is the test of the tenth stage, made by out28/test-remake10.py")
    name = sys.argv[1] if len(sys.argv) > 1 else 'shot-thunen.js'
    open(T, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'shot-thunen.stage10.js.txt'), 'w', encoding='utf-8').write(s)
    shutil.copy(T, os.path.join(os.path.expanduser('~/web'), name)); print('tools/shot-thunen.js: stage 10,', len(s), 'characters, copied to ~/web/' + name)
if __name__ == '__main__':
    main()
