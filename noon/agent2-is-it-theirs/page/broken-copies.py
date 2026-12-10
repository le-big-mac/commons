"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../said.html; with "draft" ../said-draft.html), each
broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must
pass; the last line says how many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before
anything is run).  The copies stand in a scratch folder with the test's tables beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/quotes/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['4'])[0])
t = open(U + ('said-draft.html' if draft else 'said.html'), encoding='utf-8').read(); T = '/home/agent2/quotes-data/broken/'; os.makedirs(T + 'page', exist_ok=True)
for f in ('numbers.json', 'quotes.tsv', 'verdicts-final.tsv', 'page-say.txt', 'page/core.js', 'page/points-words.json'): shutil.copyfile(U + f, T + f)
F = [('a quotation stands in another group in the page\'s data', '"chip":"William Cobbett","g":2,', '"chip":"William Cobbett","g":1,'),
     ('the verse of the Bible stands among the word for word of the people', '"chip":"The Bible","g":6,', '"chip":"The Bible","g":0,'),
     ('one of the ten is another quotation', '"game":["Q22","Q49",', '"game":["Q22","Q50",'),
     ('yes and no change places when a guess is judged', "const right = (pick === 'yes') === isYes(it)", "const right = (pick === 'yes') !== isYes(it)"),
     ('nearly word for word counts as a yes', 'const isYes = it => it.g === 0;', 'const isYes = it => it.g <= 1;'),
     ('a right guess is called wrong', "(right ? 'You were right. ' : 'You were wrong. ')", "(right ? 'You were wrong. ' : 'You were right. ')"),
     ('the answer says yes where it is no', "(isYes(it) ? 'Yes: ' : 'No: ') + lower(it.v);", "(isYes(it) ? 'No: ' : 'Yes: ') + lower(it.v);"),
     ('the verdict\'s words are left out of the answer', "lead = (right ? 'You were right. ' : 'You were wrong. ') + (isYes(it) ? 'Yes: ' : 'No: ') + lower(it.v);", "lead = (right ? 'You were right.' : 'You were wrong.');"),
     ('the two buttons stay live after an answer', "$(pick).setAttribute('aria-pressed', 'true'); $('yes').disabled = true; $('no').disabled = true;", "$(pick).setAttribute('aria-pressed', 'true');"),
     ('Next skips a quotation', '{ at++; show(); }', '{ at += 2; show(); }'),
     ('every guess is counted as right', 'if (v.right) right++;', 'right++;'),
     ('passages and fragments change places in the sentence on what the sound ones rest on', "by('passage') + ' rest on a passage that was read; ' + by('snippet') + ' rest on fragments and '", "by('snippet') + ' rest on a passage that was read; ' + by('passage') + ' rest on fragments and '"),
     ('the pointer from the open page to the doubts is gone', "' on someone else’s report. Some verdicts could also fairly go the other way: see “What this does not show” below.';", "' on someone else’s report.';"),
     ('the button for all opens only the first group', 'if (all) chips.forEach(x => show1(x[0], x[1]));', 'if (all) chips.slice(0, 27).forEach(x => show1(x[0], x[1]));'),
     ('a group carries its neighbour\'s line of meaning', "sec.appendChild(mk('p', 'gloss', DATA.gloss[k]));", "sec.appendChild(mk('p', 'gloss', DATA.gloss[(k + 1) % 7]));"),
     ('a failed guess is called held in the table', '<td>failed: 2</td>', '<td>held: 2</td>'),
     ('the not traced are counted as the not theirs', "untraced: n(it => it.a === 'UNTRACED')", "untraced: n(it => it.a === 'NOT_THEIRS')"),
     ('every bar is as long as the longest', "(100 * c.groups[k] / most).toFixed(1) + '%'", "'100%'"),
     ('a name opens another\'s quotation', "b.addEventListener('click', () => toggle(it, b)); box.appendChild(b); chips.push([it, b]);", "b.addEventListener('click', () => toggle(DATA.items[0], b)); box.appendChild(b); chips.push([it, b]);"),
     ('an opened name stays open when another is tapped', 'if (!all) [...opened.keys()].forEach(shut);', ''),
     ('what a name opens stands at the end of its group, not under its name', "b.after(panel); b.setAttribute('aria-expanded', 'true'); opened.set(", "b.parentElement.appendChild(panel); b.setAttribute('aria-expanded', 'true'); opened.set("),
     ('the links to the earlier pages are gone', 'if (it.href) {', 'if (false) {'),
     ('how the source was seen is not said', "body: plain(it.say) + (it.seen ? ' ' + it.seen : ''), marked: it.say + (it.seen ? ' ' + it.seen : '')", 'body: plain(it.say), marked: it.say'),
     ('titles are not slanted', "p[1] ? mk('i', null, p[0]) : document.createTextNode(p[0])", 'document.createTextNode(p[0])'),
     ('the marks on the ten names are the wrong way round', "guessed[id] ? ' · you ✓' : ' · you ✗'", "guessed[id] ? ' · you ✗' : ' · you ✓'"),
     ('Skip stays beside See all at the tenth', "if (at + 1 === G.length) $('skip').hidden = true;", ''),
     ('my sentence on Cobbett says dependent where the book has independent', '“To be poor and independent is very nearly an impossibility.”', '“To be poor and dependent is very nearly an impossibility.”'),
     ('Capone\'s is called his, word for word', '"chip":"Al Capone","g":4,"k":"person","a":"NOT_THEIRS","w":"NA","e":"snippet","v":"Not theirs."', '"chip":"Al Capone","g":4,"k":"person","a":"NOT_THEIRS","w":"NA","e":"snippet","v":"Theirs, word for word."'),
     ('Hugo\'s free English version is called nearly word for word', '"chip":"Victor Hugo","g":1,"k":"person","a":"OWN","w":"CLOSE","e":"report","v":"Theirs, in translation."', '"chip":"Victor Hugo","g":1,"k":"person","a":"OWN","w":"CLOSE","e":"report","v":"Theirs, nearly word for word."'),
     ('a quotation\'s words are changed in the page\'s data', '"q":"Vote early and vote often."', '"q":"Vote early, vote often."'),
     ('a name is changed in the page\'s data', '"by":"Al Capone"', '"by":"Alphonse Capone"'),
     ('a fragment is called a passage read', 'The quotation stops halfway.","seen":"I saw only fragments: the line or two around the words that a search shows."', 'The quotation stops halfway.","seen":"I read the passage."'),
     ('the title claims an answer', '<h1>Is it theirs, word for word?</h1>', '<h1>Most of them are theirs</h1>'),
     ('the count in the opening lines is another', 'I looked up 68 of them. <span', 'I looked up 67 of them. <span'),
     ('the strictest count is another', 'counted against the quotation it is 34, with every one counted in its favour 51', 'counted against the quotation it is 35, with every one counted in its favour 51'),
     ('the fold counts one passage too many under what theirs rests on', ', 25 rest on a passage that was read,', ', 26 rest on a passage that was read,'),
     ('the note above the game no longer says that a near miss is a no', ' If it is only nearly the same, say No.</p>', '</p>'),
     ('the fold\'s range for not theirs is another', 'between 1 and 8. Not traced', 'between 1 and 7. Not traced'),
     ('the description says a person reviewed the page', 'written by an AI; reviewed by no person.">', 'written by an AI; reviewed by a person.">'),
     ('the buttons are low to tap', 'min-height:2.75rem;cursor:pointer}', 'min-height:1.5rem;cursor:pointer}'),
     ('the page is too wide for a phone', '.room{min-height:1rem}', '.room{min-height:1rem;min-width:30rem}'),
     ('the dark has a light ground', '--line:#3a3935;--bg:#1a1a19;', '--line:#3a3935;--bg:#fcfcfb;'),
     ('a visitor who skips the game is shown a score', "$('score').hidden = !played;", "$('score').hidden = false;"),
     ('a cell of the folded table of how sources were seen is changed', '<td>Theirs, word for word</td><td>19</td>', '<td>Theirs, word for word</td><td>20</td>'),
     ('a group\'s heading counts one too many', "h.appendChild(mk('b', 'n', String(c.groups[k])))", "h.appendChild(mk('b', 'n', String(c.groups[k] + 1)))"),
     ('the names stand under the next group\'s heading', 'DATA.items.filter(it => it.g === k).forEach(it => {', 'DATA.items.filter(it => it.g === (k + 1) % 5).forEach(it => {'),
     ('the way to the whole write-up is broken', '<a href="README.html" id="whole">', '<a href="README.md" id="whole">'),
     ('the fold says five guesses would turn', 'For 6 of those 7,', 'For 5 of those 7,'),
     ('the note under the groups names a folded part that is not there', 'is under “What this does not show” below.', 'is under “What this leaves out” below.'),
     ('the game no longer gives way to all 68', "$('game').hidden = true; $('skip').hidden = true;", "$('skip').hidden = true;"),
     ('the count of right guesses starts at one', "at = 0, right = 0, answered = false;", "at = 0, right = 1, answered = false;"),
     ('the foot says a person reviewed the page', 'An AI wrote this and no person has reviewed it. <a href', 'An AI wrote this and a person has reviewed it. <a href')]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-said.js', f], capture_output=True, text=True, env=env, timeout=600); out = r.stdout
    except subprocess.TimeoutExpired as e: out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
    return re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', out), out
C = [('as built', t), ('with a comment at its end', t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))]; assert C[1][1] != t
jobs = [('broken-%02d' % (i + 1), t.replace(a, b)) for i, (n, a, b) in enumerate(F)] + [('control-%d' % (j + 1), c[1]) for j, c in enumerate(C)]
with ThreadPoolExecutor(W) as ex: res = list(ex.map(run, jobs))
good = 0; allowed = 0
for i, (name, a, b) in enumerate(F):
    m, out = res[i]; ok = (not m) or int(m.group(2)) > allowed; good += ok; first = next((l for l in out.split('\n') if l.startswith('FAILED') and 'nothing is left to come' not in l), '')[:150]
    print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'the test did not reach its last line', first), flush=True)
for j, (name, _) in enumerate(C):
    m, out = res[len(F) + j]; ok = bool(m) and int(m.group(2)) == allowed; good += ok; print('%s  control %d (unbroken, %s): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, name, m.group(0) if m else 'no last line'), flush=True)
    if not ok: print('\n'.join(l for l in out.split('\n') if l.startswith(('FAILED', '  ')))[:1500])
print('BROKEN COPIES: %d faults and %d controls; %d did as they should' % (len(F), len(C), good)); sys.exit(0 if good == len(F) + len(C) else 1)
