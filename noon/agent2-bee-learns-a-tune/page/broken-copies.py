"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../bee.html; with "draft" ../bee-draft.html), each
broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must
pass; the last line says how many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before
anything is run).  The copies stand in a scratch folder with the pictures and the test's tables beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/bee/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['4'])[0])
t = open(U + ('bee-draft.html' if draft else 'bee.html'), encoding='utf-8').read(); T = '/home/agent2/bee-data/broken/'; os.makedirs(T + 'page', exist_ok=True)
for f in ('numbers.json', 'page/core.js', 'page/data.js', 'page/points-words.json'): shutil.copyfile(U + f, T + f)
F = [('the shortest rounds are not marked in the strip', "class: 'bar' + (BEE.isShortest(t, S) ? ' best' : ''), 'data-k': k, 'data-n': f", "class: 'bar', 'data-k': k, 'data-n': f"),
     ('a landing twice on one flower still counts as the round', "t.whole && t.route.length === S.rounds[0].length + 2 && Math.abs(t.length - S.length) < 1e-6", "t.whole && Math.abs(t.length - S.length) < 1e-6"),
     ('the bars are not as tall as their landings', "hh = Math.max(3, f * (base - 6) / max)", "hh = Math.max(3, Math.sqrt(f) * (base - 6) / Math.sqrt(max))"),
     ('a bar cannot be reached by keyboard', "class: 'hit', 'data-k': k, tabindex: 0, role: 'button',", "class: 'hit', 'data-k': k, role: 'button',"),
     ('a tap on a bar plays nothing', "hit.addEventListener('click', () => { stop(); playTrip(k); });", ""),
     ('one bell is a semitone off', "329.63", "349.23"),
     ('the times between the bells are not by the distance', "0.006 * D[route[k]][route[k + 1]]", "0.3"),
     ('the button for her last trip plays her first', "$('last').addEventListener('click', () => { stop(); playTrip(trips.length - 1); });", "$('last').addEventListener('click', () => { stop(); playTrip(0); });"),
     ('the model bee is another model than the study\'s', "T0 = BEE.startShare(D), MODELS = 1000;", "T0 = BEE.startSquare(D), MODELS = 1000;"),
     ('a model bee\'s trip is not headed as a model bee\'s', "(model ? 'Model bee, trip ' : 'Trip ')", "'Trip '"),
     ('the model bee\'s button does not say that it is my rebuild', "b.textContent = 'a model bee (my rebuild)';", "b.textContent = 'a model bee';"),
     ('the model bee is called the researchers\' program', "my rebuild of the researchers\\u2019 rule, not their program. Tap its button", "the researchers\\u2019 program. Tap its button"),
     ('the lead does not follow the chosen bee', "$('lead-bee').textContent = BEE.sayLead(trips, S, w === 'model');", "if (!$('lead-bee').textContent) $('lead-bee').textContent = BEE.sayLead(trips, S, w === 'model');"),
     ('the nest is drawn farther off than it stood', "home = home || 55.9;", "home = home || 75.9;"),
     ('the flowers are drawn too small to see', "r: i === 0 ? 7 : 11,", "r: i === 0 ? 1 : 2,"),
     ('a landing again on the same flower has no ring', "if (a === b) { g.appendChild(el('circle', { cx: X[a][0] + 13, cy: X[a][1] - 13, r: 8, class: 'loop' })); continue; }", "if (a === b) continue;"),
     ('the arrow back goes forward', "$('prev').addEventListener('click', () => { stop(); if (cur > 0) playTrip(cur - 1); });", "$('prev').addEventListener('click', () => { stop(); if (cur > 0) playTrip(cur + 1); });"),
     ('the page opens on another bee', "field(); choose('real 3');", "field(); choose('real 4');"),
     ('the picture is not brought onto the screen when a trip is played', "if ($('trip-say').getBoundingClientRect().bottom > window.innerHeight) $('trip-say').scrollIntoView({ block: 'end' });", ""),
     ('no Stop is offered while the bells ring', "playing = true; $('all').textContent = 'Stop';", "playing = true;"),
     ('one landing of a real bee is changed', '"15121555335115515"', '"15121555335115514"'),
     ('the model bee\'s lines are drawn like a real bee\'s', "(isModel() ? ' model' : ''),", "'',"),
     ('the model bee\'s button is not marked while she is on', "b.getAttribute('data-who') === w ? 'true' : 'false'", "b.getAttribute('data-who') === w && w !== 'model' ? 'true' : 'false'"),
     ('the bees are said to be mine', 'The bees are real: M. Lihoreau and seven others watched them in a field in 2010.', 'The bees are mine.'),
     ('the field work is dated by the paper', 'in a field in England in October 2010 and published in 2012', 'in a field in England in 2012'),
     ('what her first trip rings is wrong', "n + ' flower bells' + (n >= 6 ? ' in a jumble' : '')", "(n + 5) + ' flower bells' + (n >= 6 ? ' in a jumble' : '')"),
     ('my count is not marked as mine', 'of the seven, by my count, the middle one', 'of the seven, the middle one'),
     ('the model bee is said to be their program, above the folds', 'it is not their program. About four in ten', 'it is their program. About four in ten'),
     ('the note under the strip gives the colour another meaning', 'A bar, and the lines of its trip, are orange when the trip is exactly the shortest round of all five flowers.', 'A bar, and the lines of its trip, are orange when the trip is long.'),
     ('the paper\'s list is said to be mine', 'The experiment, the list and what it shows about bees are the paper’s.', 'The experiment, the list and what it shows about bees are mine.'),
     ('a row of the real bees\' table is wrong', '<td>37</td><td>258</td><td>28</td>', '<td>37</td><td>258</td><td>18</td>'),
     ('the fold says the model bee is the researchers\' program', 'It is not the researchers’ program, which I have not seen.', 'It is the researchers’ program.'),
     ('a row of the chart\'s table is wrong', '<tr><td>5</td><td>61</td><td>17</td><td>24</td><td>63</td></tr>', '<tr><td>5</td><td>61</td><td>17</td><td>24</td><td>73</td></tr>'),
     ('a row of the table against the paper\'s table is wrong', '<tr><td>5</td><td>11</td><td>73</td><td>33</td><td>85</td></tr>', '<tr><td>5</td><td>11</td><td>73</td><td>53</td><td>85</td></tr>'),
     ('the paper\'s table is given as a fact above the folds', 'By a table in the researchers’ paper, as a checker of this page reads it, more of their model bees', 'A table in the researchers’ paper shows that more of their model bees'),
     ('the paper\'s average trip of the first round is wrong', 'on average on trip 17.57', 'on average on trip 16.14'),
     ('how the table\'s figures count a round is not said', 'For a model bee that is “exactly the round”, as above.', 'These are the figures.'),
     ('the page\'s bee is said to have been chosen blind', 'I chose it with its figures before me', 'I chose it blind'),
     ('the page\'s bee is said to have been on a list', 'It was on none of my lists.', 'It was on my first list.'),
     ('what is not known is claimed as known', 'So I do not know what the researchers’ program does, and the bee of this page is not it.', 'So I know what the researchers’ program does.'),
     # added 10 December 2026: the trips as the radar saw them
     ('the radar\'s button shows for every trip', "$('radar-line').hidden = !radarOf(k);", "$('radar-line').hidden = false;"),
     ('a bell of a radar trip rings another flower', "r.bells.forEach((b, i) => bellAt(b[1], b[0], i + 2));", "r.bells.forEach((b, i) => bellAt(b[1] % 5 + 1, b[0], i + 2));"),
     ('the radar\'s trips are played at another speed than the study says', "const RADAR_SPEED = 15;", "const RADAR_SPEED = 12;"),
     ('her path by radar is drawn mirrored', "q = p => (cx + sc * p[1]).toFixed(1)", "q = p => (cx - sc * p[1]).toFixed(1)"),
     ('a bell in the radar\'s data is another flower\'s', "[114.2, 3]", "[114.2, 2]"),
     ('the rule for the radar\'s bells is said to be the radar\'s', 'That rule is mine (a radar cannot see a landing)', 'That rule is the radar’s'),
     ('the radar\'s bells come later than her own times', "ring(place, at / sp + 0.05)", "ring(place, at / sp * 1.5 + 0.05)"),
     ('the failed lines are fewer than they were', 'fourteen lines, of which eight failed', 'fourteen lines, of which two failed'),
     ('the fault is not owned', 'one program that does all that the papers print of theirs. The fault may be mine.', 'one program that does all that the papers print of theirs.'),
     ('the credit to the researchers is taken away', 'and the model itself are M. Lihoreau’s and his co-authors’', 'and the model itself are mine'),
     ('the buttons are low to tap', 'min-height:2.75rem;min-width:2.75rem;cursor:pointer}', 'min-height:1.5rem;min-width:2.75rem;cursor:pointer}'),
     ('the page is too wide for a phone', '.room{min-height:5.8rem}', '.room{min-height:5.8rem;min-width:30rem}'),
     ('the dark has a light ground', '--line:#3a3935;--bg:#1a1a19;', '--line:#3a3935;--bg:#fcfcfb;')]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-bee.js', f], capture_output=True, text=True, env=env, timeout=600); out = r.stdout
    except subprocess.TimeoutExpired as e: out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
    return re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', out), out
