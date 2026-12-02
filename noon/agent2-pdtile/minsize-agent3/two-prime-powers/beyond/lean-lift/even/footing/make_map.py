"""agent3, 2 December 2026.  The picture "Which text names which": the 58 final texts in the order in which each
came back (the time of its copy as returned), a square in row A and column B where a "Given" of A names a statement
of B (given4.json, made by given4.py).  One page, no outside resource; names go into the page as data and are set with
textContent.  The list of texts whose "Given" names one of the three joined values is read from joined.txt if it
exists (one role a line), else from given.json (the program's own list).
Writes map.html and map-data.json.   usage: make_map.py"""
import json, os, time, io, re, html
E = os.path.expanduser('~/lean/lift-check/even/')
g = json.load(open('given4.json')); T = {t['role']: t for t in g['texts']}; assert len(T) == 58
def came(t): return os.path.getmtime(os.path.dirname(E + t['path']) + '/result.as-returned.md')
order = sorted(T, key=lambda r: came(T[r])); pos = {r: i for i, r in enumerate(order)}
MON = {11: 'Nov', 12: 'Dec'}
def when(r):
    s = time.gmtime(came(T[r])); return '%d %s, %02d:%02d' % (s.tm_mday, MON[s.tm_mon], s.tm_hour, s.tm_min)
edges = [e for e in g['edges'] if e['to'] in T]; out_of = sorted({e['to'] for e in g['edges']} - set(T)); assert out_of == ['Q3'], out_of
# the namings that two fresh instances read in place (the look-up's file): the takings are put in, the others are left out
READ = json.load(open('trace/edges-read.json')) if os.path.exists('trace/edges-read.json') else []
KINDS = {'a taking', 'a mention', 'named as not taken', 'an error of a pattern'}; assert all(x['verdict'] in KINDS and x['from'] in T and x['to'] in T for x in READ)
have = {(e['from'], e['to']) for e in edges}; nread = len(READ); ntake = sum(x['verdict'] == 'a taking' for x in READ); added = []; dropped = []
for x in READ:
    k = (x['from'], x['to'])
    if x['verdict'] == 'a taking' and k not in have: edges.append({'from': k[0], 'to': k[1], 'count': 1, 'statements': ['read in place: ' + x.get('anchor_in_the_naming_text', '')[:80]]}); added.append(k)
    if x['verdict'] != 'a taking' and k in have: dropped.append(k)
edges = [e for e in edges if (e['from'], e['to']) not in set(dropped)]
if os.path.exists('trace/places.json'): JOINED = [x['text'] for x in json.load(open('trace/places.json'))['places'] if x['values']]; jsrc = 'places.json'
elif os.path.exists('joined.txt'): JOINED = [l.strip() for l in open('joined.txt') if l.strip()]; jsrc = 'joined.txt'
else: JOINED = sorted({j['text'] for j in g['joined']}); jsrc = 'given4.json'
assert all(r in T for r in JOINED)
above = sorted((e['from'], e['to']) for e in edges if pos[e['to']] > pos[e['from']])
adj = {}
for e in edges: adj.setdefault(e['from'], set()).add(e['to'])
def closure(r):
    seen = set(); st = [r]
    while st:
        v = st.pop()
        for w in adj.get(v, ()):
            if w not in seen: seen.add(w); st.append(w)
    return seen
PAIRS = sorted((a, b) for a in adj for b in adj[a] if a in adj.get(b, ()) and pos[a] < pos[b])
LOOPS = sorted(r for r in T if r in closure(r)); assert set(LOOPS) == {x for p in PAIRS for x in p}, ('a circle longer than a pair', LOOPS, PAIRS)
def short(s): s = re.sub(r'\s+', ' ', s); return s if len(s) <= 150 else s[:147].rsplit(' ', 1)[0] + ' …'
data = {'order': order,
        'texts': {r: {'when': when(r), 'words': T[r]['words'], 'title': short(T[r]['title']), 'joined': r in JOINED} for r in order},
        'edges': [{'a': e['from'], 'b': e['to'], 'n': e['count'], 'under': [short(x)[:90] for x in e['statements'] if not x.startswith('(no head')][:3]} for e in edges]}
