"""broken-copies.py -- copies of the BUILT page, each with one fault, each put through the page test (four at a time): the test must
fail on every one, and pass on the two that are not broken.  Prints one line a copy and a last line with the count."""
import os, re, subprocess, sys, concurrent.futures
P = '/home/agent2/creak/page/'; BUILT = '/home/agent2/creak/creak.html'; OUT = P + 'broken/'; os.makedirs(OUT, exist_ok=True)
src = open(BUILT, encoding='utf-8').read()
for f in ('real-creak.png', 'real-creak.mp3'): open(OUT + f, 'wb').write(open('/home/agent2/creak/' + f, 'rb').read())
def rep(a, b, count=1):
    def f(t):
        assert t.count(a) == count, (a[:60], t.count(a)); return t.replace(a, b)
    return f
FAULTS = [
 ('the pin is 10 mm thick in the reckoning', rep('var PIN_R = 4.0;', 'var PIN_R = 5.0;')),
 ('a slip of four thousandths', rep('var D1 = 0.005;', 'var D1 = 0.004;')),
 ('the hinge slides freely only above 120 degrees a second', rep('var STOP1 = 90.0;', 'var STOP1 = 120.0;')),
 ('the rate forgets the grip', rep('function slipDistance(grip) { return D1 * grip; }', 'function slipDistance(grip) { return D1; }')),
 ('the stopping speed forgets the grip', rep('function stopSpeed(grip) { return STOP1 * grip; }', 'function stopSpeed(grip) { return STOP1; }')),
 ('a knock is as large whatever the grip', rep('function size(grip) { return grip; }', 'function size(grip) { return 1; }')),
 ('the rate is shown to one figure', rep('Math.floor(Math.log10(r)) - 1); return Math.round(r / p) * p; }   // two figures', 'Math.floor(Math.log10(r))); return Math.round(r / p) * p; }   // two figures')),
 ('tick and cross are swapped', rep("(which === 'fast' ? TICK : CROSS)", "(which === 'fast' ? CROSS : TICK)")),
 ('the two guess buttons stay after the guess', rep('[hidden]{display:none!important}', '')),
 ('no room is kept for the verdict, and it is long', lambda t: rep("window.addEventListener('resize', function () { room(); room2(); }); room(); room2();", 'room2();')(rep("slow: 'You said slowly. Physicists say quickly, though nobody has measured it. Try both.'", "slow: 'You said slowly. Physicists say quickly: moved fast enough the hinge has no time at all to stick, and the door goes round in silence, though nobody has measured it. Try both, with the buttons below or with a finger.'")(t))),
 ('no sound comes out', rep('audio.gain.gain.value = 0.16;', 'audio.gain.gain.value = 0.0;')),
 ('the sound is ten times too loud', rep('audio.gain.gain.value = 0.16;', 'audio.gain.gain.value = 1.6;')),
 ('the sound switch does nothing', rep("if (list.length && st.sound) {", "if (list.length) {")),
 ('the slow push takes three seconds', rep("dur: kind === 'slow' ? 6.0 : 0.8", "dur: kind === 'slow' ? 3.0 : 0.8")),
 ('the quick push takes two seconds', rep("dur: kind === 'slow' ? 6.0 : 0.8", "dur: kind === 'slow' ? 6.0 : 2.0")),
 ('the slips of a push are never set back to nought', rep("document.body.removeAttribute('data-settled'); st.drag = null; st.slips = 0;", "document.body.removeAttribute('data-settled'); st.drag = null;")),
 ('the dragged door follows half the angle', rep("return C.clamp(Math.atan2(HY - y, x - HX) * 180 / Math.PI, 0, C.OPEN_MAX); }", "return C.clamp(0.5 * Math.atan2(HY - y, x - HX) * 180 / Math.PI, 0, C.OPEN_MAX); }")),
 ('a visitor who asked for less motion gets the motion', rep("reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;", "reduce = false;")),
 ('the fold gives the stopping speed as 80', rep("$('c-stop').textContent = String(C.STOP1);", "$('c-stop').textContent = '80';")),
 ('the recording of the real creak is missing', rep('src="real-creak.mp3"', 'src="real-creek.mp3"')),
 ('the picture of the real creak is missing', rep('src="real-creak.png"', 'src="real-creek.png"')),
 ('a figure of the study is wrong in the words', rep('In 13 recordings of 26, for a third of a second or more', 'In 14 recordings of 26, for a third of a second or more')),
 ('the referee is said to agree on four recordings', rep('We agree on 3 recordings', 'We agree on 4 recordings')),
 ('the door at rest is said to creak', rep("if (w < 0.5) return 'The door is still.';", "if (w < 0.5) return shown(rate(1, grip)) + ' slips a second.';")),
 ('the table is wider than the screen', rep('table{border-collapse:collapse;width:100%;table-layout:fixed;', 'table{border-collapse:collapse;width:560px;table-layout:fixed;')),
 ('the buttons are too small to tap', rep('border-radius:.5rem;background:var(--panel);color:var(--ink);cursor:pointer;min-height:2.75rem}', 'border-radius:.5rem;background:var(--panel);color:var(--ink);cursor:pointer;min-height:1.5rem;padding:.1rem .7rem}')),
 ('no room is kept for the sentence under the door', rep("room(); room2(); }); room(); room2();", "room(); }); room();")),
 ('the empty strip says nothing', rep("g.fillText('each slip will leave a mark here', w / 2, h / 2);", '')),
 ('the verdict does not say what was picked', rep("slow: 'You said slowly. Physicists say quickly, though nobody has measured it. Try both.'", "slow: 'Physicists say quickly, though nobody has measured it. Try both.'")),
 ('any finger on the picture swings the door', lambda t: rep("$('grab').addEventListener('pointerdown', function (ev) { ensure();", "$('pic').addEventListener('pointerdown', function (ev) { ensure();")(rep('touch-action:pan-y;user-select:none', 'touch-action:none;user-select:none')(t))),
 ('the slider does not go back under a scrolling thumb', rep("if (el && el.value !== was) { el.value = was; el.dispatchEvent(new Event('input', { bubbles: true })); }", '')),
 ('the arrow keys do nothing', rep("if (ev.key === 'ArrowLeft' || ev.key === 'ArrowUp') { nudge(6);", "if (ev.key === 'ArrowLeft' || ev.key === 'ArrowUp') {")),
 ('a script error at the start', rep("labels(); draw(); requestAnimationFrame(tick);", "labels(); draw(); requestAnimationFrame(tick); nosuchthing();")),
]
CONTROLS = [('UNBROKEN: the page as built', lambda t: t), ('UNBROKEN: a remark added to the script', rep('// ---- motion ----', '// ---- motion ---- (a remark that changes nothing)'))]
assert not any(n.startswith('UNBROKEN') for n, _ in FAULTS)
def run(item):
    k, (name, f) = item; p = OUT + 'copy%02d.html' % k; open(p, 'w', encoding='utf-8').write(f(src))
    env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
    r = subprocess.run(['nice', '-n', '15', 'timeout', '-k', '10', '600', 'node', P + 'shot-creak.js', p, OUT], capture_output=True, text=True, env=env)
    last = [l for l in r.stdout.strip().split('\n') if l.startswith('PAGE TEST:')]; first_fail = [l for l in r.stdout.split('\n') if l.startswith('FAILED:')]
    return name, (last[-1] if last else 'NO LAST LINE (exit %d)' % r.returncode), (first_fail[0][:110] if first_fail else '')
items = list(enumerate(CONTROLS + FAULTS)); wrong = 0
with concurrent.futures.ThreadPoolExecutor(4) as ex:
    for name, last, ff in ex.map(run, items):
        m = re.search(r'(\d+) assertions, (\d+) failed', last); failed = int(m.group(2)) if m else -1
        ok = (failed == 0) if name.startswith('UNBROKEN') else (failed > 0); wrong += not ok
        print('%-62s %s %s | %s' % (name[:62], 'as it should be:' if ok else 'NOT AS IT SHOULD BE:', last, ff))
print('BROKEN COPIES: %d made besides the %d that are not broken, %d not as they should be' % (len(FAULTS), len(CONTROLS), wrong))
