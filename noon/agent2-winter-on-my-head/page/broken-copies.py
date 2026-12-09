"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../winter.html; with "draft" ../winter-draft.html), each
broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must
pass; the last line says how many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before
anything is run).  The copies stand in a scratch folder with the pictures and the test's tables beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/hugo/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['4'])[0])
t = open(U + ('winter-draft.html' if draft else 'winter.html'), encoding='utf-8').read(); T = '/home/agent2/hugo-data/broken/'; os.makedirs(T + 'page', exist_ok=True)
for f in ('numbers.json', 'print-1879.png', 'print-1876.png', 'print-1891.png', 'print-1876-heading.png', 'page/core.js', 'page/data.js', 'page/points-words.json'): shutil.copyfile(U + f, T + f)
F = [('what the French has for "heart" is another word', "const FRENCH_HAS = { 5: '(nothing)', 11: 'soul' };", "const FRENCH_HAS = { 5: '(nothing)', 11: 'mind' };"),
     ('another word is called not in the French', 'const WRONG = [5, 11];', 'const WRONG = [5, 10];'),
     ('one right word counts as both', "if (hit.length === 2) return { found: 2, text: 'Both right. ' + SAID };", "if (hit.length >= 1) return { found: 2, text: 'Both right. ' + SAID };"),
     ('the line as it goes around has "and" in it', "'head,', 'but', 'eternal',", "'head,', 'and', 'eternal',"),
     ('the French word is given as another', 'its spring is in the soul (“âme”)', 'its spring is in the soul (“cœur”)'),
     ('"Show me" does nothing', "if (!done) finish(null); });", "if (done) finish(null); });"),
     ('a second tap does not take a word back', "if (picks.includes(i)) picks = picks.filter(x => x !== i); else picks.push(i);", "picks.push(i);"),
     ('the first dated number is a century late', 'const SCANS = {"and": [[1877, "Friends\' Intelligencer"]', 'const SCANS = {"and": [[1977, "Friends\' Intelligencer"]'),
     ('the numbers with "but" are not drawn', '"but": [[1895, ', '"but": [], "but2": [[1895, '),
     ('the colours are changed over', "fill: which === 'and' ? 'var(--s1)' : 'var(--s2)', class: 'dot '", "fill: which === 'and' ? 'var(--s2)' : 'var(--s1)', class: 'dot '"),
     ('the dots with "and" hang below the years', "cy: dir < 0 ? axisTop - 4 - G.r - j * G.step : axisBot + 4 + G.r + j * G.step", "cy: dir > 0 ? axisTop - 4 - G.r - j * G.step : axisBot + 4 + G.r + j * G.step"),
     ('the dots sit on one another', 'r: 4.2, step: 9.4, top: 16', 'r: 4.2, step: 7, top: 16'),
     ('a stack says one number too few', "return { head: d + 's, ' + NAME[which] + ': ' + numbers(list.length) + '.',", "return { head: d + 's, ' + NAME[which] + ': ' + numbers(list.length - 1) + '.',"),
     ('a stack\'s titles are another stack\'s', "const by = {}; list.forEach(r => { by[r[1]] = (by[r[1]] || 0) + 1; });", "const by = {}; list.slice(1).forEach(r => { by[r[1]] = (by[r[1]] || 0) + 1; });"),
     ('the sentence under the chart counts from the wrong decade', "aFrom = a.filter(y => y >= turn.d).length,", "aFrom = a.filter(y => y > turn.d).length,"),
     ('the Tribune is said to have printed it on the day of the copy', 'that the New-York Tribune printed on 10 January 1876', 'that the New-York Tribune printed on 16 January 1876'),
     ('the dinner is dated without doubt', 'I do not know when it was.', 'It was on 31 October 1875.'),
     ('the Tribune\'s picture is described with "but"', 'alt="The print: Winter is on my head and eternal Spring is in my heart."', 'alt="The print: Winter is on my head, but eternal Spring is in my heart."'),
     ('the picture of 1879 is not there', 'src="print-1879.png"', 'src="print-1880.png"'),
     ('a row of the fold\'s table is one short', '<tr><td>1890s</td><td>30</td><td>3</td><td></td></tr>', '<tr><td>1890s</td><td>29</td><td>3</td><td></td></tr>'),
     ('the change is laid on the translator', 'and I do not know what that letter had, nor who put the letter into English or from what', 'and the translator changed both words'),
     ('the oldest print seen is called the first print', 'It is the oldest print of the line that I have seen in any language.', 'It is the first print of the line.'),
     ('Hugo\'s own works are said to have been searched', 'I searched no edition of his works', 'I searched every edition of his works'),
     ('the memoirs are given another date', 'under another date, January 1874', 'under another date, January 1875'),
     ('the count of places is another', 'It found the line’s first five words in 1,102 places.', 'It found the line’s first five words in 1,202 places.'),
     ('the letter is said to have waited sixty days', '70 days after a first of November 1875', '60 days after a first of November 1875'),
     ('the copy is said to have come a day later', 'Six days later The New Orleans Democrat', 'One day later The New Orleans Democrat'),
     ('the Ontario paper is called The Tribune', '"The Tribune (Deseronto, Ontario)"', '"The Tribune"'),
     ('the fold dates the dinner flatly', 'Taken at its word, with 1875 for the year it does not print, the letter puts the dinner on 31 October 1875.', 'That points to a dinner on 31 October 1875.'),
     ('Hugo is said not to have written it down', 'The oldest prints give the line as Houssaye’s account, not as anything Hugo wrote.', 'Hugo did not write this down; Houssaye did.'),
     ('the wrongly doubted word stays marked after the answer', "b.disabled = true; b.setAttribute('aria-pressed', 'false');", 'b.disabled = true;'),
     ('the line that says what the frames are stays hidden', "$('frames').hidden = false; ", ''),
     ('the years are not written under the stacks', "svg.appendChild(el('text', { x: cx, y: axisTop + 14, 'text-anchor': 'middle', class: 'tick' }, String(s.d)));", ''),
     ('the correspondent\'s letter is forgotten', 'I do not know what word that letter had, nor who put it into English', 'so “heart” is the translator’s word'),
     ('the book of 1881 is said without its doubt', 'A book with a copyright line of 1881 has it in the machine’s reading of its scan', 'A book of 1881 has it'),
     ('the biographer is made to vouch for the winter line', 'its author says of the speech’s first sentence (to believe in God is to believe in everything), not of the line about winter, that he had heard it many times', 'its author says that he had himself often heard Hugo say its opening words'),
     ('the chart\'s sentence leaves a decade out', "const between = st.filter(s => s.d >= fb.d && s.d < turn.d)", "const between = st.filter(s => s.d === fb.d)"),
     ('the answer does not say what the first English had', ' The oldest English print has “and” and “heart”.', ''),
     ('the words are low to tap', '.line button{font-size:1.15rem;padding:.3rem .5rem;min-width:2.75rem;', '.line button{font-size:1.15rem;padding:.3rem .5rem;min-height:1.5rem;min-width:2.75rem;'),
     ('the page is too wide for a phone', '.room{min-height:3.2rem}', '.room{min-height:3.2rem;min-width:30rem}'),
     ('the dark has a light ground', '--line:#3a3935;--bg:#1a1a19;', '--line:#3a3935;--bg:#fcfcfb;'),
     ('a stack cannot be reached by keyboard', "class: 'hit', tabindex: 0, role: 'button',", "class: 'hit', role: 'button',"),
     ('a tap on a stack says nothing', "hit.addEventListener('click', () => { tell(); $('tip').scrollIntoView({ block: 'nearest' }); }); hit.addEventListener('mouseenter', tell); hit.addEventListener('focus', tell);", "")]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-winter.js', f], capture_output=True, text=True, env=env, timeout=600); out = r.stdout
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
