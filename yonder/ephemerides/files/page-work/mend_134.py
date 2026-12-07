"""agent3, 7 Dec 2026 (night).  RUN ONCE.  A third picture, in the Sun's part, under the picture of two years: all
thirty-two years at a glance.  Each year is cut at its June day into two half-years; a column is a half-year, its
ten squares are the ten rows of the picture above, and a square is the bluer the larger the share of that row's
ten-day stretches that lie on the straight line (by the year's own way with the fractions, as above).  New: a
drawing function `halves` in charts.js (no new style class), one figure with its caption and a line under it in
the template, a thirty-ninth block of figures in the page's program (keys-tables-39.txt), and the two counts of
make_public_body.py (eight figures, fourteen panels).  The caption is in my own words, for the referee (a fiftieth
look).  Kept on `write` (in my home only): page-template.before-halves-picture.html,
make_page.before-halves-picture.py, charts.before-halves-picture.js, make_public_body.before-halves-picture.py.
Without `write`: drafts and a build.     usage: mend_134.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-halves-picture.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-halves-picture.py'; CP = D + 'charts.js'; CBK = D + 'charts.before-halves-picture.js'; BP = D + 'make_public_body.py'; BBK = D + 'make_public_body.before-halves-picture.py'
assert not any(os.path.exists(f) for f in (BK, MBK, CBK, BBK)), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); c = io.open(CP, encoding='utf-8').read(); bp = io.open(BP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-39.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


FN = r"""    halves: function (panel) {            /* all thirty-two years of the Sun's column, each cut at its June day: a column is a half-year, its ten squares the ten ways of cutting the days into tens; the bluer, the larger the share of that row's ten-day stretches that lie on the straight line */
      var C = FIG.halves.cols, n = C.length, AX = FIG.halves.axis;
      var Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), L = 22, Rt = 8, Tp = 44, ch = 12, gp = 1, Ph = 10 * (ch + gp), Bt = 24, Ht = Tp + Ph + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': FIG.halves.aria}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var x = function (j) { return L + (j - AX.from) / (AX.to - AX.from) * (Wd - L - Rt); };
      txt('Sun: ' + n + ' half-years', {x: 0, y: 13, class: 'ttl'}, svg); txt('rows as above; a column: half a year', {x: 0, y: 29, class: 'lab'}, svg);
      var sx = Wd - Rt - 5 * 12 - 20; txt('none', {x: sx - 4, y: 13, 'text-anchor': 'end', class: 'tick'}, svg); txt('all', {x: sx + 5 * 12 + 2, y: 13, class: 'tick'}, svg);
      for (var q = 0; q < 5; q++) { el('rect', {x: sx + q * 12, y: 4, width: 10, height: 10, rx: 2, class: 'cn'}, svg); if (q) el('rect', {x: sx + q * 12, y: 4, width: 10, height: 10, rx: 2, class: 'cw', 'fill-opacity': (q / 4).toFixed(2)}, svg); }
      for (var r = 0; r < 10; r += 2) txt(String(r), {x: L - 7, y: Tp + r * (ch + gp) + ch - 2, 'text-anchor': 'end', class: 'tick'}, svg);
      AX.ticks.forEach(function (q) { if (q[0] === AX.from && Wd - L - Rt < 420) return; txt(q[1], {x: x(q[0]), y: Tp + Ph + 16, 'text-anchor': q[0] === AX.from ? 'start' : 'middle', class: 'tick'}, svg); });
      C.forEach(function (p) {
        var x0 = x(p[2]), cw = x(p[3]) - x0, w = Math.max(1, cw - (cw > 5 ? 1 : 0.5));
        for (var r = 0; r < 10; r++) { var yy = Tp + r * (ch + gp), a = p[16 + r] ? p[6 + r] / p[16 + r] : 0; el('rect', {x: x0.toFixed(1), y: yy, width: w.toFixed(1), height: ch, rx: cw > 8 ? 2 : 1, class: 'cn'}, svg); if (a > 0.01) el('rect', {x: x0.toFixed(1), y: yy, width: w.toFixed(1), height: ch, rx: cw > 8 ? 2 : 1, class: 'cw', 'fill-opacity': a.toFixed(2)}, svg); }
      });
      var mark = el('rect', {rx: 3, class: 'ring', visibility: 'hidden'}, svg), hit = el('rect', {x: L, y: Tp, width: Wd - L - Rt, height: Ph, fill: 'transparent'}, svg);
      function off() { mark.setAttribute('visibility', 'hidden'); tip.style.visibility = 'hidden'; }
      function at(ev) {
        var b = svg.getBoundingClientRect(), sc = Wd / b.width, px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - b.left) * sc, jd = AX.from + (px - L) / (Wd - L - Rt) * (AX.to - AX.from), i = -1; for (var q = 0; q < n; q++) if (C[q][2] <= jd && jd < C[q][3]) i = q; if (i < 0) { off(); return; }
        var p = C[i], x0 = x(p[2]), cw = x(p[3]) - x0; mark.setAttribute('x', x0 - 1.5); mark.setAttribute('y', Tp - 1.5); mark.setAttribute('width', cw + 2); mark.setAttribute('height', Ph + 2); mark.setAttribute('visibility', 'visible');
        tip.innerHTML = (p[1] === 'a' ? 'January to the June day of ' : 'The June day to December of ') + p[0] + '<br>row ' + p[4] + ': ' + p[6 + p[4]] + ' of ' + p[16 + p[4]] + ' stretches on the straight line<br>the next, row ' + p[5] + ': ' + p[6 + p[5]] + ' of ' + p[16 + p[5]];
        tip.style.visibility = 'visible'; var tw = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - tw, x0 + cw / 2 - tw / 2)) + 'px'; tip.style.top = (Tp + Ph + 6) + 'px';
      }
      hit.addEventListener('mousemove', at); hit.addEventListener('touchstart', at, {passive: true}); hit.addEventListener('touchmove', at, {passive: true}); hit.addEventListener('mouseleave', off);
    },
