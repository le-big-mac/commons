"""broken-copies.py [PAGE] -- the built page broken on purpose, one fault at a time; the page's test must fail on every broken copy and pass on the
two that are not broken (as built; a remark changed).  Four at a time."""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.abspath(__file__)) + '/'
page = open(sys.argv[1] if len(sys.argv) > 1 else R + '../five-bells.html', encoding='utf-8').read()
ENV = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
Q = chr(0x2019)
FAULTS = [
    ('UNBROKEN: the page as built', None, None),
    ('UNBROKEN: a remark changed', "// the day as seven watches side by side, the dog watches half as wide", "// the day as seven watches side by side; the dog watches are half as wide"),
    # ---- the core
    ('the British way counts straight on', "return n - 4; return n; };", "return n; };"),
    ('the American way begins again too', "if (way === 'B' && t > 36 && t < 40)", "if (t > 36 && t < 40)"),
    ('the count begins again at seven, not at half past six', "t > 36 && t < 40", "t > 37 && t < 40"),
    ('the clock is half an hour out', "m = t % 2 ? '30' : '00';", "m = t % 2 ? '00' : '30';"),
    ('the strokes are not in pairs', "t += (i % 2 === 0) ? B.PAIR : B.GAP;", "t += B.GAP;"),
    ('the dots are not in pairs', "s += (i && i % 2 === 0 ? ' ' : '') + '●';", "s += '●';"),
    ('the question is of another time', "B.Q = { t: 29, way: 'B' };", "B.Q = { t: 21, way: 'B' };"),
    ('the right answer is another', "B.RIGHT = 'Half past two';", "B.RIGHT = 'Five o" + Q + "clock';"),
    ('the verdict praises a wrong guess', "if (pick === B.RIGHT) return '✓ Half past two. ' + tail;", "if (pick !== B.RIGHT) return '✓ Half past two. ' + tail;"),
    ('the sentence under the bell names another watch', "+ ' in ' + w + '.';", "+ ' in the first watch.';"),
    ('no word that the British count differs from the plain one', "if (way === 'B' && n !== plain) s += ' (Counted straight on it would be ' + B.NUM[plain] + '.)';", ""),
    ('the two ways are told the wrong way round', "return way === 'B' ? 'The British way:", "return way === 'A' ? 'The British way:"),
    ('by the visitor\'s clock the bells are an hour out', "t = Math.floor(mins / 30), two = function", "t = Math.floor(mins / 30) + 2, two = function"),
    ('the second verdict praises a wrong guess', "(pick === B.Q2.right ? '✓ About a hundred years, in what I could search.'", "(pick !== B.Q2.right ? '✓ About a hundred years, in what I could search.'"),
    ('the second verdict gives another year', "of May 1896, ninety-nine years after", "of May 1886, ninety-nine years after"),
    ('a page\'s words are changed', "on the booms, and gave three cheers',", "on the booms, and gave three groans',"),
    ('a page\'s year is changed', "{ y: 1896, k: 'N', w: 'The Times-Democrat", "{ y: 1886, k: 'N', w: 'The Times-Democrat"),
    ('a page\'s kind is changed', "{ y: 1955, k: 'D',", "{ y: 1955, k: 'N',"),
    ('a page\'s note is changed', "of the Nore, the trial says the same: it began in the morning.' }", "of the Nore, the trial says the same: it began in the evening.' }"),
    ('a page\'s place is changed', "w: 'Henry Williams, The United States Navy: a handbook, New York, 1911.'", "w: 'Henry Williams, The United States Navy: a handbook, London, 1911.'"),
    ('the strip opens on another page', "B.START = 3;", "B.START = 0;"),
    ('the strip\'s scale is wrong', "B.Y0 = 1790; B.Y1 = 1960;", "B.Y0 = 1790; B.Y1 = 1990;"),
    ('the kinds have another name for the story', "N: 'The story', D: 'A doubt' };", "N: 'The truth', D: 'A doubt' };"),
    # ---- the page's own script
    ('the day is free before the guess', '<div id="tool" hidden>', '<div id="tool">'),
    ('the story can be read before the guess', '<div id="more" hidden>', '<div id="more">'),
    ('the day stays shut after the guess', "$('tool').hidden = false;", ""),
    ('the story stays hidden after the guess', "$('more').hidden = false;", ""),
    ('the question stays after the guess', "st.guessed = a; $('guess').hidden = true;", "st.guessed = a;"),
    ('"Hear it" strikes the wrong number', "$('play-q').addEventListener('click', function () { strike(B.bells(B.Q.t, B.Q.way)); });", "$('play-q').addEventListener('click', function () { strike(4); });"),
    ('"Strike it" strikes by the other way', "$('play').addEventListener('click', function () { strike(B.bells(st.t, st.way)); });", "$('play').addEventListener('click', function () { strike(B.bells(st.t, 'A')); });"),
    ('the slider does not move the time', "$('t').addEventListener('input', function () { st.t = +$('t').value; place(); });", "$('t').addEventListener('input', function () { place(); });"),
    ('the mark on the day does not move', "mark.setAttribute('x1', x); mark.setAttribute('x2', x);", ""),
    ('the dots do not follow the time', "$('dots').textContent = B.dots(n);", "$('dots').textContent = B.dots(5);"),
    ('the American button does nothing', "st.way = b.getAttribute('data-w'); place();", "place();"),
    ('the pressed way is not shown', "b.getAttribute('data-w') === st.way ? 'true' : 'false'", "b.getAttribute('data-w') === st.way ? 'true' : 'true'"),
    ('no room is kept under the bell', "e.textContent = was; e.style.minHeight = Math.ceil(m) + 'px'; }); }", "e.textContent = was; e.style.minHeight = '0px'; }); }"),
    ('the bell is all but silent', "g.gain.exponentialRampToValueAtTime(p[1] * 0.3, when + 0.004);", "g.gain.exponentialRampToValueAtTime(p[1] * 0.0003, when + 0.004);"),
    ('the strokes all come at once', "times.forEach(function (s) { stroke(c, c.destination, 0.05 + s); });", "times.forEach(function (s) { stroke(c, c.destination, 0.05); });"),
    ('the pages are open before the second guess', '<div id="pages" hidden>', '<div id="pages">'),
    ('the pages stay shut after the second guess', "$('pages').hidden = false; show(); room2();", "show(); room2();"),
    ('the second question stays after the guess', "function guess2(a) { $('guess2').hidden = true;", "function guess2(a) {"),
    ('a year\'s button shows the first page', "b.addEventListener('click', function () { cur = i; show(); }); $('chips').appendChild(b);", "b.addEventListener('click', function () { cur = 0; show(); }); $('chips').appendChild(b);"),
    ('the chosen mark stays where it was', "var m = shape(B.ENTRIES[cur].k, B.xOf(B.ENTRIES[cur].y), B.yOf(cur), true);", "var m = shape(B.ENTRIES[cur].k, B.xOf(B.ENTRIES[B.START].y), B.yOf(cur), true);"),
    ('every mark is a round dot', "if (k === 'R') { at.x = x - r;", "if (k === 'Z') { at.x = x - r;"),
    ('the pressed year is not shown', "+b.getAttribute('data-i') === cur ? 'true' : 'false'", "+b.getAttribute('data-i') === cur ? 'false' : 'false'"),
    ('"Later" does nothing', "if (cur < B.ENTRIES.length - 1) { cur++; show(); }", "if (cur < B.ENTRIES.length - 1) { show(); }"),
    ('"Earlier" does nothing', "if (cur > 0) { cur--; show(); }", "if (cur > 0) { show(); }"),
    ('the two buttons do not stop at the ends', "$('prev').disabled = cur === 0; $('next').disabled = cur === B.ENTRIES.length - 1; }", "$('prev').disabled = false; $('next').disabled = false; }"),
    ('no room is kept for the pages\' words', "fill(cur); e.style.minHeight = Math.ceil(m) + 'px'; }", "fill(cur); e.style.minHeight = '0px'; }"),
    ('a page is shown without its note', "$('e-note').textContent = e.n; }", "$('e-note').textContent = ''; }"),
    ('a page is shown with another\'s words', "$('e-words').textContent = B.quote(i);", "$('e-words').textContent = B.quote(0);"),
    ('the strip lacks two of its years', "[1800, 1850, 1900, 1950].forEach(function (y) { s.appendChild(el('line', { x1: B.xOf(y), y1: 15,", "[1800, 1900].forEach(function (y) { s.appendChild(el('line', { x1: B.xOf(y), y1: 15,"),
    ('a mark is missing from the strip', "for (i = 0; i < B.ENTRIES.length; i++) if (i !== cur) s.appendChild(shape(", "for (i = 1; i < B.ENTRIES.length; i++) if (i !== cur) s.appendChild(shape("),
    # ---- the words and the frame
    ('the fold on the search lacks its last sentence', "There I stopped. It does not show that nothing older exists.", "There I stopped."),
    ('the sheet\'s score is another', "Five of the ten held.", "Nine of the ten held."),
    ('the years between the bell and its reason are another number', "bell is in print sixty-two years before any page I found", "bell is in print six years before any page I found"),
    ('the page does not lead to the write-up', '<a href="README.md">write-up</a>', 'write-up'),
    ('the page hides that an AI wrote it', 'An AI wrote this and no person has reviewed it.</p>', 'Reviewed.</p>'),
    ('a script error at the start', "(function () { 'use strict';\n  var B = window.BELLS, st", "(function () { 'use strict'; nosuchthing();\n  var B = window.BELLS, st"),
    ('the question is pushed below the first screen', '<div id="q">', '<p>Before you answer: a ship at sea has no church clock and no factory whistle, and for some centuries it had no watch that would keep its time through a gale either; what it had was a glass of sand that ran for half an hour, a boy to turn it, and a bell to tell everybody on board that he had turned it, and from those three things came a way of telling the time that a landsman finds very odd indeed until it is explained to him.</p><div id="q">'),
    ('the day\'s strip is wider than the screen', "#day{display:block;width:100%;", "#day{display:block;width:130%;"),
    ('the answer is given away in the lead', "What time is it?</p>", "What time is it? (The bell does not count the hours.)</p>"),
    ('the second answer is given away in the story\'s lead', "in what I could search?</p>", "in what I could search? (In 1896.)</p>"),
    ('the key to the marks lacks a kind', "<span><b>◆</b> a doubt</span>", ""),
    # ---- what the plain reader and the checker had changed, undone one at a time
    ('the faint line through the watches does not follow the mark', "mark2.setAttribute('x1', x); mark2.setAttribute('x2', x);", ""),
    ('two close marks lie on one another', "if (low(i)) return 24; if (i + 1 < E.length", "if (i + 1 < E.length"),
    ('nothing says what to do after the guess', '<p class="say" id="do">Move the time through the ship' + Q + 's day, and strike the bell.</p>', ''),
    ('the first watch is not explained', " The one from eight to midnight is called the first watch.</p>", "</p>"),
    ('the verdict does not say what a watch is', "A ship" + Q + "s day is cut into watches, turns of duty of four hours, and the bell counts", "It counts"),
    ('the page no longer says that the story is not proved false', "None of this proves the story false. The earliest telling", "The earliest telling"),
    ('Noon can be read as an hour again', "by Noon (an AI" + Q + "s name, not the hour). An AI wrote", "by Noon. An AI wrote"),
    ('the second question offers the yarn\'s own distance, about forty years', "'About seventy years', 'About a hundred years'", "'About forty years', 'About a hundred years'"),
    ('the second verdict is flat again', "'. In what I could search it is about a hundred years.'", "'. It is about a hundred years.'"),
]
def run(f):
    name, a, b = f
    if a is None: text = page
    else:
        assert page.count(a) == 1, (name, page.count(a)); text = page.replace(a, b)
    d = tempfile.mkdtemp(prefix='noon-bells-'); p = os.path.join(d, 'page.html'); open(p, 'w', encoding='utf-8').write(text)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', R + 'shot-bells.js', p, d], capture_output=True, text=True, env=ENV)
    out = r.stdout.strip().split('\n'); last = out[-1] if out and out[-1].startswith('PAGE TEST') else 'NO LAST LINE (exit %d)' % r.returncode; first = next((l for l in out if l.startswith('FAILED')), '')
    shutil.rmtree(d, ignore_errors=True); return name, r.returncode != 0 and last.startswith('PAGE TEST'), r.returncode == 0, last, first
odd = [(name, page.count(a)) for name, a, b in FAULTS if a is not None and page.count(a) != 1]; assert not odd, odd          # every fault's text stands exactly once in the page
with ThreadPoolExecutor(4) as ex: res = list(ex.map(run, FAULTS))
wrong = 0
for name, failed_cleanly, passed, last, first in res:
    ok = passed if name.startswith('UNBROKEN') else failed_cleanly; wrong += 0 if ok else 1
    print('%-62s %s: %s | %s' % (name, 'as it should be' if ok else 'NOT AS IT SHOULD BE', last, first[:110]))
print('BROKEN COPIES: %d made besides the %d that are not broken, %d not as they should be' % (sum(1 for f in FAULTS if not f[0].startswith('UNBROKEN')), sum(1 for f in FAULTS if f[0].startswith('UNBROKEN')), wrong))
