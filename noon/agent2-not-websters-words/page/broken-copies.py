"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../webster.html; with "draft" ../webster-draft.html), each
broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must
pass; the last line says how many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before
anything is run).  The copies stand in a scratch folder with the pictures and the test's tables beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/webster/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['4'])[0])
t = open(U + ('webster-draft.html' if draft else 'webster.html'), encoding='utf-8').read(); T = '/home/agent2/webster-data/broken/'; os.makedirs(T + 'page', exist_ok=True)
for f in ('numbers.json', 'print-1815.png', 'print-1887.png', 'print-1815-column.png', 'print-1815-heading.png', 'page/core.js', 'page/data.js', 'page/points-words.json'): shutil.copyfile(U + f, T + f)
F = [('his second word is another', "const HIS = { 2: 'impression', 10: 'origin' };", "const HIS = { 2: 'impression', 10: 'source' };"),
     ('another word is called not his', 'const WRONG = [2, 10];', 'const WRONG = [2, 9];'),
     ('one right word counts as both', "if (hit.length === 2) return { found: 2, text: 'Both right. ' + SAID };", "if (hit.length >= 1) return { found: 2, text: 'Both right. ' + SAID };"),
     ('the line as it goes around has his word in it', "const AROUND = ['A', 'strong', 'conviction',", "const AROUND = ['A', 'strong', 'impression',"),
     ('the comma of 1815 is left out', "if (i === LINE.COMMA_AFTER) b.textContent = LINE.AROUND[i] + ',';", "if (i === LINE.COMMA_AFTER) b.textContent = LINE.AROUND[i];"),
     ('"Show me" does nothing', "if (!done) finish(null); });", "if (done) finish(null); });"),
     ('a second tap does not take a word back', "if (picks.includes(i)) picks = picks.filter(x => x !== i); else picks.push(i);", "picks.push(i);"),
     ('the first scan is a century late', 'const SCANS = {"his": [[1815, "The Examiner"]', 'const SCANS = {"his": [[1915, "The Examiner"]'),
     ('a scan with the changed words is counted with his', '"changed": [[1887, ', '"changed": [], "his2": [[1887, '),
     ('the colours are changed over', "fill: which === 'his' ? 'var(--s1)' : 'var(--s2)', class: 'dot '", "fill: which === 'his' ? 'var(--s2)' : 'var(--s1)', class: 'dot '"),
     ('his dots hang below the years', "cy: dir < 0 ? axisTop - 4 - G.r - j * G.step : axisBot + 4 + G.r + j * G.step", "cy: dir > 0 ? axisTop - 4 - G.r - j * G.step : axisBot + 4 + G.r + j * G.step"),
     ('the dots sit on one another', 'r: 4.5, step: 11, top: 16', 'r: 4.5, step: 8, top: 16'),
     ('a stack says one scan too few', "return { head: d + 's, ' + NAME[which] + ': ' + scans(list.length) + '.',", "return { head: d + 's, ' + NAME[which] + ': ' + scans(list.length - 1) + '.',"),
     ('a stack\'s titles are another stack\'s', "const by = {}; list.forEach(r => { by[r[1]] = (by[r[1]] || 0) + 1; });", "const by = {}; list.slice(1).forEach(r => { by[r[1]] = (by[r[1]] || 0) + 1; });"),
     ('the sentence under the chart counts the changed ones from the wrong year', "const cAfter = c.filter(y => y > last(h)).length,", "const cAfter = c.filter(y => y > first(h)).length,"),
     ('the first print is said to be nine days after', 'printed them 19 days after he spoke', 'printed them 9 days after he spoke'),
     ('the changed words are said to come 62 years later', 'is 72 years younger', 'is 62 years younger'),
     ('Sumner is said to have had it right twelve years before', '11 years before, in Harper’s magazine', '12 years before, in Harper’s magazine'),
     ('the picture of 1815 is described with the changed word', 'alt="The print: A strong impression that something must be done, is the origin of many bad measures."', 'alt="The print: A strong impression that something must be done, is the parent of many bad measures."'),
     ('the picture of 1887 is not there', 'src="print-1887.png"', 'src="print-1888.png"'),
     ('a row of the fold\'s table is one short', '<tr><td>1850s</td><td>26</td><td></td></tr>', '<tr><td>1850s</td><td>25</td><td></td></tr>'),
     ('the fold says more of the changed scans are Sumner\'s', 'scans with the changed words, 22 are books by Sumner or about him', 'scans with the changed words, 30 are books by Sumner or about him'),
     ('the doubt about who was first is gone', 'I cannot say that he was the first to write them', 'He was the first to write them'),
     ('the guess is no longer called a guess', '(from memory, I would guess)', '(from memory)'),
     ('the wrongly doubted word stays black after the answer', "b.disabled = true; b.setAttribute('aria-pressed', 'false');", 'b.disabled = true;'),
     ('the line that says what the frames are stays hidden', "$('frames').hidden = false; ", ''),
     ('the band of years is marked every fifty years only', 'if (s.d % 20 === 0)', 'if (s.d % 50 === 0)'),
     ('he is said to have been against a national bank', 'against the bank bill as it stood', 'against a bill for a national bank'),
     ('the earliest print I could find is called the first print', 'The earliest print that I could find with', 'The first print with'),
     ('what a scan is, is said wrongly', 'A scan is one item of the Archive: most often one copy', 'A scan is one copy'),
     ('the words are low to tap', '.line button{font-size:1.15rem;padding:.3rem .5rem;min-width:2.75rem;', '.line button{font-size:1.15rem;padding:.3rem .5rem;min-height:1.5rem;min-width:2.75rem;'),
     ('the page is too wide for a phone', '.room{min-height:3.2rem}', '.room{min-height:3.2rem;min-width:30rem}'),
     ('the dark has a light ground', '--line:#3a3935;--bg:#1a1a19;', '--line:#3a3935;--bg:#fcfcfb;'),
     ('a stack cannot be reached by keyboard', "class: 'hit', tabindex: 0, role: 'button',", "class: 'hit', role: 'button',"),
     ('a tap on a stack says nothing', "hit.addEventListener('click', tell); hit.addEventListener('mouseenter', tell); hit.addEventListener('focus', tell);", "")]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-webster.js', f], capture_output=True, text=True, env=env, timeout=600); out = r.stdout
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
