"""agent3, 7 Dec 2026 (night).  RUN ONCE.  A picture in the part on whose tables, after the paragraph "Regiomontanus
had these tables": for Saturn, Jupiter, Mars and Venus, every piece of a round as a column of ten squares, one for
each day on which a ten-day stretch may begin, counted from the day the tables give; the bluer a square, the
larger the share of the piece's evenly filled stretches that begin on that day.  The blue squares lie along the
tables' day.  New: a drawing function `days` in charts.js (no new style: it uses the squares' two classes), one
figure with its caption and a line under it in the template, a thirty-seventh block of figures in the page's
program (keys-tables-37.txt), and the two counts of make_public_body.py (seven figures, thirteen panels).  The
caption is in my own words, for the referee (a forty-ninth look).  Kept on `write` (in my home only):
page-template.before-days-picture.html, make_page.before-days-picture.py, charts.before-days-picture.js,
make_public_body.before-days-picture.py.  Without `write`: drafts and a build.     usage: mend_129.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-days-picture.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-days-picture.py'; CP = D + 'charts.js'; CBK = D + 'charts.before-days-picture.js'; BP = D + 'make_public_body.py'; BBK = D + 'make_public_body.before-days-picture.py'
assert not any(os.path.exists(f) for f in (BK, MBK, CBK, BBK)), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); c = io.open(CP, encoding='utf-8').read(); bp = io.open(BP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-37.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


FN = r"""    days: function (panel, name) {            /* every piece of a planet's rounds as a column of ten squares, one for each day on which a ten-day stretch may begin, counted from the day the tables give (row 0); the bluer, the larger the share of the piece's evenly filled stretches that begin there */
      var P = FIG.days[name].pieces, n = P.length, AX = FIG.daysaxis, VERD = {t: 'the most: on the tables’ day', e: 'the most: on the day before the tables’ day', o: 'the most: on another day', n: 'no one day has the most'};
      var Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), L = 30, Rt = 8, Tp = 44, ch = 11, gp = 1, Ph = 10 * (ch + gp), Bt = 24, Ht = Tp + Ph + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': FIG.days[name].aria}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var x = function (j) { return L + (j - AX.from) / (AX.to - AX.from) * (Wd - L - Rt); };
      txt(name + ': ' + n + (name === 'Venus' ? ' rounds' : ' pieces of rounds'), {x: 0, y: 13, class: 'ttl'}, svg); txt('rows: days after (+) and before (−) the day the tables give', {x: 0, y: 29, class: 'lab'}, svg);
      var sx = Wd - Rt - 5 * 12 - 32; txt('fewer', {x: sx - 4, y: 13, 'text-anchor': 'end', class: 'tick'}, svg); txt('more', {x: sx + 5 * 12 + 2, y: 13, class: 'tick'}, svg);
      for (var q = 0; q < 5; q++) { el('rect', {x: sx + q * 12, y: 4, width: 10, height: 10, rx: 2, class: 'cn'}, svg); if (q) el('rect', {x: sx + q * 12, y: 4, width: 10, height: 10, rx: 2, class: 'cw', 'fill-opacity': (q / 4).toFixed(2)}, svg); }
      for (var r = 0; r < 10; r++) { var k = 5 - r, yy = Tp + r * (ch + gp); if (k % 2 === 0) txt(sgn(k), {x: L - 7, y: yy + ch - 1.5, 'text-anchor': 'end', class: 'tick'}, svg); if (k === 0) { el('line', {x1: L - 4, x2: L - 1, y1: yy + ch / 2, y2: yy + ch / 2, class: 'axis'}, svg); el('line', {x1: Wd - Rt + 1, x2: Wd - Rt + 4, y1: yy + ch / 2, y2: yy + ch / 2, class: 'axis'}, svg); } }
      AX.ticks.forEach(function (q) { txt(q[1], {x: x(q[0]), y: Tp + Ph + 16, 'text-anchor': q[0] === AX.from ? 'start' : 'middle', class: 'tick'}, svg); });
      P.forEach(function (p) {
        var c = p.slice(5), tot = 0, j, x0 = x(p[3]), cw = x(p[4]) - x0; for (j = 0; j < 10; j++) tot += c[j];
        for (j = 0; j < 10; j++) { var yy = Tp + (9 - j) * (ch + gp), a = Math.max(0, Math.min(1, (c[j] / tot - 0.05) / 0.3)), w = Math.max(1, cw - (cw > 5 ? 1 : 0.5)); el('rect', {x: x0.toFixed(1), y: yy, width: w.toFixed(1), height: ch, rx: cw > 8 ? 2 : 1, class: 'cn'}, svg); if (a > 0.01) el('rect', {x: x0.toFixed(1), y: yy, width: w.toFixed(1), height: ch, rx: cw > 8 ? 2 : 1, class: 'cw', 'fill-opacity': a.toFixed(2)}, svg); }
      });
      var mark = el('rect', {rx: 3, class: 'ring', visibility: 'hidden'}, svg), hit = el('rect', {x: L, y: Tp, width: Wd - L - Rt, height: Ph, fill: 'transparent'}, svg);
      function off() { mark.setAttribute('visibility', 'hidden'); tip.style.visibility = 'hidden'; }
      function at(ev) {
        var b = svg.getBoundingClientRect(), sc = Wd / b.width, px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - b.left) * sc, jd = AX.from + (px - L) / (Wd - L - Rt) * (AX.to - AX.from), i = -1; for (var q = 0; q < n; q++) if (P[q][3] <= jd && jd < P[q][4]) i = q; if (i < 0) { off(); return; }
        var p = P[i], c = p.slice(5), tot = 0, x0 = x(p[3]), cw = x(p[4]) - x0; for (var j = 0; j < 10; j++) tot += c[j];
        var d = p[0].split('.'); mark.setAttribute('x', x0 - 1.5); mark.setAttribute('y', Tp - 1.5); mark.setAttribute('width', cw + 2); mark.setAttribute('height', Ph + 2); mark.setAttribute('visibility', 'visible');
        tip.innerHTML = name + ', the round of ' + d[0] + ' ' + MON[parseInt(d[1], 10) - 1] + ' ' + d[2] + (name === 'Venus' ? '' : ': its part in ' + p[1]) + '<br>' + c[4] + ' of its ' + tot + ' evenly filled ten-day stretches begin on the tables’ day<br>' + VERD[p[2]];
        tip.style.visibility = 'visible'; var tw = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - tw, x0 + cw / 2 - tw / 2)) + 'px'; tip.style.top = (Tp + Ph + 6) + 'px';
      }
      hit.addEventListener('mousemove', at); hit.addEventListener('touchstart', at, {passive: true}); hit.addEventListener('touchmove', at, {passive: true}); hit.addEventListener('mouseleave', off);
    },
