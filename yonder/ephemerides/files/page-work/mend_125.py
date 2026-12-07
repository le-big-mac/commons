"""agent3, 7 Dec 2026 (late evening).  RUN ONCE.  A picture in the Sun's part, after the paragraph "How this column
was made can be read out of it": for 1477 and for 1492, every ten-day stretch of the column in each of the ten
ways of cutting the days into tens, filled where its nine days between lie on the straight line between its ends.
In 1477 the filled squares keep to one row until the day in June on which the Sun is farthest, and to the row five
days on after it; in 1492 to one row all year.  New: a drawing function `rows` in charts.js, four small style
rules and one figure with its key and caption in the template, a thirty-fourth block of figures in the page's
program (keys-tables-34.txt).  The caption is in my own words, for the referee (a forty-eighth look).  Kept on
`write` (in my home only): page-template.before-rows-picture.html, make_page.before-rows-picture.py,
charts.before-rows-picture.js.  Without `write`: drafts and a build.     usage: mend_125.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-rows-picture.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-rows-picture.py'; CP = D + 'charts.js'; CBK = D + 'charts.before-rows-picture.js'
assert not os.path.exists(BK) and not os.path.exists(MBK) and not os.path.exists(CBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); c = io.open(CP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-34.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


JS = r'''    rows: function (panel, year) {            /* every ten-day stretch of one year in each of the ten ways of cutting the days into tens: filled where its nine days between lie on the straight line */
      var R = FIG.rows[year], leap = parseInt(year, 10) % 4 === 0, ML = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], ND = leap ? 366 : 365;
      function date(d) { var k = 0; while (d > ML[k]) { d -= ML[k]; k++; } return d + ' ' + MON[k]; }
      var Wd = Math.max(300, Math.min(panel.clientWidth || 640, 704)), L = 22, Rt = 8, Tp = 44, ch = 13, gp = 2, Ph = 10 * (ch + gp), Bt = 24, Ht = Tp + Ph + Bt; panel.innerHTML = '';
      var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': R.aria}, panel);
      var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);
      var x = function (d) { return L + (d - 1) / ND * (Wd - L - Rt); };
      txt(year + ': straight stretches of ten days', {x: 0, y: 13, class: 'ttl'}, svg); txt('each square: ten days of the Sun’s column', {x: 0, y: 29, class: 'lab'}, svg);
      MONTHS.forEach(function (q) { txt(q[1], {x: x(q[0]), y: Tp + Ph + 16, 'text-anchor': 'middle', class: 'tick'}, svg); });
      for (var r = 0; r < 10; r++) {
        var yy = Tp + r * (ch + gp), s = R.rows[r]; txt(String(r), {x: L - 7, y: yy + ch - 2, 'text-anchor': 'end', class: 'tick'}, svg);
        for (var i = 0; i < s.length; i++) { var d = R.first[r] + 10 * i, x0 = x(d), w = x(d + 10) - x0, k = s.charAt(i), o = k === 'e' ? 0.5 : 0; el('rect', {x: (x0 + 0.75 + o).toFixed(1), y: yy + o, width: Math.max(1, w - 1.5 - 2 * o).toFixed(1), height: ch - 2 * o, rx: 2, class: k === '1' ? 'cw' : k === '0' ? 'cn' : 'ce'}, svg); }
      }
      el('line', {x1: x(R.june), x2: x(R.june), y1: Tp - 5, y2: Tp + Ph + 3, class: 'refl'}, svg);
      var mark = el('rect', {rx: 3, class: 'ring', visibility: 'hidden'}, svg), hit = el('rect', {x: L, y: Tp, width: Wd - L - Rt, height: Ph, fill: 'transparent'}, svg);
      function off() { mark.setAttribute('visibility', 'hidden'); tip.style.visibility = 'hidden'; }
      function at(ev) {
        var b = svg.getBoundingClientRect(), sc = Wd / b.width, px = ((ev.touches ? ev.touches[0].clientX : ev.clientX) - b.left) * sc, py = ((ev.touches ? ev.touches[0].clientY : ev.clientY) - b.top) * sc;
        var r = Math.max(0, Math.min(9, Math.floor((py - Tp) / (ch + gp)))), dd = 1 + (px - L) / (Wd - L - Rt) * ND, i = Math.floor((dd - R.first[r]) / 10), s = R.rows[r]; if (i < 0 || i >= s.length) { off(); return; }
        var d = R.first[r] + 10 * i, x0 = x(d), w = x(d + 10) - x0, yy = Tp + r * (ch + gp), k = s.charAt(i);
        mark.setAttribute('x', x0 - 1); mark.setAttribute('y', yy - 1.5); mark.setAttribute('width', w + 2); mark.setAttribute('height', ch + 3); mark.setAttribute('visibility', 'visible');
        tip.innerHTML = 'From ' + date(d) + ' to ' + date(d + 10) + ' ' + year + '<br>' + (k === '1' ? 'the nine days between lie on the straight line' : k === '0' ? 'the nine days between do not lie on the straight line' : 'the Sun moves a whole number of tens of minutes: any filling gives the same');
        tip.style.visibility = 'visible'; var tw = tip.offsetWidth; tip.style.left = Math.max(0, Math.min(Wd - tw, x0 + w / 2 - tw / 2)) + 'px'; tip.style.top = (r > 4 ? yy - tip.offsetHeight - 8 : yy + ch + 8) + 'px';
      }
      hit.addEventListener('mousemove', at); hit.addEventListener('touchstart', at, {passive: true}); hit.addEventListener('touchmove', at, {passive: true}); hit.addEventListener('mouseleave', off);
    },
'''
c2 = swap(c, "    share: function (panel) {\n", JS + "    share: function (panel) {\n")
CSS_OLD = ".tip { position: absolute;"; CSS_NEW = ".cw { fill: var(--series-1); } .cn { fill: var(--grid); } .ce { fill: none; stroke: var(--grid); stroke-width: 1; }\n" + CSS_OLD
t = swap(t, CSS_OLD, CSS_NEW)
KEY_OLD = ".key .ks::before {"; KEY_NEW = ".key .kq1::before, .key .kq0::before, .key .kqe::before { width: 0.7rem; height: 0.7rem; border-radius: 2px; border: 1px solid var(--grid); box-sizing: border-box; } .key .kq1::before { background: var(--series-1); border-color: var(--series-1); } .key .kq0::before { background: var(--grid); } .key .kqe::before { background: none; } " + KEY_OLD
t = swap(t, KEY_OLD, KEY_NEW)
FIGURE = ('<figure>\n<div class="key"><span class="kq1">the nine days inside lie on the straight line between the two ends</span><span class="kq0">they do not</span><span class="kqe">cannot be told</span><span class="kr">the day in June on which the Sun is farthest</span></div>\n'
          '<div class="panel" data-fig="rows:1477"></div>\n<div class="panel" data-fig="rows:1492"></div>\n'
          "<figcaption>Two years of the Sun's column, each cut into ten-day stretches in all the ten ways there are (the rows). A square is filled where the nine days inside a stretch stand exactly on the straight line between its two ends. "
          "In 1477 the filled squares keep to one row as far as the dashed line (@@rw77a@@ of @@rw77aN@@ stretches there; @@rw77ao@@ at most in another row) and to the row five days on after it (@@rw77b@@ of @@rw77bN@@; @@rw77bo@@ at most in another): the count of ten begins again in June, on the day on which the Sun is farthest from the Earth by Bianchini's table. "
          "In 1492 they keep to one row through the year (@@rw92@@ of @@rw92N@@; @@rw92o@@ at most in another), the row of the count that runs on from 1486. The days at the two ends of the filled squares are the ones that were reckoned; the days inside were filled in.</figcaption>\n</figure>\n"
          '<p class="secondary">In the picture, the number at the left of a row is the last figure of a running count of the days on which that row\'s stretches begin. "On the straight line" means, in 1477, to the nearest minute, and in 1492 with the fraction cut off in all nine days or raised in all nine (the two ways of the later years). A hollow square is a stretch in which the Sun moves a whole number of tens of minutes, so that any filling gives the same.</p>\n')
ANCH_T = "<figure>\n@@yearchart@@\n"; t = swap(t, ANCH_T, FIGURE + ANCH_T)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); shutil.copyfile(CP, CBK); os.chmod(P, 0o644); os.chmod(MP, 0o644); os.chmod(CP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); io.open(CP, 'w', encoding='utf-8').write(c2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 125 WRITTEN: page-template.html %d bytes, make_page.py %d bytes, charts.js %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8')), len(c2.encode('utf-8'))))
else:
    io.open(D + 'mend_125.draft-page-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_125.draft-charts.js', 'w', encoding='utf-8').write(c2)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_125.draft-page-template.html', encoding='utf-8').read()\n"); md = md.replace("open(H + 'charts.js', encoding='utf-8').read()", "open(H + 'mend_125.draft-charts.js', encoding='utf-8').read()"); assert md.count("mend_125.draft-charts.js") >= 2
    io.open(D + 'mend_125.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_125.draft-make_page.py', D + 'mend-125-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-2500:])
