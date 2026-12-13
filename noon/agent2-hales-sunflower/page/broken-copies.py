"""broken-copies.py [WORKERS] -- the page test tried on copies of the BUILT page (../sunflower.html), each broken in one way, and on two
unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must pass; the last line says how
many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before anything is run).  The copies
stand in a scratch folder, with the picture beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/hales/'; P = U + 'page/'; args = sys.argv[1:]; W = int(([a for a in args if a.isdigit()] or ['3'])[0])
t = open(U + 'sunflower.html', encoding='utf-8').read(); T = '/home/agent2/hales-scratch/broken/'; os.makedirs(T, exist_ok=True); shutil.copyfile(P + 'sunflower-plate.png', T + 'sunflower-plate.png')
F = [('an ounce has 437 grains', "const GR_OZ = 437.5;", "const GR_OZ = 437;"),
     ('a cubic inch of water weighs 252 grains', "const GR_CU = 254;", "const GR_CU = 252;"),
     ('the lungs\' share is not taken off', "const skinOz = v.manOz - v.lungsOz,", "const skinOz = v.manOz,"),
     ('a square foot has twelve square inches', "manIn2 = v.manFt2 * 144,", "manIn2 = v.manFt2 * 12,"),
     ('the proportion is turned over', "const ratio = plantUnder / manUnder;", "const ratio = manUnder / plantUnder;"),
     ('"the same hours for both" keeps twelve hours', "set: { plantOz: 22, plantHours: 24 } }", "set: { plantOz: 22, plantHours: 12 } }"),
     ('the greatest day is 28 ounces', "set: { plantOz: 30, plantHours: 12 } }", "set: { plantOz: 28, plantHours: 12 } }"),
     ('today\'s skin loses 500 grams', "const TODAY_SKIN_G = 400, TODAY_LUNGS_G = 400;", "const TODAY_SKIN_G = 500, TODAY_LUNGS_G = 400;"),
     ('the hours are named the wrong way round', "const hours = v.plantHours === 24 ? 'a day and a night' : 'the twelve hours of day';", "const hours = v.plantHours === 24 ? 'the twelve hours of day' : 'a day and a night';"),
     ('the note on what Hales prints stands under every setting', "if (v.plantOz === HALES.plantOz && v.plantHours === 12 &&", "if (true || v.plantOz === HALES.plantOz && v.plantHours === 12 &&"),
     ('the book is said to print 1/163', "prints 1/165, and calls 165 to 50", "prints 1/163, and calls 165 to 50"),
     ('tenths are cut off, not rounded', "const r = Math.round(x * 10) / 10; return", "const r = Math.floor(x * 10) / 10; return"),
     ('whole numbers are cut off, not rounded', "function whole(x) { return String(Math.round(x)); }", "function whole(x) { return String(Math.floor(x)); }"),
     ('the proportion is given to one place', "(Math.round(r * 100) / 100).toFixed(2)", "(Math.round(r * 10) / 10).toFixed(2)"),
     ('both bars are as long as the room', "w = Math.max(2, W * (1 / r[1]) / top);", "w = Math.max(2, W);"),
     ('the bars\' scale follows the longer bar', "return Math.max(1 / chain(HALES).manUnder, 1 / c.manUnder, 1 / c.plantUnder);", "return Math.max(1 / c.manUnder, 1 / c.plantUnder);"),
     ('the hours\' switch leaves the twenty ounces', "if (h === 24 && v.plantHours === 12 && v.plantOz === HALES.plantOz) w.plantOz = HALES.plantOz + HALES.nightOz;", ""),
     ('a book\'s title keeps its asterisks', "<i>Medicina statica Britannica</i> (1718), citing", "*Medicina statica Britannica* (1718), citing"),
     ('the picture has no line that says where it is from', "<figcaption>from the book&#8217;s own plate</figcaption>", ""),
     ('the plant\'s bar names the wrong hours', "(c.sameHours ? '24' : '12')", "(c.sameHours ? '12' : '24')"),
     ('the man\'s bar is named for twelve hours', "['the man, in 24 hours',", "['the man, in 12 hours',"),
     ('no button is ever marked', "String(same(v, C.preset(name)))", "String(false)"),
     ('a button does not fill the fields', "b.addEventListener('click', () => { v = C.preset(name); fill(); draw(); });", "b.addEventListener('click', () => { v = C.preset(name); draw(); });"),
     ('a typed figure is not taken', "v[k] = parseFloat($(k).value); draw(); }));", "draw(); }));"),
     ('the button "24 hours" sets twelve', "$('h24').addEventListener('click', () => { v = C.withHours(v, 24); fill(); draw(); });", "$('h24').addEventListener('click', () => { v = C.withHours(v, 12); fill(); draw(); });"),
     ('lungs as large as the whole are reckoned with', "&& v.lungsOz < v.manOz;", "&& true;"),
     ('a bar\'s depth is given to one place', "r[2].toFixed(2) + ' millimetres deep; '", "r[2].toFixed(1) + ' millimetres deep; '"),
     ('the paragraph has the twelve-hour depth for the day and night', "depth is 1/148", "depth is 1/165"),
     ('the paragraph on today\'s man has 1.36', "as 1.26 to 1 (the last button)", "as 1.36 to 1 (the last button)"),
     ('the paragraph counts 50 sums', "I did 51 of them again", "I did 50 of them again"),
     ('a row of the sums is missing from the fold', "<tr><td>12</td><td>4 pounds 10 ounces are 74 ounces</td><td>74</td><td>74</td><td>holds</td></tr>", ""),
     ('the paragraph on today\'s man does not say the hours are equal', "With those, in equal hours, the man", "With those, the man"),
     ('the apple tree\'s 1/104 is said to hold', "<td>104</td><td>102.5</td><td><b>no</b></td>", "<td>104</td><td>102.5</td><td>holds</td>"),
     ('the engraving has no words for a reader that cannot see it', 'alt="An engraving of 1727: a sunflower with one open flower and four buds, growing in a garden pot whose top is covered with a plate of lead; a narrow glass tube and a short stopped pipe stand in the cover."', 'alt="a plant"'),
     ('the description does not say that no person reviewed it', 'Written by an AI; reviewed by no person.">', 'Written by an AI.">'),
     ('the engraving pushes the buttons off the first screen', "#platefig{float:right;width:4.7rem;", "#platefig{float:right;width:12rem;"),
     ('the tables\' cells are set in one line', ".narrow table{font-size:.8rem;", ".narrow table{white-space:nowrap;font-size:.8rem;"),
     ('the dark scheme is black', "--bg:#1a1a19", "--bg:#000000"),
     ('the fold gives the sheet eleven held', "10 of the 12 held, though", "11 of the 12 held, though"),
     ('the heading says his surface is both faces', "looks too large for one face of it, by two times or more. He may well have counted both faces; a slip in his count would fit too.", "is both of its faces."),
     ('the sentence is not read out when it changes', 'id="say" aria-live="polite"', 'id="say"'),
     ('the slip\'s proportion is given as 1.74', "as 0.74 to 1 (type 1404 in place", "as 1.74 to 1 (type 1404 in place"),
     ('the foot links a file that is not there', 'href="README.md"', 'href="READ.md"'),
     ('the title is another', "<h1>A sunflower weighed, 1724</h1>", "<h1>A sunflower, weighed</h1>")]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
same = [n for n, a, b in F if a == b]; assert not same, same
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-hales.js', f], capture_output=True, text=True, env=env, timeout=300); out = r.stdout
    except subprocess.TimeoutExpired as e: out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
    return re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', out), out
C = [('as built', t), ('with a comment at its end', t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))]; assert C[1][1] != t
jobs = [('broken-%02d' % (i + 1), t.replace(a, b)) for i, (n, a, b) in enumerate(F)] + [('control-%d' % (j + 1), c[1]) for j, c in enumerate(C)]
with ThreadPoolExecutor(W) as ex: res = list(ex.map(run, jobs))
good = 0
for i, (name, a, b) in enumerate(F):
    m, out = res[i]; ok = (not m) or int(m.group(2)) > 0; good += ok; first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')[:150]
    print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'the test did not reach its last line', first), flush=True)
for j, (name, _) in enumerate(C):
    m, out = res[len(F) + j]; ok = bool(m) and int(m.group(2)) == 0; good += ok; print('%s  control %d (unbroken, %s): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, name, m.group(0) if m else 'no last line'), flush=True)
    if not ok: print('\n'.join(l for l in out.split('\n') if l.startswith(('FAILED', '  ')))[:1500])
print('BROKEN COPIES: %d faults and %d controls; %d did as they should' % (len(F), len(C), good)); sys.exit(0 if good == len(F) + len(C) else 1)