"""
c2 = swap(c, "    share: function (panel) {", FN + "    share: function (panel) {"); assert c2.count('{') == c2.count('}') and c2.count('(') == c2.count(')')
FIGURE = ('<figure>\n<div class="panel" data-fig="days:Saturn"></div>\n<div class="panel" data-fig="days:Jupiter"></div>\n<div class="panel" data-fig="days:Mars"></div>\n<div class="panel" data-fig="days:Venus"></div>\n'
          "<figcaption>Where the almanac's ten-day count begins, against the day that Bianchini's tables give. Each column is a piece of a round of Saturn, Jupiter or Mars (the part of one round that lies in one year) or a whole round of Venus, set where it lies in the thirty-two years. Row 0 is the tables' day: the first noon after the round's beginning, as that year's reckoning from the tables' radices has it (this is told further down). The rows above it are the days after, the rows below it the days before. The bluer a square, the larger the share of the piece's evenly filled ten-day stretches that begin on that day. The blue squares lie along row 0: of the @@tdshow@@ pieces in which one day alone has the most, that day is the tables' in @@tdt@@ and the day before in @@tde@@.</figcaption>\n</figure>\n"
          '<p class="secondary">In the picture a square is at its bluest where @@tdhi@@ in a hundred or more of a piece\'s evenly filled stretches begin on its day, and grey at @@tdlo@@ or fewer; an even spread would give every row 10. Where the tables\' day has the most, it has, in the middle one of those pieces, @@tdmsa@@ in a hundred for Saturn (from @@tdlsa@@ to @@tdhsa@@), @@tdmju@@ for Jupiter (@@tdlju@@ to @@tdhju@@), @@tdmma@@ for Mars (@@tdlma@@ to @@tdhma@@) and @@tdmve@@ for Venus (@@tdlve@@ to @@tdhve@@): Mars and Venus show their day more faintly than the other two. The rows next to row 0 are shaded too: a stretch that begins a day or two off is often evenly filled as well. In @@tdn@@ of the @@tdall@@ pieces no one day has the most, and in @@tdo@@ it is another day than those two. Venus\'s round begun in 1474 is not drawn: no year of the book reckons its beginning; nor are @@tdshort@@ pieces of the other three that are shorter than sixty days (the gaps). The counts behind every column are in <code>planets-fill/tables-days-picture.out</code>, and the days of each piece in <code>tables-days-picture-2.json</code>.</p>\n')
ANCHOR = "<p>How it came out, in order, on the night of 6 to 7 December."; t2 = swap(t, ANCHOR, FIGURE + ANCHOR)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
bp2 = swap(bp, "main.count('<figure>') == 6 and main.count('<svg viewBox=') == 1 and main.count('data-fig=\"') == 9", "main.count('<figure>') == 7 and main.count('<svg viewBox=') == 1 and main.count('data-fig=\"') == 13"); compile(bp2, 'make_public_body.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); shutil.copyfile(CP, CBK); shutil.copyfile(BP, BBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t2); io.open(MP, 'w', encoding='utf-8').write(m2); io.open(CP, 'w', encoding='utf-8').write(c2); io.open(BP, 'w', encoding='utf-8').write(bp2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 129 WRITTEN: page-template.html %d bytes, make_page.py %d bytes, charts.js %d bytes, make_public_body.py %d bytes; before-copies kept' % (len(t2.encode('utf-8')), len(m2.encode('utf-8')), len(c2.encode('utf-8')), len(bp2.encode('utf-8'))))
else:
    io.open(D + 'mend_129.draft-page-template.html', 'w', encoding='utf-8').write(t2); io.open(D + 'mend_129.draft-charts.js', 'w', encoding='utf-8').write(c2); io.open(D + 'mend_129.draft-make_public_body.py', 'w', encoding='utf-8').write(bp2)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_129.draft-page-template.html', encoding='utf-8').read()\n"); assert md.count("open(H + 'charts.js'") == 3; md = md.replace("open(H + 'charts.js'", "open(H + 'mend_129.draft-charts.js'")
    io.open(D + 'mend_129.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_129.draft-make_page.py', D + 'mend-129-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-2500:])