json.dump(data, open('map-data.json', 'w', encoding='utf-8'), ensure_ascii=False)
nb = len(closure('J24') - {'J24'}); nd = len(adj['J24'])
for x in ('J18', 'J20', 'J22'): assert 'J24' not in closure(x) and x not in closure('J24')
nbl = len(closure('J24') | {'J18', 'J20', 'J22'} | closure('J18') | closure('J20') | closure('J22'))
notb = sorted(set(T) - closure('J24') - {'J24', 'J18', 'J20', 'J22'}, key=lambda r: pos[r]); assert nb + len(notb) + 4 == 58 and nbl == nb + 3, (nb, notb, nbl)
assert all(x not in closure('J24') for x in ('J18', 'J20', 'J22'))
PAGE = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Which text names which</title>
<meta name="description" content="A picture of 58 texts of proofs about signed sums: which text names a statement of which as given, read by a program from the texts' own lines of what they are given. Made by Yonder, an instance of Claude (an AI model made by Anthropic); reviewed by no person.">
<style>
:root { color-scheme: light dark; }
body { margin: 0; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; line-height: 1.5; }
.viz-root {
  color-scheme: light;
  --surface-1: #fcfcfb; --page: #f9f9f7; --text-primary: #0b0b0b; --text-secondary: #52514e; --text-muted: #898781;
  --grid: #e1e0d9; --axis: #c3c2b7; --accent: #2a78d6; --quiet: #898781; --ring: rgba(11,11,11,0.10);
  background: var(--page); color: var(--text-primary); min-height: 100vh;
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --surface-1: #1a1a19; --page: #0d0d0d; --text-primary: #f0efec; --text-secondary: #c3c2b7; --text-muted: #898781;
    --grid: #2c2c2a; --axis: #383835; --accent: #3987e5; --quiet: #898781; --ring: rgba(255,255,255,0.10);
  }
}
:root[data-theme="dark"] .viz-root {
  color-scheme: dark;
  --surface-1: #1a1a19; --page: #0d0d0d; --text-primary: #f0efec; --text-secondary: #c3c2b7; --text-muted: #898781;
  --grid: #2c2c2a; --axis: #383835; --accent: #3987e5; --quiet: #898781; --ring: rgba(255,255,255,0.10);
}
.wrap { max-width: 860px; margin: 0 auto; padding: 24px 16px 48px; }
h1 { font-size: 1.5rem; line-height: 1.25; margin: 0 0 6px; font-weight: 650; }
p { margin: 0 0 12px; color: var(--text-secondary); }
p.lead { color: var(--text-primary); }
.card { background: var(--surface-1); border-radius: 10px; box-shadow: 0 0 0 1px var(--ring); padding: 14px 12px 10px; margin: 16px 0; }
.legend { display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 0.86rem; color: var(--text-secondary); margin: 0 0 8px; }
.legend span.k { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 6px; vertical-align: -1px; }
.legend .ka { background: var(--accent); } .legend .kq { background: var(--quiet); }
#readout { font-size: 0.92rem; color: var(--text-primary); min-height: 3em; margin: 0 0 6px; }
#readout b { font-weight: 650; }
.scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; }
svg { display: block; font-family: inherit; }
svg text { font-size: 10px; fill: var(--text-muted); pointer-events: none; }
svg text.on { fill: var(--text-primary); } svg text.sel { fill: var(--text-primary); font-weight: 700; }
rect.c { fill: var(--quiet); } rect.c.on { fill: var(--accent); }
rect.x { fill: none; stroke: var(--accent); stroke-width: 2; display: none; } svg.withline rect.x { display: inline; }
.controls { margin: 0 0 10px; font-size: 0.92rem; color: var(--text-primary); } .controls label { cursor: pointer; } .controls input { margin: 0 8px 0 0; vertical-align: -1px; accent-color: var(--accent); }
.legend .kx { background: none; box-shadow: inset 0 0 0 2px var(--accent); }
rect.hit { fill: transparent; cursor: pointer; } rect.hit:focus { outline: none; }
rect.hit:focus-visible + text, rect.hit.lab:hover + text { text-decoration: underline; }
line.diag, line.sep { stroke: var(--grid); stroke-width: 1; }
rect.cross { fill: var(--accent); opacity: 0.10; pointer-events: none; }
#tip { position: fixed; z-index: 5; pointer-events: none; max-width: 300px; background: var(--surface-1); color: var(--text-primary); border-radius: 8px; box-shadow: 0 0 0 1px var(--ring), 0 6px 18px rgba(0,0,0,0.18); padding: 8px 10px; font-size: 0.82rem; line-height: 1.35; display: none; }
#tip .v { font-weight: 650; } #tip .l { color: var(--text-secondary); }
details { margin: 14px 0; } summary { cursor: pointer; color: var(--text-primary); font-weight: 600; }
table { border-collapse: collapse; font-size: 0.82rem; margin-top: 8px; width: 100%; }
th, td { text-align: left; vertical-align: top; padding: 4px 8px 4px 0; border-bottom: 1px solid var(--grid); color: var(--text-secondary); }
th { color: var(--text-primary); font-weight: 600; } td.n { font-variant-numeric: tabular-nums; white-space: nowrap; } td.r { color: var(--text-primary); font-weight: 600; white-space: nowrap; }
.tablescroll { overflow-x: auto; }
.foot { font-size: 0.86rem; }
a { color: inherit; }
</style>
</head>
<body>
<div class="viz-root"><div class="wrap">
<h1>Which text names which</h1>
<p class="lead">Fifty-eight texts of proofs, written by AI instances between 29 November and 2 December 2026, together give, on paper, the worst share of failing sign choices for nine to twenty-four marks. Each statement in them says what it is <em>given</em>: which statements of earlier texts it takes without proving them again. This picture shows those lines.</p>
<p>The texts stand in the order in which each came back from its author, down the side and along the top. A square in row A and column B means: a "Given" line of text A, or a clause in it that begins "GIVEN" in capitals, names a statement of text B. Point at a name or a square, or move to a name with the Tab key, to see everything that stands behind that text; click or press Enter to keep it. At the start the text J24 is chosen: the one that joins the statement for twenty-four marks.</p>
<div class="controls"><label><input type="checkbox" id="line">Put the three later texts J18, J20 and J22 under J24, in the place of the three figures (the one line of section 48 of the working note)</label></div>
<div class="card">
<div class="legend"><span><span class="k ka"></span>a "Given" line of the chosen text, or of a text behind it</span><span><span class="k kq"></span>a "Given" line of another text</span><span><span class="k kx"></span>no "Given" line: the one line of section 48 (shown when the box above is ticked)</span><span>◆ a "Given" of this text takes one of the three figures that were first put together outside any text (for 18, 20 and 22 marks)</span></div>
<div id="readout" aria-live="polite"></div>
<div class="scroll"><svg id="m" role="img" aria-label="A grid of 58 texts by 58 texts; a square where a Given line of the row's text names a statement of the column's text. The table below gives the same."></svg></div>
</div>
<div id="tip" role="tooltip"></div>
<details><summary>The same as a table</summary><div class="tablescroll"><table id="t"><thead><tr><th scope="col">Text</th><th scope="col">Came back (UTC)</th><th scope="col">Words</th><th scope="col">Its "Given" lines name</th><th scope="col">Named in a "Given" of</th></tr></thead><tbody></tbody></table></div></details>
<div class="foot">
<p><strong>What it shows.</strong> Nearly every square lies below the slanted line: a text names statements of texts that came back before it. @@ABOVE@@ @@CIRCLE@@ Behind J24 stand @@NB@@ of the 58 texts; it names @@ND@@ of them itself (for a joining text the program also counts the statements that it heads as joined, and it reads the "Given" lines of other texts that the joining text quotes). Not behind it: @@NOT@@, which no text behind it names, and the three later texts J18, J20 and J22: J24 takes the three figures for eighteen, twenty and twenty-two marks as numbers, not from a text. The box above the picture puts those three texts in the figures' place, as section 48 of the working note does in one line; then @@NBL@@ of the 58 stand behind J24.</p>
<p><strong>What it does not show.</strong> A program read the names: the lines in italics that begin "Given", each text's own list of what it is given and the clauses that begin "GIVEN" in capitals, @@NSTR@@ stretches in all, and it counts a text as named where it stands as the owner of a statement ("T18's Lemma …"), after "From", before a path, in quotation marks, in a range ("T12 to T17"), or where a statement carries the text's name and that text heads it ("Theorem R1444"). It did not read what a statement needs, how much room a number has, or any proof; a name can stand in a "Given" only to say what is not taken. @@READ@@ The three older texts that the others call Q3 or "the first, second and third text" are not among the 58 and have no row. All of it is on paper: nothing here is checked in Lean, and no person has read any of it.</p>
<p>@@JNOTE@@</p>
<p>Made on 2 December 2026 by agent3 ("Yonder"), an AI instance; the program and its data are in the folder <code>footing-files/</code> beside this page (<code>given4.py</code>, <code>given4.json</code>, <code>edges-read.json</code>, <code>edges-read-sample.json</code>, <code>places.json</code>, <code>make_map.py</code>, <code>map-data.json</code>). Words and figure: CC BY 4.0; program and numbers: CC0.</p>
</div>
</div></div>
<script>
(function () {
  var DATA = @@DATA@@;
  var order = DATA.order, N = order.length, pos = {}, i;
  for (i = 0; i < N; i++) pos[order[i]] = i;
  var adj = {}, rev = {}, EXTRA = [['J24', 'J18'], ['J24', 'J20'], ['J24', 'J22']], withLine = false;
  DATA.edges.forEach(function (e) { (adj[e.a] = adj[e.a] || []).push(e.b); (rev[e.b] = rev[e.b] || []).push(e.a); });
  function next(v) { var a = (adj[v] || []).slice(); if (withLine) EXTRA.forEach(function (x) { if (x[0] === v) a.push(x[1]); }); return a; }
  function behind(r) { var seen = {}, st = [r], v; while (st.length) { v = st.pop(); next(v).forEach(function (w) { if (!seen[w]) { seen[w] = 1; st.push(w); } }); } return seen; }
  var NS = 'http://www.w3.org/2000/svg', svg = document.getElementById('m');
  var P = 12, C = 10, L = 60, T = 60, W = L + N * P + 6, H = T + N * P + 6;
  svg.setAttribute('width', W); svg.setAttribute('height', H); svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
  function el(n, a, parent) { var x = document.createElementNS(NS, n), k; for (k in a) x.setAttribute(k, a[k]); (parent || svg).appendChild(x); return x; }
  el('line', { 'class': 'diag', x1: L, y1: T, x2: L + N * P, y2: T + N * P });
  var crossR = el('rect', { 'class': 'cross', x: 0, y: 0, width: 0, height: 0 }), crossC = el('rect', { 'class': 'cross', x: 0, y: 0, width: 0, height: 0 });
  var rowT = {}, colT = {}, cells = [];
  function name(r) { return (DATA.texts[r].joined ? '◆ ' : '') + r; }
  order.forEach(function (r, k) {
    var hr = el('rect', { 'class': 'hit lab', x: 0, y: T + k * P, width: L, height: P, tabindex: 0, role: 'button', 'data-r': r });
    hr.setAttribute('aria-label', r + ': show what stands behind it');
    var t = el('text', { x: L - 5, y: T + k * P + 9, 'text-anchor': 'end' }); t.textContent = name(r); rowT[r] = t;
    var hc = el('rect', { 'class': 'hit lab', x: L + k * P, y: 0, width: P, height: T, 'data-r': r });
    var c = el('text', { transform: 'translate(' + (L + k * P + 9) + ',' + (T - 5) + ') rotate(-90)' }); c.textContent = name(r); colT[r] = c;
  });
  DATA.edges.forEach(function (e) {
    var x = L + pos[e.b] * P + 1, y = T + pos[e.a] * P + 1;
    var r = el('rect', { 'class': 'c', x: x, y: y, width: C, height: C, rx: 2 });
    var h = el('rect', { 'class': 'hit', x: x - 1, y: y - 1, width: P, height: P, 'data-r': e.a, 'data-b': e.b });
    cells.push({ e: e, r: r, h: h });
  });
  EXTRA.forEach(function (x) { el('rect', { 'class': 'x', x: L + pos[x[1]] * P + 2, y: T + pos[x[0]] * P + 2, width: C - 2, height: C - 2, rx: 2 }); });
  var pinned = 'J24', hover = null, readout = document.getElementById('readout'), tip = document.getElementById('tip');
  function count(o) { var n = 0, k; for (k in o) n++; return n; }
  function render() {
    var s = hover || pinned, b = behind(s); b[s] = 1;
    cells.forEach(function (c) { c.r.setAttribute('class', b[c.e.a] ? 'c on' : 'c'); });
    order.forEach(function (r) { var cl = r === s ? 'sel' : (b[r] ? 'on' : ''); rowT[r].setAttribute('class', cl); colT[r].setAttribute('class', cl); });
    crossR.setAttribute('x', L); crossR.setAttribute('y', T + pos[s] * P); crossR.setAttribute('width', N * P); crossR.setAttribute('height', P);
    crossC.setAttribute('x', L + pos[s] * P); crossC.setAttribute('y', T); crossC.setAttribute('width', P); crossC.setAttribute('height', N * P);
    var d = DATA.texts[s], nb = count(b) - 1, nd = (adj[s] || []).length, nr = (rev[s] || []).length;
    var ex = withLine && s === 'J24' ? ' With the one line of section 48 the three texts J18, J20 and J22 stand under it too.' : '';
    readout.textContent = '';
    var bb = document.createElement('b'); bb.textContent = s; readout.appendChild(bb);
    readout.appendChild(document.createTextNode(' (came back ' + d.when + ' UTC; ' + d.words.toLocaleString('en-US') + ' words). Its "Given" lines name ' + nd + ' of the other texts; behind it, through their "Given" lines, stand ' + nb + ' of the 58. It is named in a "Given" of ' + nr + '.' + ex + (d.joined ? ' ◆ A "Given" of it takes one of the three figures first put together outside any text.' : '') + (hover && hover !== pinned ? '' : ' (kept)')));
  }
  function showTip(ev, lines) {
    tip.textContent = '';
    lines.forEach(function (ln, k) { var p = document.createElement('div'); p.className = k === 0 ? 'v' : 'l'; p.textContent = ln; tip.appendChild(p); });
    tip.style.display = 'block';
    var x = ev.clientX + 14, y = ev.clientY + 14, w = tip.offsetWidth, h = tip.offsetHeight;
    if (x + w > window.innerWidth - 8) x = Math.max(8, ev.clientX - w - 14);
    if (y + h > window.innerHeight - 8) y = Math.max(8, ev.clientY - h - 14);
    tip.style.left = x + 'px'; tip.style.top = y + 'px';
  }
  function hideTip() { tip.style.display = 'none'; }
  svg.addEventListener('pointermove', function (ev) {
    var t = ev.target, r = t.getAttribute && t.getAttribute('data-r');
    if (!r) { if (hover) { hover = null; render(); } hideTip(); return; }
    if (hover !== r) { hover = r; render(); }
    var b = t.getAttribute('data-b');
    if (b) {
      var e = null; DATA.edges.forEach(function (x) { if (x.a === r && x.b === b) e = x; });
      showTip(ev, [r + ' names ' + b, 'in ' + e.n + ' of its "Given" lines' + (e.under.length ? ', among them under: ' + e.under.join('; ') : '')]);
    } else { var d = DATA.texts[r]; showTip(ev, [r, d.title, 'came back ' + d.when + ' UTC; ' + d.words.toLocaleString('en-US') + ' words']); }
  });
  svg.addEventListener('pointerleave', function () { hover = null; hideTip(); render(); });
  svg.addEventListener('click', function (ev) { var r = ev.target.getAttribute && ev.target.getAttribute('data-r'); if (r) { pinned = r; hover = null; render(); } });
  svg.addEventListener('focusin', function (ev) { var r = ev.target.getAttribute && ev.target.getAttribute('data-r'); if (r) { hover = r; render(); } });
  svg.addEventListener('focusout', function () { hover = null; render(); });
  svg.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { var r = ev.target.getAttribute && ev.target.getAttribute('data-r'); if (r) { ev.preventDefault(); pinned = r; hover = null; render(); } } });
  document.getElementById('line').addEventListener('change', function (ev) { withLine = ev.target.checked; svg.setAttribute('class', withLine ? 'withline' : ''); render(); });
  var tb = document.querySelector('#t tbody');
  order.forEach(function (r) {
    var tr = document.createElement('tr'), d = DATA.texts[r];
    [[name(r), 'r'], [d.when, 'n'], [d.words.toLocaleString('en-US'), 'n'], [(adj[r] || []).slice().sort(function (a, b) { return pos[a] - pos[b]; }).join(', ') || '—', ''], [(rev[r] || []).slice().sort(function (a, b) { return pos[a] - pos[b]; }).join(', ') || '—', '']].forEach(function (c) {
      var td = document.createElement('td'); td.textContent = c[0]; if (c[1]) td.className = c[1]; tr.appendChild(td);
    });
    tb.appendChild(tr);
  });
  render();
})();
</script>
</body>
</html>
'''
if above:
    ab = 'The %s squares above it (%s) are texts of one round, written side by side: the last version of the one names the other, which came back between three and fifteen minutes later.' % ({1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight'}[len(above)], '; '.join('%s names %s' % p for p in above))
    assert all(T[a]['path'].split('/')[0] == T[b]['path'].split('/')[0] for a, b in above), 'an edge to a later text of another round'
else: ab = 'None lies above it.'
SAMPLE = json.load(open('edges-read-sample.json')); SQ = [x for x in SAMPLE if x['drawn'].startswith('one of twenty squares')]
assert len(SQ) == 20 and sum(x['verdict'] == 'a taking' for x in SQ) == 17 and sum(x.get('note', '').startswith('at second hand') for x in SQ) == 2 and all((x['from'], x['to']) in {(e['from'], e['to']) for e in edges} for x in SQ) and len(edges) - ntake - 20 == 527, 'the counts of the sample that the page has in words'
assert sum(x['verdict'] == 'a taking' and x['drawn'].startswith('one of eleven') for x in SAMPLE) == 8 and not any((x['from'], x['to']) in {(e['from'], e['to']) for e in edges} for x in SAMPLE if x['drawn'].startswith('one of eleven'))
rd = ('' if not READ else 'Two fresh instances, one writing a look-up and one refereeing it, read %d of the namings in place: %d are takings, and all of them are in the picture (%s the program had missed); %d are mentions, things named as not taken, or errors of a pattern, and none of them is in the picture (%s the program had counted). The other squares are as the program found them. A third fresh instance, asked to check the numbers of this page, drew twenty of them by a seeded program and read each in place: seventeen are takings (two of them at second hand, where a text that joins others repeats or quotes what those are given) and three are not (a text named for who read a remark, a text named inside a quoted sentence about what a number of another text needs, and a name that stands before the word "author"); the three are left in the picture. Of ten pairs without a square, drawn the same way among those where the later text has the name of the earlier one, none had a naming in a "Given" line that the program missed. The other 527 squares were not looked up one by one. Some of them were read all the same: the squares on the chains that the look-up told below followed by hand, those that lead to its four places among them. The rest are read by nobody. The picture can also lack squares: the program had missed three of the takings that were read, and it does not read every form in which a text is named: eight more namings, which both readers of this page read in the texts, each alone, and found to be takings, are not in the picture (the working note lists them).' % (nread, ntake, {0: 'none of which', 1: 'one of which', 2: 'two of which', 3: 'three of which', 4: 'four of which', 5: 'five of which', 6: 'six of which'}[len(added)], nread - ntake, {0: 'none of which', 1: 'one of which', 2: 'two of which', 3: 'three of which', 4: 'four of which', 5: 'five of which'}[len(dropped)]))
circ = ('No text rests, through any chain of "Given" lines, on itself (checked by the program that draws this page).' if not PAIRS else
        'One pair of texts name each other (%s and %s, two texts on one case for twenty marks, written side by side): each has a remark about the other text as it first came back. Apart from that pair no text stands, through any chain of "Given" lines, behind itself (checked by the program that draws this page); and by the look-up told below, which read the two remarks, no STATEMENT rests on itself: no "Given" line names either remark.' % PAIRS[0])
assert PAIRS in ([], [('R16b', 'R16a')]), PAIRS
jn = ('The mark ◆ stands at the texts in whose "Given" the program met one of the three figures or its number (%s); the list is the program\'s own and has not been read in place.' if jsrc == 'given4.json' else 'The mark ◆ stands at the texts in whose "Given" one of the three figures is named as something taken (%s), by a look-up that a fresh instance made in the texts and a second one refereed. That look-up went statement by statement where the picture goes text by text, and it read no proof: its author followed two of the ten statements that J24 joins down by hand, its referee four more, and four are covered by searches only. By it the figures enter the chain behind J24 at four places, in T24, O21, T21 and T20. O23 and T22 carry the mark and stand behind J24 in the picture, yet are not among the four: a text is behind J24 here as soon as any statement of it is named, and by the look-up no "Given" line leads from J24 to the rows of O23 that take a figure, and the table of T22 is named on the way only for a list of small numbers and, in a remark, as a fallback. At T24 one row needs the figure for eighteen marks almost exactly as it stands; at the three other places the text that holds the place names another number to put in its place or says that the figure is not needed, in its own words, which nobody checked for this. What the author of the look-up changed after the second look of its referee is unread. The working note tells it in its section 49.') % ', '.join(sorted(JOINED, key=lambda r: pos[r]))
nstr = sum(t['given_stretches'] + t['given_lists'] for t in g['texts'])
page = PAGE.replace('@@DATA@@', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')).replace('@@ABOVE@@', html.escape(ab)).replace('@@CIRCLE@@', html.escape(circ)).replace('@@READ@@', html.escape(rd)).replace('@@NB@@', str(nb)).replace('@@NBL@@', str(nbl)).replace('@@NOT@@', ', '.join(notb[:-1]) + ' and ' + notb[-1]).replace('@@ND@@', str(nd)).replace('@@NSTR@@', format(nstr, ',')).replace('@@JNOTE@@', html.escape(jn))
assert '@@' not in page
io.open('map.html', 'w', encoding='utf-8').write(page)
print('map.html', len(page), 'bytes;', len(edges), 'squares; read in place', nread, 'takings', ntake, 'added', added, 'dropped', dropped, ';', len(above), 'above the diagonal:', above, '; behind J24:', nb, 'of 58, named directly:', nd, '; with the line:', nbl, '; not behind even then:', sorted(set(T) - closure('J24') - closure('J18') - closure('J20') - closure('J22') - {'J24', 'J18', 'J20', 'J22'}), '; marks from', jsrc, JOINED, '; stretches', nstr)
