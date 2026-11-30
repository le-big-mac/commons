"""page-mutants.py : broken copies of page.html, each put before shot-swell.js, which must fail on every one and pass on the controls.
    python -I page-mutants.py [numbers] > page-mutants.out      (run in ~/swell; node and playwright by the environment of ~/web)
A copy that is the same text as the page is DEAD, not caught, and fails this run.  A copy on which the test stops half way (exit 2)
counts as caught only if an assertion had failed before the stop, or if the stop itself is the page's fault (the page threw)."""
import os, re, subprocess, sys
src = open('page.html', encoding='utf-8').read(); os.makedirs('mutants', exist_ok=True)
def sub(a, b):
    def f(s):
        assert s.count(a) == 1, '%d times in the page: %s' % (s.count(a), a[:60])
        return s.replace(a, b)
    return f
M = [
 ('CONTROL: the page as it is', lambda s: s, True),
 ('CONTROL: a comment added', sub('<body>', '<body><!-- nothing -->'), True),
 ('the reading\'s distance is twice too long', sub('const d = G / (4 * Math.PI * m) / 1000;', 'const d = G / (2 * Math.PI * m) / 1000;'), False),
 ('the second rail lies at 14 seconds while its slider says 12½', sub('F1 = 0.05, F2 = 0.08;', 'F1 = 0.05, F2 = 0.07;'), False),
 ('the two ends may come within an hour of each other', sub('const MINGAP = 12;', 'const MINGAP = 1;'), False),
 ('a scroll that starts on the picture leaves the line moved', sub("spec.addEventListener('pointercancel', ev => { if (drag){ sA.value = drag.a; sB.value = drag.b; drag = null; drawSpec(); say(); if (shown) drawMap(); } });", ''), False),
 ('a thumb that scrolls over a slider leaves the line moved', sub("document.addEventListener('pointercancel', () => { if (held){ sA.value = held[0]; sB.value = held[1]; held = null; drawSpec(); say(); if (shown) drawMap(); } }, true);", ''), False),
 ('a touch that drifts sideways and then scrolls leaves the line moved', sub("if (ev.pointerType === 'touch' && Math.abs(ev.clientY - drag.y0) >= 60 && Math.abs(ev.clientY - drag.y0) >= 3 * Math.abs(ev.clientX - drag.x0)){", 'if (false){'), False),
 ('the picture is upside down', sub('yOf = f => MT + (1 - (f - FLO) / (FHI - FLO)) * (SH - MT - MB);', 'yOf = f => MT + ((f - FLO) / (FHI - FLO)) * (SH - MT - MB);'), False),
 ('the record is drawn two days late', sub('const x = xOf(h) - cw / 2;', 'const x = xOf(h + 48) - cw / 2;'), False),
 ('the program\'s mark stands at the second reading\'s distance', sub('const pr = along(D.fit.d_R);', 'const pr = along(D.fit.d_T);'), False),
 ('the visitor\'s mark does not move with the line', sub("    drawSpec(); say(); if (shown) drawMap();\n  }\n  sA.addEventListener('input'", "    drawSpec(); say();\n  }\n  sA.addEventListener('input'"), False),
 ('too far and too near change places in the verdict', sub("(off > 0 ? pc + ' in 100 too far' : pc + ' in 100 too near')", "(off > 0 ? pc + ' in 100 too near' : pc + ' in 100 too far')"), False),
 ('too early and too late change places in the verdict', sub("(dt > 0 ? (Math.round(dt * 10) / 10) + ' days too early' : (Math.round(-dt * 10) / 10) + ' days too late')", "(dt > 0 ? (Math.round(dt * 10) / 10) + ' days too late' : (Math.round(-dt * 10) / 10) + ' days too early')"), False),
 ('the land is drawn with north and south exchanged', sub('Math.floor((90 - lat) * 2)', 'Math.floor((90 + lat) * 2)'), False),
 ('the land is drawn twenty degrees out of place', sub('Math.floor((lon + 180) * 2)', 'Math.floor((lon + 160) * 2)'), False),
 ('the storm\'s label points ten degrees from the storm', sub('const st = P(D.storm.lat, D.storm.lon);', 'const st = P(D.storm.lat + 10, D.storm.lon);'), False),
 ('the storm is shown before the visitor asks', sub('<div id="reveal" hidden>', '<div id="reveal">'), False),
 ('the button stays after it is pressed', sub('this.hidden = true; ', ''), False),
 ('solid dots for the three strongest, not the two', sub('solid: o.rank <= 2', 'solid: o.rank <= 3'), False),
 ('every dot is drawn solid', sub("g.fillStyle = q.solid ? rw[2] : css('--surface'); g.fill();", 'g.fillStyle = rw[2]; g.fill();'), False),
 ('the small box names the line for every dot', sub("best.name[0].toUpperCase() + best.name.slice(1) + ': '", "'The line: '"), False),
 ('the table loses its last column', sub(", o.rank + ' of ' + o.n].forEach(", '].forEach('), False),
 ('the table writes a wind\'s place backwards', sub("o.rank + ' of ' + o.n].forEach(", "o.n + ' of ' + o.rank].forEach("), False),
 ('a figure in the words: mine by 2,500 km becomes 5,200', sub('all too far, mine by\n2,500 km', 'all too far, mine by\n5,200 km'), False),
 ('a figure in the words: 7 of the 27 becomes 9', sub('for only 7 of the', 'for only 9 of the'), False),
 ('a figure in the words: two and a half days become three and a half', sub('in two and a half days', 'in three and a half days'), False),
 ('a figure in the words: the other programs\' 13,830 becomes 18,330', sub('the storm 10,000 to 13,830 km away', 'the storm 10,000 to 18,330 km away'), False),
 ('a figure in a fold: among the two strongest for 7 becomes 8', sub('among the two strongest for\n7, where chance', 'among the two strongest for\n8, where chance'), False),
 ('a figure in a fold: held at 14 of 25 becomes 4 of 25', sub('would have held at 14 of 25 made-up shifts', 'would have held at 4 of 25 made-up shifts'), False),
 ('the opening is forty words longer', sub('<p id="try">', '<p>' + 'More words that push the picture down the screen, and more. ' * 4 + '</p><p id="try">'), False),
 ('a finger on the picture cannot scroll the page', sub('canvas{display:block;width:100%;touch-action:pan-y}', 'canvas{display:block;width:100%;touch-action:none}'), False),
 ('the sliders are narrower than the picture: a thumb is not under its hour', sub("s.style.width = (pw + tw) + 'px';", "s.style.width = pw + 'px';"), False),
 ('the program\'s dashed line shows before the button is pressed', sub('if (shown){ const R = D.fit,', 'if (true){ const R = D.fit,'), False),
 ('a fold cannot be opened by its address', sub("window.addEventListener('hashchange', openDetails); openDetails();", ''), False),
 ('rings every 2,500 km under a caption that says 2,000', sub('for (let k = 2000; k <= 12000; k += 2000){', 'for (let k = 2500; k <= 12500; k += 2500){'), False),
 ('the wind is drawn mirrored east for west', sub('const a = P(c[0], c[2]), b = P(c[0], c[3]), d = P(c[1], c[3]), e = P(c[1], c[2]);', 'const a = P(c[0], -c[2]), b = P(c[0], -c[3]), d = P(c[1], -c[3]), e = P(c[1], -c[2]);'), False),
 ('CONTROL: a paragraph\'s words broken across lines differently', sub('So this one record puts the storm anywhere', 'So  this one\nrecord puts   the storm anywhere'), True),
 ('the referee\'s planted word: 59 degrees north', sub('degrees south, ', 'degrees north, '), False),
 ('the referee\'s planted word: I can say that the rule found the storm', sub('I cannot say that it found', 'I can say that it found'), False),
 ('the referee\'s planted word: the sealed lines were bold', sub('They\nwere not bold:', 'They\nwere bold:'), False),
 ('the referee\'s planted figure: once in 2,000,000 drawings', sub('about once in\n2,700 tries', 'about once in\n2,000,000 tries'), False),
 ('a sentence added to the words', sub('leads the eye to a steeper\nline.</p>', 'leads the eye to a steeper\nline. But I am sure of the cause.</p>'), False),
 ('a sentence taken out of a fold', sub(' No second\nyear was run.</li>', '</li>'), False),
 ('the referee\'s third broken copy: one rise\'s line is changed in the page\'s data', lambda s: re.sub(r'("id":9,[^{}]*?"d_R":)\d+', r'\g<1>4000', s, count=1), False),
 ('the description for search engines says the line is right', sub('read off how far away the storm should have been', 'read off how far away the storm was, to within a few kilometres'), False),
 ('a picture\'s spoken label says north', sub('far to the south of the buoy, blowing towards it.', 'far to the north of the buoy, blowing towards it.'), False),
 ('who wrote the page is hidden with the storm', sub('</details>\n</div>\n\n<p class="small">By Noon', '</details>\n\n<p class="small">By Noon'), False),
 ('a folded part inside a folded part cannot be opened by its address', sub("while (d){ if (d.tagName === 'DETAILS') d.open = true; d = d.parentElement; }", 'd.open = true;'), False),
 ('the year\'s part stands open from the start', sub('<details id="yearfold">', '<details id="yearfold" open>'), False),
 ('the touched dot\'s numbers never appear', sub("yc.addEventListener('pointermove', showTip); yc.addEventListener('pointerdown', showTip);", ''), False),
 ('the dots of the loudest lengths are not drawn', sub("g.fillStyle = css('--ink'); D.ridge.forEach(q => {", "g.fillStyle = css('--ink'); [].forEach(q => {"), False),
 ('the picture\'s foot never names the dots', sub("document.getElementById('aftercap').hidden = false; ", ''), False),
 ('the picture\'s foot names the dots before the button', sub('<span id="aftercap" hidden>', '<span id="aftercap">'), False),
 ('July\'s rows are not marked in the table', sub("if (o.id === 6 || o.id === 16) tr.className = 'july';", ''), False),
 ('the line starts laid on the earlier swell, as it did', lambda t: t.replace('min="0" max="311" step="1" value="228">', 'min="0" max="311" step="1" value="36">').replace('min="0" max="311" step="1" value="240">', 'min="0" max="311" step="1" value="108">'), True),
 ('the map looks north: the storm is off its top', sub('const X = x => ox + (x - VX0) * s, Y = y => (VY1 - y) * s;', 'const X = x => ox + (x - VX0) * s, Y = y => (VY1 + y) * s;'), False),
]
only = [int(a) for a in sys.argv[1:]]
bad = 0; env = dict(os.environ); ran = 0
for k, (name, f, control) in enumerate(M):
    if only and k not in only: continue
    ran += 1; t = f(src); fn = 'mutants/m%02d.html' % k
    if not control and t == src: print('DEAD      %s' % name); bad += 1; continue
    open(fn, 'w', encoding='utf-8').write(t)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', 'shot-swell.js', fn, 'page-data.json', 'page-values.json'], capture_output=True, text=True, env=env)
    lines = r.stdout.strip().split('\n'); last = (lines or [''])[-1]; fails = [l for l in lines if l.startswith('FAILED')]; stop = [l for l in lines if l.startswith('STOPPED')]
    whole = last.startswith('PAGE TEST:'); stopped = last.startswith('PAGE TEST STOPPED')
    if control: ok = r.returncode == 0 and whole and not fails
    else: ok = (r.returncode == 1 and whole and len(fails) >= 1) or (r.returncode == 2 and stopped and len(fails) >= 1)
    if not ok: bad += 1
    print('%-12s %2d %s   [exit %d; %s%s%s]' % (('as it should' if ok else 'SLIPPED' if not control else 'THE CONTROL FAILED'), k, name, r.returncode, last, ('; first: ' + fails[0][:150]) if fails else '', ('; ' + stop[0][:120]) if stop else ''))
    sys.stdout.flush()
n_c = sum(1 for k, m in enumerate(M) if m[2] and (not only or k in only))
print('%d copies%s: %d controls, %d broken; %s' % (ran, '' if not only else ' (ONLY SOME of the %d)' % len(M), n_c, ran - n_c, 'all as they should be' if not bad else '%d NOT as they should be' % bad))
sys.exit(1 if bad else 0)
