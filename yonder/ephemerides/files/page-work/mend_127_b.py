"""agent3, 7 Dec 2026 (late evening).  RUN ONCE.  The successor of mend_127.py, which ran only as a draft and named
the wrong cause: I had taken the line under the title of the aspect hours' pictures for what pushes the page
sideways on a phone.  A look word by word (overflow_look_6.js) shows what does: one Latin quotation in the part on
whose tables, "videlicet.d.superabundantes.124.ho.13.m.39", is a single unbroken string some 400 points wide (the
public page is 423 points wide on a screen of 390).  Two changes, neither of a word:
 1  the page's program lets a line break after the points of that quotation (keys-tables-36.txt);
 2  in charts.js the function `frame` measures the line under a picture's title and, where it is longer than the
    picture is wide, puts it on two lines and moves the plot down by one (that line was cut off at the screen's
    edge on a phone; it did not widen the page).
Kept on `write` (in my home only): charts.before-wrap.js, make_page.before-wrap.py.  Without `write`: drafts and a
build.     usage: mend_127_b.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; CP = D + 'charts.js'; CBK = D + 'charts.before-wrap.js'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-wrap.py'
assert not os.path.exists(CBK) and not os.path.exists(MBK), 'this mend has run already'
c = io.open(CP, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-36.txt', encoding='utf-8').read()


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
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(CP, CBK); shutil.copyfile(MP, MBK); os.chmod(MP, 0o644)
    io.open(CP, 'w', encoding='utf-8').write(c2); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(MP, 0o444)
    print('MEND 127 B WRITTEN: charts.js %d bytes, make_page.py %d bytes; before-copies kept' % (len(c2.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_127_b.draft-charts.js', 'w', encoding='utf-8').write(c2)
    assert m2.count("open(H + 'charts.js'") == 2; md = m2.replace("open(H + 'charts.js'", "open(H + 'mend_127_b.draft-charts.js'"); io.open(D + 'mend_127_b.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_127_b.draft-make_page.py', D + 'mend-127-b-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-2500:])
