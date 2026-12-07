"""agent3, 7 Dec 2026 (late evening).  RUN ONCE.  One line of a picture is wider than a phone's screen: the line
under the title of the aspect hours' pictures ("minutes by which the daily table has the hour later than printed")
is some 386 points long, and on a screen of 390 the whole page could be pushed 5 points sideways.  In charts.js
the function `frame` now measures that line and, where it is longer than the picture is wide, puts it on two
lines and moves the plot down by one line.  No word of the page changes.  Kept on `write` (in my home only):
charts.before-wrap.js.  Without `write`: a draft of charts.js and a build with it.     usage: mend_127.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; CP = D + 'charts.js'; CBK = D + 'charts.before-wrap.js'; MP = D + 'make_page.py'
assert not os.path.exists(CBK), 'this mend has run already'
c = io.open(CP, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


OLD1 = "    var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': o.aria}, panel);\n    var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);\n    var x = function (v) { return L + (v - o.x0)"
NEW1 = ("    var svg = el('svg', {viewBox: '0 0 ' + Wd + ' ' + Ht, width: Wd, height: Ht, role: 'img', 'aria-label': o.aria}, panel);\n"
        "    var sub = txt(o.sub, {x: 0, y: 29, class: 'lab'}, svg), long = 0; try { long = sub.getComputedTextLength(); } catch (e) { long = 0; }\n"
        "    if (long > Wd) {          // a line wider than a narrow screen goes onto two lines, and the plot moves down by one\n"
        "      var w = o.sub.split(' '), k = w.length; do { k--; sub.textContent = w.slice(0, k).join(' '); } while (k > 1 && sub.getComputedTextLength() > Wd);\n"
        "      txt(w.slice(k).join(' '), {x: 0, y: 43, class: 'lab'}, svg); Tp += 14; Ht += 14; svg.setAttribute('viewBox', '0 0 ' + Wd + ' ' + Ht); svg.setAttribute('height', Ht);\n"
        "    }\n"
        "    var tip = document.createElement('div'); tip.className = 'tip'; panel.appendChild(tip);\n    var x = function (v) { return L + (v - o.x0)")
c2 = swap(c, OLD1, NEW1)
c2 = swap(c2, "    txt(o.title, {x: 0, y: 13, class: 'ttl'}, svg); txt(o.sub, {x: 0, y: 29, class: 'lab'}, svg);\n", "    txt(o.title, {x: 0, y: 13, class: 'ttl'}, svg);\n")
assert c2.count('txt(o.sub') == 1 and c2.count('{') == c2.count('}') and c2.count('(') == c2.count(')')
if sys.argv[1:] == ['write']:
    shutil.copyfile(CP, CBK); io.open(CP, 'w', encoding='utf-8').write(c2); print('MEND 127 WRITTEN: charts.js %d bytes; before-copy kept' % len(c2.encode('utf-8')))
else:
    io.open(D + 'mend_127.draft-charts.js', 'w', encoding='utf-8').write(c2)
    assert m.count("open(H + 'charts.js'") == 2; md = m.replace("open(H + 'charts.js'", "open(H + 'mend_127.draft-charts.js'"); io.open(D + 'mend_127.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_127.draft-make_page.py', D + 'mend-127-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-2500:])
