"""test-remake11.py -- the page test for the eleventh stage of the Thünen page's remake (out28/remake11.py): tools/shot-thunen.js is
made afresh from out28/shot-thunen.stage10.js.txt, kept as out28/shot-thunen.stage11.js.txt and copied to ~/web, where it is run.
    python -I out28/test-remake11.py [NAME.js]        (NAME.js: the copy's name in ~/web; shot-thunen.js if not given)
What is new in the test:
  - on each phone, a thumb that lands on a slider (each of the three) or on the second picture and flicks up scrolls the page and
    changes nothing: the sliders, the page's own settings, the line under the second picture and the page's length are as they were;
    a finger that slides along the water slider still moves it; a tap on the second picture is still answered;
  - at a desk, the box beside the pointer goes when the pointer leaves the map (the referee's seventh report: a broken copy that
    left it standing passed);
  - a finger that slides 10 px along the second picture and lifts is not answered (the referee's eighth report: a broken copy that
    answered any finger lifting within 60 px passed).  This last was added after the visitor's tenth visit and the referee's eighth
    step; the page itself was not changed for it;
  - an answer by water is read from the page with the water slider at three tenths (added after the first part of the whole list of
    broken copies had let through a copy that says "a tenth" at every price; again the page was not changed);
  - a third-ring place on rich soil laid on the plain and reached by land (the same run let through a copy that told such a place
    the width of his band on his plain);
  - at a desk, "Take the rivers away" takes the sentence "That is a river" with it (the second part of the whole list let through a
    copy that left it standing);
  - the second picture's names within 10 px of their own lines and the other line a pixel and a half further (the third part let
    through two copies that loosened the placing; out28/names-look.out, out28/names-rule.out), and the slide on the second picture shortened from 40 px to
    10 (at 40 the browser takes the finger for a pan, and the referee's copy passed again)."""
