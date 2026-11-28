"""test-remake9.py -- the page test for the ninth stage of the Thünen page's remake (out28/remake9.py, and core.js with a load leaving a
river where it pays, for every end and bend of another, and the landing tried within the one settling): tools/shot-thunen.js is made
afresh from out28/shot-thunen.stage8.js.txt, kept as out28/shot-thunen.stage9.js.txt and copied to ~/web, where it is run.
    python -I out28/test-remake9.py [NAME.js]        (NAME.js: the copy's name in ~/web; shot-thunen.js if not given)
What is new in the test, beside the page's new words:
  - the bend turned round (the referee's fifth report): the bend is on the river to the town and another river runs past it a tenth of
    a mile off; the far end of that other river, reckoned by hand, and the page against core.js at 600 places;
  - a river of the visitor's own that passes the town three tenths of a mile off: the last leg by land, a third of a mile, is named
    (the referee's broken copy that named it only from half a mile up passed the eighth stage's test); and his picture is not spoken
    of there;
  - the parts as printed add up: at every place by water among 600 on the map whose river misses the town, with water at a tenth, at
    35% and at a half, the sum of the printed parts is within an eightieth of a mile of the miles of carting;
  - the room for the answer: seven lines at 390 px, eight at 360, nine at 320;
  - the folded notes, shut: the length kept is given back at the top of the page;
  - every assertion with what it found is written to OUTDIR/assertions.txt."""