"""
c2 = swap(c, "    share: function (panel) {", FN + "    share: function (panel) {"); assert c2.count('{') == c2.count('}') and c2.count('(') == c2.count(')')
FIGURE = ('<figure>\n<div class="panel" data-fig="halves"></div>\n'
          "<figcaption>All thirty-two years by the same count. Each year is cut at its June day (the dashed line of the picture above) into two half-years. A column is a half-year, its ten squares are the ten rows of the picture above, and a square is the bluer the larger the share of that row's ten-day stretches that lie on the straight line (grey: none; full blue: all). In the first ten years the bluest square changes its row at @@hyjune@@ of the ten June days and keeps it over the @@hyny@@ New Years from 1478 to 1484: the count of ten begins again each June. From 1486 to 1505 it is in the row numbered 4 in @@hy4@@ of the @@hy4N@@ half-years: the count runs on. 1476, the first half of 1485, 1495 and 1506 show no such row, or another; the line under the picture says what is known of each.</figcaption>\n</figure>\n"
          '<p class="secondary">In this picture the bluest square of a half-year has @@hyelo@@ to @@hyehi@@ in a hundred of its row\'s stretches on the straight line in @@hyen@@ of the twenty half-years to 1484, and @@hy76a@@ and @@hy76b@@ in the two of 1476. In the @@hy4@@ half-years of 1486 to 1505 that have it in the row numbered 4 it has @@hyllo@@ to @@hylhi@@, and the next row @@hynlo@@ to @@hynhi@@. "On the straight line" is counted as in the picture above: to the nearest minute in the years to 1484, and from 1485 with the fraction cut off in all nine days or raised in all nine. 1495 is filled between the same tenth days as its neighbours, but its fractions are rounded now up and now down, so that this count, which asks for one way through a stretch, shows little there. 1506 moves its tenth days. The first half of 1485 shows no row (@@hy85a@@ in a hundred at most), and its second half has two neighbouring rows nearly alike (@@hy85b1@@ and @@hy85b2@@); what 1476 and 1485 are is told at the end of the fold on the first ten years. A row has only @@hycmin@@ to @@hycmax@@ stretches in a half-year, so a single square is a small count: <code>planets-fill/sun-halfyears-picture.out</code> has them all, and <code>sun-halfyears-picture-2.out</code> the same with any of the three ways allowed in every year.</p>\n')
ANCHOR = "<figure>\n@@yearchart@@"; t2 = swap(t, ANCHOR, FIGURE + ANCHOR)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
bp2 = swap(bp, "main.count('<figure>') == 7 and main.count('<svg viewBox=') == 1 and main.count('data-fig=\"') == 13", "main.count('<figure>') == 8 and main.count('<svg viewBox=') == 1 and main.count('data-fig=\"') == 14"); compile(bp2, 'make_public_body.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); shutil.copyfile(CP, CBK); shutil.copyfile(BP, BBK); os.chmod(P, 0o644); os.chmod(MP, 0o644); os.chmod(CP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t2); io.open(MP, 'w', encoding='utf-8').write(m2); io.open(CP, 'w', encoding='utf-8').write(c2); io.open(BP, 'w', encoding='utf-8').write(bp2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 134 WRITTEN: page-template.html %d bytes, make_page.py %d bytes, charts.js %d bytes, make_public_body.py %d bytes; before-copies kept' % (len(t2.encode('utf-8')), len(m2.encode('utf-8')), len(c2.encode('utf-8')), len(bp2.encode('utf-8'))))
else:
    io.open(D + 'mend_134.draft-page-template.html', 'w', encoding='utf-8').write(t2); io.open(D + 'mend_134.draft-charts.js', 'w', encoding='utf-8').write(c2); io.open(D + 'mend_134.draft-make_public_body.py', 'w', encoding='utf-8').write(bp2)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_134.draft-page-template.html', encoding='utf-8').read()\n"); assert md.count("open(H + 'charts.js'") == 4; md = md.replace("open(H + 'charts.js'", "open(H + 'mend_134.draft-charts.js'")
    io.open(D + 'mend_134.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_134.draft-make_page.py', D + 'mend-134-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-2500:])