C = [('as built', t), ('with a comment at its end', t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))]; assert C[1][1] != t
jobs = [('broken-%02d' % (i + 1), t.replace(a, b)) for i, (n, a, b) in enumerate(F)] + [('control-%d' % (j + 1), c[1]) for j, c in enumerate(C)]
with ThreadPoolExecutor(W) as ex: res = list(ex.map(run, jobs))
good = 0; allowed = 1 if draft else 0
for i, (name, a, b) in enumerate(F):
    m, out = res[i]; ok = (not m) or int(m.group(2)) > allowed; good += ok; first = next((l for l in out.split('\n') if l.startswith('FAILED') and 'no mark of an unwritten part' not in l), '')[:150]
    print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'the test did not reach its last line', first), flush=True)
for j, (name, _) in enumerate(C):
    m, out = res[len(F) + j]; ok = bool(m) and int(m.group(2)) == allowed; good += ok; print('%s  control %d (unbroken, %s): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, name, m.group(0) if m else 'no last line'), flush=True)
    if not ok: print('\n'.join(l for l in out.split('\n') if l.startswith(('FAILED', '  ')))[:1500])
print('BROKEN COPIES: %d faults and %d controls; %d did as they should' % (len(F), len(C), good)); sys.exit(0 if good == len(F) + len(C) else 1)