import os, shutil, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(HERE, 'tools', 'shot-thunen.js')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:100]); return s.replace(a, b)
def main():
    s = open(os.path.join(HERE, 'out28', 'shot-thunen.stage8.js.txt'), encoding='utf-8').read()
    # ---- the answer's words
    s = rep(s, "const answer = (S, x, y) => { const f = facts(S, x, y),", "const answer = (S, x, y, net) => { const f = facts(S, x, y, net),")
    s = rep(s, "(f.water ? ' by way of the water: ' + f.wy.land.toFixed(1) + ' by land to reach it, ' + f.wy.water.toFixed(1) + ' by water at ' + (S.w === 0.1 ? 'a tenth' : (S.w * 100).toFixed(0) + '%') + (f.wy.more >= 0.05 ? ', ' + f.wy.more.toFixed(1) + ' more by land' : '') + '; '",
               "(f.water ? ': ' + f.wy.land.toFixed(2) + ' by land to the water, ' + f.wy.water.toFixed(2) + ' by water at ' + (S.w === 0.1 ? 'a tenth' : (S.w * 100).toFixed(0) + '%') + (f.wy.more >= 0.005 ? ', ' + f.wy.more.toFixed(2) + ' more by land' : '') + '; '")
    s = rep(s, "'By the river this is as near as the gardens beside the town' + (f.wy.crow > 10 ? '; his own picture", "'By the river this is as near as the gardens beside the town' + (f.wy.crow > 10 && S.preset === 'river' ? '; his own picture")
    s = rep(s, r"/by way of the water: \d+\.\d by land to reach it, \d+\.\d by water at a tenth; \d+\.\d as the crow flies\./.test(s[0]))", r"/ of carting from the town: \d+\.\d\d by land to the water, \d+\.\d\d by water at a tenth; \d+\.\d as the crow flies\./.test(s[0]))")
    s = rep(s, "and beside his river, where it says \"by way of the water\" and gives the miles by land to reach it and the miles by water;", "and beside his river, where it gives the miles by land to the water and the miles by water, each to a hundredth;")
    # ---- the sum of the parts as printed
    s = rep(s, "  const answer = (S, x, y, net) =>", r"""  // the parts of a way by water as an answer prints them, added up: land to the water + the water at its price + land after (null if the answer is not by water)
  const printed = t => { const m = /: (\d+\.\d\d) by land to the water, (\d+\.\d\d) by water at (a tenth|(\d+)%)(?:, (\d+\.\d\d) more by land)?; /.exec(t); return m ? +m[1] + (m[3] === 'a tenth' ? 0.1 : m[4] / 100) * m[2] + (m[5] ? +m[5] : 0) : null; };
  // ... at the places by water among 600 on a map: [how many, at how many the printed parts add up to the miles of carting within an eightieth of a mile, at how many their sum has another first decimal than the miles printed, the widest miss]
  const sumOf = S => { let n = 0, good = 0, flips = 0, worst = 0; const net = netOf(S); for (let k = 0; k < 600; k++) { const x = (k * 37 % 240) / 2 + 0.13, y = (k * 53 % 160) / 2 + 0.13, f = facts(S, x, y, net); if (!f.water) continue; n++; const ps = printed(answer(S, x, y, net)), d = ps === null ? 9 : Math.abs(ps - f.wy.eq); worst = Math.max(worst, d); if (d <= 0.0126) good++; if (ps === null || (Math.round(ps * 100) / 100).toFixed(1) !== f.wy.eq.toFixed(1)) flips++; } return [n, good, flips, +worst.toFixed(4)]; };
  const answer = (S, x, y, net) =>""")
    # ---- the bend turned round, and a river that passes the town a third of a mile off
    s = rep(s, "      // the river that misses the town: the answer names the land at the town's end\n",
r"""      // the same bend turned round (the referee's fifth report: 0.09 mile too much): the bend is on the river to the town and the other river runs past it a tenth of a mile off, so that a load on the other river must leave it between two of its nodes
      await p.evaluate(() => { const t = window.__thunen; t.state.rivers = [[[20, 20], [118, 44]], [[60, 40], [75, 33.575], [90, 60]]]; t.state.preset = 'own'; t.all(true); }); await p.waitForTimeout(500); const rt = await D.ringsSame(), turnGot = await p.evaluate(() => { const a = window.__thunen.at(20, 20); return [a.eq, a.land, a.more, a.wmiles]; });      /* the far end of the river that runs past */
      const tu = [98 / Math.hypot(98, 24), 24 / Math.hypot(98, 24)], tAl = 55 * tu[0] + 13.575 * tu[1], tWalk = Math.abs(55 * tu[1] - 13.575 * tu[0]) / Math.sqrt(0.99), turnWater = tAl - 0.1 * tWalk + Math.hypot(15, 6.425), turnWant = 0.1 * turnWater + tWalk;      /* along the river to the point from which the walk to the bend pays best, the walk, and the bent river to the town */
      // the river that misses the town: the answer names the land at the town's end
""")
    s = rep(s, "      await p.selectOption('#preset', 'plain'); await p.waitForTimeout(400);\n      must(rb.same === 600 &&",
r"""      // a river of the visitor's own that passes the town three tenths of a mile off: the last leg by land is a third of a mile, and is named; and his picture is not spoken of on a river that is not his
      await p.evaluate(() => { const t = window.__thunen; t.state.rivers = [[[2, 40.3], [118, 40.3]]]; t.state.preset = 'own'; t.all(true); }); await p.waitForTimeout(500); { const q = await D.pos(30.5, 40.5); await p.mouse.click(q[0], q[1]); await p.waitForTimeout(150); } const Sn = await D.S(), nearSaid = await D.tx('readout'), fnr = facts(Sn, Sn.probe.x, Sn.probe.y);
      const sums = [sumOf(Sm2), sumOf(Object.assign({}, Sm2, { w: 0.35 })), sumOf(Object.assign({}, Sm2, { w: 0.5 }))];
      await p.selectOption('#preset', 'plain'); await p.waitForTimeout(400);
      must(rt.same === 600 && rt.exact === 900 && rt.sums === 600 && Math.abs(turnGot[0] - turnWant) < 0.005 && turnGot[1] < 1e-9 && Math.abs(turnGot[2] - tWalk) < 0.005 && tWalk > 0.09 && tWalk < 0.12 && Math.abs(turnGot[3] - turnWater) < 0.05
        && nearSaid === answer(Sn, Sn.probe.x, Sn.probe.y) && Sn.preset === 'own' && fnr.ring === 1 && fnr.wy.crow > 10 && fnr.wy.more > 0.05 && fnr.wy.more < 0.5 && /, 0\.\d\d more by land; /.test(nearSaid) && nearSaid.endsWith('By the river this is as near as the gardens beside the town.')
        && Math.abs(printed(nearSaid) - fnr.wy.eq) <= 0.0126 && Math.abs(printed(missSaid) - fm.wy.eq) <= 0.0126 && sums.every(v => v[0] >= 150 && v[1] === v[0] && v[2] <= v[0] / 10),
        'where the bend is on the river to the town and another river runs past it a tenth of a mile off, the far end of that other river is ' + turnGot[0].toFixed(3) + ' miles of carting from the town, as this test reckons it by hand (' + turnWant.toFixed(3) + ': along the river to the point from which the walk to the bend pays best, ' + tWalk.toFixed(3) + ' mile over land, and the bent river to the town), and the page agrees with core.js at 600 places (the referee: a load could not leave a river between two of its nodes, 0.09 mile too much); on a river of the visitor that passes the town three tenths of a mile off, the answer names the last leg by land (' + fnr.wy.more.toFixed(2) + ' mile; a broken copy of the referee that named it only from half a mile up passed) and does not speak of his picture, which says nothing of such a river; and the parts as printed add up: at every place by water among 600 on the map whose river misses the town, with water at a tenth, at 35% and at a half (' + sums.map(v => v[0]).join(', ') + ' places), the land to the water, the water at its price and the land after, as the answer prints them, come to the miles of carting within an eightieth of a mile (the widest: ' + sums.map(v => v[3]).join(', ') + '; added and rounded they give another last digit than the miles printed at ' + sums.map(v => v[2]).join(', ') + ' of those places, where the miles lie at a rounding edge)', JSON.stringify([turnGot, turnWant, tWalk, rt.same, rt.exact, rt.sums, sums, fnr.ring, fnr.wy]) + ' | ' + nearSaid);
      must(rb.same === 600 &&""")
    s = rep(s, r"/by way of the water: \d+\.\d by land to reach it, \d+\.\d by water at a tenth, \d+\.\d more by land; /.test(missSaid)", r"/ of carting from the town: \d+\.\d\d by land to the water, \d+\.\d\d by water at a tenth, \d+\.\d\d more by land; /.test(missSaid)")
    # ---- every assertion, passed or failed, with what it found, is written to OUTDIR/assertions.txt (the run's last line still names only the failures)
    s = rep(s, "const must = (cond, what, ev) => { asserts++; if (!cond) fails.push(what + (ev !== undefined && ev !== '' ? '   [' + String(ev).slice(0, 400) + ']' : '')); };",
               "const everyAssertion = [], must = (cond, what, ev) => { asserts++; const line = what + (ev !== undefined && ev !== '' ? '   [' + String(ev).slice(0, 400) + ']' : ''); everyAssertion.push((cond ? 'pass  ' : 'FAIL  ') + line); if (!cond) fails.push(line); };")
    s = rep(s, "  console.log('errors on the page: ' + (errs.length ? errs.join(' ; ') : 'none')); console.log(`PAGE TEST:", "  fs.writeFileSync(path.join(out, 'assertions.txt'), everyAssertion.join('\\n') + '\\n');\n  console.log('errors on the page: ' + (errs.length ? errs.join(' ; ') : 'none')); console.log(`PAGE TEST:")
    # ---- places where the test looked for the old words, or for an answer that grows
    s = rep(s, "&& /by way of the water/.test(longer) && longer.length > 200,", "&& / by land to the water, /.test(longer) && longer.length > 200,")
    s = rep(s, "&& /by way of the water/.test(said) && fNow.ring < fBefore.ring,", "&& / by land to the water, /.test(said) && fNow.ring < fBefore.ring,")
    s = rep(s, "is answered \"by way of the water\", in a nearer ring than before", "is answered with a way by water, in a nearer ring than before")
    # (with the shorter words the answer at (106, 22) no longer grows on a phone 390 wide when rye falls to 1.10: eight lines before and after; at (114, 18) it grows at all three widths)
    s = rep(s, "await tapMap(20, 20, 300); await tapMap(106, 22, 300); const g0 = await hgt(),", "await tapMap(20, 20, 300); await tapMap(114, 18, 300); const g0 = await hgt(),")
    # ---- the folded notes: the room kept when they are shut is given back at the top of the page
    s = rep(s, "const d0 = await sumTop(); await f2.tap('main details summary');", "const lenOf = () => f2.evaluate(() => document.documentElement.scrollHeight), len0 = await lenOf(), d0 = await sumTop(); await f2.tap('main details summary');")
    s = rep(s, "fold = [Math.round(d0), Math.round(d1), Math.round(d2), o1, o2]; await f2.close();", "lenShut = await lenOf(); await f2.evaluate(() => scrollTo(0, 0)); await f2.waitForTimeout(300); const lenTop = await lenOf(), fold = [Math.round(d0), Math.round(d1), Math.round(d2), o1, o2, len0, lenShut, lenTop]; await f2.close();")
    s = rep(s, "&& o1 === true && o2 === false && Math.abs(d1 - d0) < 1 && Math.abs(d2 - d1) < 1 &&", "&& o1 === true && o2 === false && Math.abs(d1 - d0) < 1 && Math.abs(d2 - d1) < 1 && lenShut > len0 + 100 && Math.abs(lenTop - len0) <= 1 &&")
    s = rep(s, "(the referee: shut, it slid down the screen by 209, 108 and 47 px)'", "(the referee: shut, it slid down the screen by 209, 108 and 47 px); and the length kept for that is given back when the visitor scrolls up again: with the notes shut the page is ' + (lenShut - len0) + ' px longer than it was, and back at its top it has its first length to the pixel (the referee: the shut notes left blank space)'")
    # ---- the room for the answer: seven lines from 375 px up, eight under 375, nine under 346
    s = rep(s, "const keep = w <= 345 ? 157 : 137,", "const keep = w <= 345 ? 176 : w <= 374 ? 157 : 137,")
    s = rep(s, "' wide the answer keeps room for ' + (keep === 137 ? 'seven' : 'eight') + ' lines ('", "' wide the answer keeps room for ' + (keep === 137 ? 'seven' : keep === 157 ? 'eight' : 'nine') + ' lines ('")
    s = rep(s, "this is the test of the eighth stage, made by out28/test-remake8.py", "this is the test of the ninth stage, made by out28/test-remake9.py")
    name = sys.argv[1] if len(sys.argv) > 1 else 'shot-thunen.js'
    open(T, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'shot-thunen.stage9.js.txt'), 'w', encoding='utf-8').write(s)
    shutil.copy(T, os.path.join(os.path.expanduser('~/web'), name)); print('tools/shot-thunen.js: stage 9,', len(s), 'characters, copied to ~/web/' + name)
if __name__ == '__main__':
    main()
