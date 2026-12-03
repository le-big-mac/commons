"""broken-copies.py -- make a few broken copies of the built page and print what the page test says of each.
A check that cannot fail is no check: each copy below must be FAILED by shot-quote.js; the unbroken page must pass."""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'misquoted.html'), encoding='utf-8').read()   # another built page may be named
FAULTS = [
    ('control: the page unbroken', []),
    ('the heavy button is the wrong form', [("function right(i) { return D.say[i].first === 0 ? 0 : 1; }", "function right(i) { return D.say[i].first === 0 ? 1 : 0; }")]),
    ('shares are rounded down, not to the nearest', [("var n = Math.floor(sh * 100 + 0.5); return (n === 0 && sh > 0) ? 'fewer than 1 of every 100'", "var n = Math.floor(sh * 100); return (n === 0 && sh > 0) ? 'fewer than 1 of every 100'")]),
    ('the two lines of the picture change places', [("o += '<path class=\"ltrue\" d=\"' + line(i, 'r') + '\"/><path class=\"lwrong\" d=\"' + line(i, 'w') + '\"/>';", "o += '<path class=\"ltrue\" d=\"' + line(i, 'w') + '\"/><path class=\"lwrong\" d=\"' + line(i, 'r') + '\"/>';")]),
    ('a second press changes the choice', [("function pick(k) { var i = cur(); if (st.picks[i] !== undefined) return; st.picks[i] = k;", "function pick(k) { var i = cur(); st.picks[i] = k;")]),
    ('"next" can be pressed before a choice', [("$('next').addEventListener('click', function () { if (st.picks[cur()] === undefined) return; st.pos", "$('next').addEventListener('click', function () { st.pos"), ("$('next').disabled = p === undefined;", "$('next').disabled = false;")]),
    ('the tally counts every choice as right', [("if (k === C.right(i)) st.good++; show(); }", "st.good++; show(); }")]),
    ('the room of the answer line is taken away', 'ROOM'),
    ('a word of the lead changed', [('In the books of his day the wrong wording was the more common one for', 'In the books of his day the wrong wording was the less common one for')]),
    ('the description loses its last words', [('reviewed by no person.', 'reviewed by a person.')]),
    ('the wrong choice is not struck through', [(".forms button.false.picked{text-decoration:line-through}", ".forms button.false.picked{text-decoration:none}")]),
    ('a pointer over the picture shows words before a choice', [("$('tip').innerHTML = (hov === null || st.picks[cur()] === undefined) ? '' : C.tipbox(cur(), hov);", "$('tip').innerHTML = (hov === null) ? '' : C.tipbox(cur(), hov);")]),
    ('the picture of all nineteen has its rings and dots exchanged', 'RINGS'),
    ('a thumb that scrolls from a form chooses it', [("$('b0').addEventListener('click', function () { pick(0); });", "$('b0').addEventListener('pointerdown', function () { pick(0); });")]),
    ('the wrong form\'s line is drawn in the true form\'s hue', [(".lwrong{stroke:var(--s2)}", ".lwrong{stroke:var(--s1)}"), (".dwrong{fill:var(--s2);", ".dwrong{fill:var(--s1);")]),
    ('the second saying comes first', 'SEQ'),
    ('a wrong choice gets no cross', [('.forms button.false.picked::before{content:"\\2717";', '.forms button.false.picked::before{content:"";')]),
    ('the tick is on the wrong choice too', [('.forms button.true::before{content:"\\2713";', '.forms button::before{content:"\\2713";')]),
    ('the table\'s first row has its two book figures exchanged', 'TABLE'),
    ('the note says nothing of a saying that is counted badly', [("return s.note ? (s.hist ? s.note + ' ' + h : s.note) : tot + ' ' + h;", "return tot + ' ' + h;")]),
    ('"next" leaves the new question out of view', [("if (top < 0) window.scrollBy(0, top - 8); });", "});")]),
    ('the picture is not empty before a choice', [("$('scene').innerHTML = C.blank(", "$('scene').innerHTML = C.scene(i) + C.blank(")]),
]
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
os.makedirs(os.path.join(HERE, 'broken'), exist_ok=True); bad = 0; jobs = []
for k, (name, edits) in enumerate(FAULTS):
    t = src
    if edits == 'ROOM':
        t2 = re.sub(r'(\.ans\{font-weight:bold;margin:\.35rem 0 \.2rem;min-height:)[0-9.]+em\}', r'\g<1>0}', t); assert t2 != t; t = re.sub(r'@media \(min-width:\d+px\)\{\.ans\{min-height:[0-9.]+em\}\}\n?', '', t2)
    elif edits == 'RINGS':
        i = t.index('<svg id="all"'); j = t.index('</svg>', i); part = t[i:j]; part2 = part.replace('class="ring"', 'class="RING"').replace('class="dot"', 'class="ring"').replace('class="RING"', 'class="dot"'); assert part2 != part; t = t[:i] + part2 + t[j:]
    elif edits == 'TABLE':
        m = re.search(r'(<tr><td>doubly sure<span class="o">double sure</span></td>)<td class="n">(\d+)</td><td class="n">(\d+)</td>', t); assert m and m.group(2) != m.group(3); t = t[:m.start()] + m.group(1) + '<td class="n">%s</td><td class="n">%s</td>' % (m.group(3), m.group(2)) + t[m.end():]
    elif edits == 'SEQ':
        m = re.search(r'"seq":\[(\d+),(\d+),', t); assert m; t = t[:m.start()] + '"seq":[%s,%s,' % (m.group(2), m.group(1)) + t[m.end():]
    else:
        for a, b in edits: assert t.count(a) == 1, (name, a, t.count(a)); t = t.replace(a, b)
    p = os.path.join(HERE, 'broken', 'copy-%02d.html' % k); open(p, 'w', encoding='utf-8').write(t); jobs.append((k, name, edits, p))
AT_ONCE = 4                                                            # four copies are tested at a time, each by its own run of the page test
for i in range(0, len(jobs), AT_ONCE):
    batch = [(j, subprocess.Popen(['nice', '-n', '15', 'timeout', '-k', '10', '900', 'node', os.path.join(HERE, 'shot-quote.js'), j[3], os.path.join(HERE, 'broken', 'shots-%02d' % j[0])], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)) for j in jobs[i:i + AT_ONCE]]
    for (k, name, edits, p), pr in batch:
        out = pr.communicate()[0]; last = [l for l in out.strip().split('\n') if l.startswith('PAGE TEST')][-1] if 'PAGE TEST' in out else 'no tally'; first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')
        passed = pr.returncode == 0; ok = passed if not edits else not passed; bad += not ok
        print('%s | %s | %s | first: %s' % ('as it should be' if ok else 'NOT as it should be', name, last, first[:120]), flush=True)
print('BROKEN COPIES: %d made, %d not as they should be' % (len(FAULTS), bad))
