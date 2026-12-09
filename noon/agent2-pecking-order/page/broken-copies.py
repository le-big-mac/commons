"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../peck.html; with "draft" ../peck-draft.html), each
broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must
pass; the last line says how many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before
anything is run).  The copies stand in a scratch folder with the pictures and the test's tables beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/peck/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['4'])[0])
t = open(U + ('peck-draft.html' if draft else 'peck.html'), encoding='utf-8').read(); T = '/home/agent2/peck-data/broken/'; os.makedirs(T + 'page', exist_ok=True)
for f in ('numbers.json', 'page/core.js', 'page/data.js', 'page/points-words.json'): shutil.copyfile(U + f, T + f)
F = [('the right guess is another', "if (v === 2) return { right: 'yes'", "if (v === 8) return { right: 'yes'"),
     ('another guess is framed as the answer', "if (+x.getAttribute('data-v') === 2) x.classList.add('answer');", "if (+x.getAttribute('data-v') === 8) x.classList.add('answer');"),
     ('the first bar is ten groups short', '"bins": [124, ', '"bins": [114, '),
     ('the small bars are drawn twice as tall', "const x = x0(i), h = Math.max(v * k, v ? 2 : 0);", "const x = x0(i), h = Math.max(v * k * (i > 4 ? 2 : 1), v ? 2 : 0);"),
     ('the first bar does not stand apart', 'gap0 = 10, gapc = 6,', 'gap0 = 0, gapc = 6,'),
     ('the mark of coin tosses stands in the middle', 'const xc = x0(1) + 10 * bw + gapc;', 'const xc = x0(1) + 5 * bw + gapc;'),
     ('the mark of coin tosses touches the last bar', 'gap0 = 10, gapc = 6,', 'gap0 = 16, gapc = 0,'),
     ('a short bar carries no number', "svg.appendChild(el('text', { x: x + bw / 2, y: base - h - 4, 'text-anchor': 'middle', class: 'val num', 'data-k': i }, String(v)));", "if (v >= 20) svg.appendChild(el('text', { x: x + bw / 2, y: base - h - 4, 'text-anchor': 'middle', class: 'val num', 'data-k': i }, String(v)));"),
     ('the frame of a tapped bar is as tall as the picture', "band.setAttribute('y', base - h - 16); band.setAttribute('height', h + 16);", ""),
     ('a 0 stands beside "none" under the bars', "[5, 10, 15, 20].forEach(t =>", "[0, 5, 10, 15, 20].forEach(t =>"),
     ('every bar says the first bar\'s words', "const say = PECK.sayBar(i, DATA), hit", "const say = PECK.sayBar(0, DATA), hit"),
     ('a bar cannot be reached by keyboard', "class: 'hit', tabindex: 0, role: 'button',", "class: 'hit', role: 'button',"),
     ('a tap on a bar says nothing', "hit.addEventListener('click', () => { tell(); $('tip').scrollIntoView({ block: 'nearest' }); }); hit.addEventListener('mouseenter', tell); hit.addEventListener('focus', tell);", ""),
     ('the sentence under the bars counts wrongly', "' have no circle at all, and ' + D.bins[1] + ' more", "' have no circle at all, and ' + (D.bins[0] + D.bins[1]) + ' more"),
     ('the answer says again that no group is as crooked as coin tosses', "' groups have no circle at all. None reaches the 25 that coin tosses give on average, but about one group in ten has too few trios, or stands too near 25, for this count to tell it from coin tosses.';", "' groups have no circle at all, and none is as crooked as coin tosses.';"),
     ('the answer puts the doubtful groups at the crooked end again', "None reaches the 25 that coin tosses give on average, but about one group in ten has too few trios, or stands too near 25, for this count to tell it from coin tosses.';", "At the other end, about one group in ten cannot be told from coin tosses by this count, though none reaches the 25 that coin tosses give on average.';"),
     ('a wrong guess is not told which guess is nearest', "const NEAREST = 'The nearest guess is \\u201cabout 2\\u201d. ';", "const NEAREST = '';"),
     ('all trios together are left out of the answer', "' circles in 100 trios, and all trios taken together have ' + D.pooled + ' in 100. ' +", "' circles in 100 trios. ' +"),
     ('one peck of the flock is turned round', '["FrSl", "Pl"]', '["Pl", "FrSl"]'),
     ('the hens stand in another order', '"hens": ["Hvl", "FrSl",', '"hens": ["FrSl", "Hvl",'),
     ('a hen is said to peck one more', "b.querySelector('small').textContent = 'pecks ' + cnt;", "b.querySelector('small').textContent = 'pecks ' + (cnt + 1);"),
     ('a fourth tap does not begin a new trio', "if (pick.length === 3) { pick = [];", "if (pick.length === 4) { pick = [];"),
     ('the trios looked at are not counted', "tried.add(pick.slice().sort().join(' '));", ""),
     ('a circle is not marked', "found = true; [...box.querySelectorAll('button[aria-pressed=true]')].forEach(x => x.classList.add('circle'));", "found = true;"),
     ('coin tosses are said to give 50', '25 trios in 100 would be circles: three coins', '50 trios in 100 would be circles: three coins'),
     ('coin tosses are said to leave sixty groups straight', '(in 200 tries, at most 6)', '(in 200 tries, at most 60)'),
     ('the known thing is claimed as new', 'None of this is news to those who study animals.', 'All of this is news to those who study animals.'),
     ('the count is claimed as mine again', 'The way of counting is theirs. The adding-up over this archive’s groups is what I did; whether its makers have printed one like it, I do not know.', 'The count is mine.'),
     ('the earlier average is not set beside this archive\'s', '; the same average over this archive’s groups is 3.5.', '.'),
     ('the earlier count is said to have found 30 circles in 100', 'and found, on average over the tables, about 3 in 100 trios', 'and found, on average over the tables, about 30 in 100 trios'),
     ('the earlier count is not said to be an average over tables', 'and found, on average over the tables, about 3 in 100 trios', 'and found about 3 in 100 trios'),
     ('captive and free-ranging groups change places', '201 captive groups and 137 free-ranging ones', '137 captive groups and 201 free-ranging ones'),
     ('the mark of coin tosses does not say that 25 is an average', "'coin tosses: 25 on average'", "'coin tosses: 25'"),
     ('the archive\'s link leads elsewhere', 'href="https://github.com/DomArchive/DomArchive"', 'href="https://example.org/"'),
     ('the laboratory mice become wild', 'female laboratory mice, has', 'wild house mice, has'),
     ('two groups fewer are said to be like coin tosses', 'This count cannot tell 36 of the 338 groups from coin tosses', 'This count cannot tell 34 of the 338 groups from coin tosses'),
     ('the doubtful groups are all put among the crooked ones', '15 of those with 10 circles or more in 100 trios, 11 with fewer, and 10 with none at all', '36 of those with 10 circles or more in 100 trios, none with fewer, and none with none at all'),
     ('a group is said to look like coin tosses only when it is small', 'if it has few trios or stands near 25', 'if it is small'),
     ('the flock is called the first pecking order ever published', 'The oldest tables in the archive are from T. Schjelderup-Ebbe’s paper of 1922', 'The first pecking order ever published is in T. Schjelderup-Ebbe’s paper of 1922'),
     ('what a hen\'s label means is not said', '“Pecks 4” under a hen means that she pecks four of the others and is pecked by the other two', '“Pecks 4” under a hen is her number'),
     ('the man of 1922 is said to have missed the circle', 'I have not read the paper of 1922 and do not know what its author wrote of this circle.', 'Its author did not see this circle.'),
     ('the bars are not asked for a tap', 'Tap a bar to see what it says.', '&nbsp;'),
     ('a line is not followed by what to do next', "' Tap another hen to begin a new trio.'", "''"),
     ('the found circle is not set beside a straight line', "' others; here they peck '", "' others; here they do not peck '"),
     ('a row of the table of crooked groups is wrong', '<td>22.9</td><td>30</td>', '<td>22.9</td><td>3</td>'),
     ('the paper not read beforehand is not owned up to', 'I did not read Shizuka and McDonald’s paper of 2012', 'I read Shizuka and McDonald’s paper of 2012'),
     ('the failed expectation is listed as held', '<td>5. Free-ranging groups have a higher average than captive ones</td><td>55</td><td>no</td>', '<td>5. Free-ranging groups have a higher average than captive ones</td><td>55</td><td>yes</td>'),
     ('the expectation that held in name only is listed as held', '<td>in name only</td>', '<td>yes</td>'),
     ('how much of a group is counted is overstated', 'In half of the groups fewer than 61 in 100 of the trios could be counted', 'In half of the groups fewer than 99 in 100 of the trios could be counted'),
     ('the failed expectation is hidden', '7 came true and', '8 came true and'),
     ('a row of the fold\'s table is wrong', '<tr><td>none</td><td>124</td></tr>', '<tr><td>none</td><td>114</td></tr>'),
     ('the guesses are low to tap', '.line button{font-size:1.05rem;padding:.3rem .6rem;min-width:2.75rem;', '.line button{font-size:1.05rem;padding:.3rem .6rem;min-height:1.5rem;min-width:2.75rem;'),
     ('the page is too wide for a phone', '.room{min-height:3.2rem}', '.room{min-height:3.2rem;min-width:30rem}'),
     ('the dark has a light ground', '--line:#3a3935;--bg:#1a1a19;', '--line:#3a3935;--bg:#fcfcfb;')]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-peck.js', f], capture_output=True, text=True, env=env, timeout=600); out = r.stdout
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