import os, shutil, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(HERE, 'tools', 'shot-thunen.js')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:100]); return s.replace(a, b)
def main():
    s = open(os.path.join(HERE, 'out28', 'shot-thunen.stage10.js.txt'), encoding='utf-8').read()
    # ---- at a desk: the box beside the pointer goes when the pointer leaves the map
    s = rep(s, "  // a click in each ring and beyond, on the plain and beside his river: the line under the map, word for word\n",
r"""  { await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(150); const q = await D.pos(80, 45); await p.mouse.move(q[0] - 9, q[1]); await p.mouse.move(q[0], q[1]); await p.waitForTimeout(150); const shown = await p.evaluate(() => getComputedStyle(document.getElementById('tip')).display), mb = await p.evaluate(() => { const r = document.getElementById('map').getBoundingClientRect(); return [r.left, r.top]; });
    await p.mouse.move(mb[0] + 40, mb[1] - 30); await p.waitForTimeout(150); const gone = await p.evaluate(() => getComputedStyle(document.getElementById('tip')).display);
    must(shown === 'block' && gone === 'none' && mb[1] > 40, 'at a desk the box beside the pointer is there while the pointer is on the map and goes when the pointer leaves it (a broken copy of the referee that left it standing passed)', shown + ' then ' + gone + ', the map ' + Math.round(mb[1]) + ' px down the screen'); }
  { await p.click('#tools button[data-tool=river]'); for (const [x, y] of [[20, 10], [30, 14]]) { const q = await D.pos(x, y); await p.mouse.click(q[0], q[1]); await p.waitForTimeout(350); } await p.locator('#map').focus(); await p.keyboard.press('Enter'); await p.waitForTimeout(400); const r1 = (await D.S()).rivers.length, said1 = await D.tx('toolhint'); await p.click('#clear'); await p.waitForTimeout(500); const r2 = (await D.S()).rivers.length, said2 = await D.tx('toolhint');
    must(r1 >= 1 && said1.startsWith('That is a river') && r2 === 0 && !said2.includes('That is a river'), 'at a desk, after a river is drawn the line says "That is a river", and after "Take the rivers away" there is no river and the line no longer says so (a broken copy that left the sentence standing passed the second part of the whole list on the final page)', said1 + ' | ' + said2); }
  // a click in each ring and beyond, on the plain and beside his river: the line under the map, word for word
""")
    # ---- on a phone: a thumb that lands on a slider or on the second picture while it scrolls the page
    s = rep(s, "      // the phone turned on its side and back\n",
r"""      // a thumb that lands on a slider or on the second picture and flicks up scrolls the page and changes nothing (a visitor: "the page grew by 39 px once while I scrolled"; the second picture had answered the thumb, and a slider goes to where it is touched)
      { const vals = () => ph.evaluate(() => { const t = window.__thunen.state; return ['a', 'y', 'w'].map(q => document.getElementById(q).value).concat([t.a, t.y, t.w, document.getElementById('chartsay').textContent, document.documentElement.scrollHeight]); }), boxOf = id => ph.evaluate(q => { const r = document.getElementById(q).getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }, id), thumb = [];
        for (const id of ['a', 'y', 'w', 'chart']) { await ph.evaluate(q => document.getElementById(q).scrollIntoView({ block: 'center' }), id); await ph.waitForTimeout(200); const bx = await boxOf(id), x = bx[0] + bx[2] * 0.3, y0 = bx[1] + bx[3] / 2, v0 = await vals(), sy0 = await ph.evaluate(() => scrollY); await drag(between([x, y0], [x, y0 - 170], 8)); await ph.waitForTimeout(400); const v1 = await vals(), sy1 = await ph.evaluate(() => scrollY); thumb.push([id, Math.round(sy1 - sy0), JSON.stringify(v0) === JSON.stringify(v1)]); }
        await ph.evaluate(() => document.getElementById('w').scrollIntoView({ block: 'center' })); await ph.waitForTimeout(200); const wb = await boxOf('w'); await drag(between([wb[0] + wb[2] * 0.1, wb[1] + wb[3] / 2], [wb[0] + wb[2] * 0.7, wb[1] + wb[3] / 2 + 2], 8)); await ph.waitForTimeout(400); const slid = await ph.evaluate(() => [+document.getElementById('w').value, window.__thunen.state.w]); await ph.locator('#w').fill('0.1'); await ph.waitForTimeout(300);
        await ph.evaluate(() => document.getElementById('chart').scrollIntoView({ block: 'center' })); await ph.waitForTimeout(200); const cb2 = await boxOf('chart'); await ph.touchscreen.tap(cb2[0] + cb2[2] * 0.5, cb2[1] + cb2[3] * 0.5); await ph.waitForTimeout(300); const csaid = await P.tx('chartsay'); await drag(between([cb2[0] + cb2[2] * 0.3, cb2[1] + cb2[3] * 0.5], [cb2[0] + cb2[2] * 0.3 + 10, cb2[1] + cb2[3] * 0.5 + 1], 5)); await ph.waitForTimeout(300); const slidSaid = await P.tx('chartsay');
        must(thumb.every(t => t[1] > 80 && t[2]) && slid[0] > 0.1 && slid[1] === slid[0] && / miles of carting from the town: rye is worth /.test(csaid) && slidSaid === csaid,
          'on a phone ' + w + ' wide a thumb that lands on a slider (the price of rye, the soil, the price of water, each in turn) or on the second picture and flicks up scrolls the page and changes nothing: the three sliders, the settings the page works with, the line under the second picture and the length of the page are as they were (a visitor: the page grew by 39 px once while I scrolled; a look then found the second picture answering a thumb as it landed, and the soil and water sliders going to where a scrolling thumb touched them); a finger that slides along the water slider still moves it (to ' + slid[0] + '), a tap on the second picture is still answered, and a finger that slides 10 px along it and lifts is not (a broken copy of the referee that answered any finger lifting within 60 px passed; so did it when this test slid the finger 40 px, which the browser takes for a pan and never hands to the page)', JSON.stringify([thumb, slid, slidSaid === csaid]) + ' | ' + csaid); }
      // the phone turned on its side and back
""")
    # ---- an answer by water read from the page at another price of water (the first part of the whole list of broken copies, on the final page, let
    # through a copy that says "a tenth" whatever the water slider says: the test had read such answers from the page only at a tenth)
    s = rep(s, "const Sn = await D.S(), nearSaid = await D.tx('readout'), fnr = facts(Sn, Sn.probe.x, Sn.probe.y);",
               "const Sn = await D.S(), nearSaid = await D.tx('readout'), fnr = facts(Sn, Sn.probe.x, Sn.probe.y); await p.locator('#w').fill('0.3'); await p.waitForTimeout(600); const Sw = await D.S(), wetSaid = await D.tx('readout'); await p.locator('#w').fill('0.1'); await p.waitForTimeout(600); await p.evaluate(() => { const t = window.__thunen; t.state.rivers = []; for (let j = 39; j <= 41; j++) for (let i = 71; i <= 73; i++) t.state.soil[j * 120 + i] = 10; t.state.preset = 'own'; t.all(true); }); await p.waitForTimeout(500); { const q = await D.pos(72.5, 40.5); await p.mouse.click(q[0], q[1]); await p.waitForTimeout(150); } const Sr = await D.S(), richSaid = await D.tx('readout'), frich = facts(Sr, Sr.probe.x, Sr.probe.y);")
    s = rep(s, "&& nearSaid === answer(Sn, Sn.probe.x, Sn.probe.y) && Sn.preset === 'own'", "&& nearSaid === answer(Sn, Sn.probe.x, Sn.probe.y) && Sw.w === 0.3 && wetSaid === answer(Sw, Sw.probe.x, Sw.probe.y) && / by water at 30%/.test(wetSaid) && richSaid === answer(Sr, Sr.probe.x, Sr.probe.y) && frich.ring === 3 && !frich.water && frich.yl === 10 && richSaid.includes('and the soil is of 10 Körner') && richSaid.endsWith('His pictures give such a band to a third farming, with no fallow.') && Sn.preset === 'own'")
    s = rep(s, "and does not speak of his picture, which says nothing of such a river;", "and does not speak of his picture, which says nothing of such a river; with the water slider at three tenths the same place is answered \"by water at 30%\", word for word as this test works it out (a broken copy that said \"a tenth\" whatever the slider said passed the first run of the whole list on the final page); a third-ring place on rich soil that a visitor has laid on the plain, reached by land, is not told how wide his band is on his plain (a broken copy that told it passed the same run);")
    # ---- the names of the second picture's two lines, held to what the page does (the third part of the whole list of broken copies let through two
    # copies that loosen their placing: the rule was "nearer its own line than the other, and within 15 px of it or tied to it", and out28/names-rule.out
    # shows the true page never further than 7.5 px from the line, the other line never less than 2.1 px further, and no hairline at any setting)
    s = rep(s, "else if (own > other + 0.5) why = 'a name is nearer the other line than its own (' + own.toFixed(1) + ' against ' + other.toFixed(1) + ')';", "else if (other < own + 1.5) why = 'a name is not clearly nearer its own line than the other (' + own.toFixed(1) + ' against ' + other.toFixed(1) + ')';")
    s = rep(s, "else if (own > 15.5 && !(tie && far(L[q.w], [tie.p[2], tie.p[2], tie.p[3], tie.p[3]]) < 1.5 && far([[tie.p[0], tie.p[1]]], q.b) < 3)) why = 'a name is ' + own.toFixed(0) + ' px from its line and not tied to it';", "else if (own > 10) why = 'a name is ' + own.toFixed(0) + ' px from its line';")
    s = rep(s, "each name is nearer its own line than the other line, and within 15 px of it or tied to it by a hairline that ends on it;", "each name is within 10 px of its own line, and the other line is at least a pixel and a half further from it (two broken copies that loosened the placing passed while the rule was 15 px or a hairline, and nearer by any margin);")
    s = rep(s, "each name nearer its own line than the other and within 15 px of it or tied to it by a hairline'", "each name within 10 px of its own line and the other line at least a pixel and a half further'")
    s = rep(s, "this is the test of the tenth stage, made by out28/test-remake10.py", "this is the test of the eleventh stage, made by out28/test-remake11.py")
    name = sys.argv[1] if len(sys.argv) > 1 else 'shot-thunen.js'
    open(T, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'shot-thunen.stage11.js.txt'), 'w', encoding='utf-8').write(s)
    shutil.copy(T, os.path.join(os.path.expanduser('~/web'), name)); print('tools/shot-thunen.js: stage 11,', len(s), 'characters, copied to ~/web/' + name)
if __name__ == '__main__':
    main()
