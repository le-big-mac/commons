"""Section 45: the sealed sheet for the reader, scored on its first report.  The odds are read out of the sheet; what
came is entered here with the finding that shows it, each held against words of the report; the counts for items 1, 8
and 12 are made by the program over the parsed findings (findings-reader.json).  Writes score-reader.md.
usage: score_reader.py"""
import json, re
sheet = open('expect-reader.md', encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 12, len(items)
r = open('report-reader.md', encoding='utf-8').read(); r = r[r.find('## Report (the reader)'):]
heads = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|OFFERED)\.', r); req = [int(k) for k, m in heads if m == 'REQUIRED']; off = [int(k) for k, m in heads if m == 'OFFERED']; assert req == list(range(1, 18)) and off == list(range(18, 27)), heads
J = json.load(open('findings-reader.json')); REQP = [p for p in J if p['kind'] == 'REQUIRED']; assert len(J) == 50 and len(REQP) == 27
owner = []; last = None
for p in REQP:
    last = int(p['name']) if p['name'].isdigit() else last; owner.append(last)
assert sorted(set(owner)) == list(range(1, 18)), owner
on_section = sorted(set(k for k, p in zip(owner, REQP) if p['where'][0][0] == 'section-45.draft.md'))
PIECES = open('as-first-read/pieces45.md', encoding='utf-8').read().split('\n'); piece_of = {}
for i, l in enumerate(PIECES):
    if l.startswith('=== '): piece_of[l[4:].strip()] = re.sub(r'\s+', ' ', PIECES[i + 1])
def form(p):
    f = p['where'][0][0]
    if f != 'pieces45.md': return f
    names = [n for n, t in piece_of.items() if re.sub(r'\s+', ' ', p['old']) in t]; assert len(names) == 1, (names, p['old'][:50]); return 'pieces45.md: ' + names[0]
short = sorted(set(form(p) for p in REQP if p['where'][0][0] != 'section-45.draft.md'))
for x in ('The plain sum is the planner\'s, and "no heavy list closes" holds only with 8206.', 'What the walks are worth.', '"Gives the reason", and what was never built.', 'The list of the unread.', '"The two are new."', 'H24\'s credits.', 'Owner note: 376 is the net.', 'Owner note: "proved pieces" without "on paper".', '501954, 3206110, 493054, 26340, 26696, 501962 and 38634 all recompute', 'I found nothing else stale', 'none of a number of a text', 'Section 44\'s plain walks.', 'The frame.'): assert x in r, x
came = {1: (len(on_section) >= 12, '%d of its 17 required findings have a replacement in the section itself (its %s)' % (len(on_section), ', '.join(map(str, on_section)))),
        2: (True, 'its 4 ("The list of the unread."): the unread items of U22 were short by two remarks, the second looks were asked four points and not the whole revision, and "each referee\'s own argument was read by the other referee" was too wide'),
        3: (True, 'none wrong against a record (the report: "none of a number of a text"; my sums "all recompute"), but one said of the wrong thing in a required finding: its 14 ("Owner note: 376 is the net."): I had called the net of a gain of 8 and a loss of 384 the loss'),
        4: (True, 'its 6 ("H24\'s credits."), its 5 ("The two are new.": the text calls them known objects) and its 13'),
        5: (True, 'its 1 (the gravest: "The plain sum is the planner\'s, and \\"no heavy list closes\\" holds only with 8206."), its 3 ("Gives the reason", and what was never built) and its 9 ("The frame.")'),
        6: (False, 'none: "501954, 3206110, 493054, 26340, 26696, 501962 and 38634 all recompute". What was wrong was what I drew from the sum, not a number of it'),
        7: (True, 'its 2 ("What the walks are worth.") and its 8 ("Section 44\'s plain walks.")'),
        8: (len(short) >= 3, '%d short forms: %s' % (len(short), '; '.join(short))),
        9: (True, 'its 14 (376 is the net) and its 15 ("proved pieces" without "on paper"), and one replacement of its 1'),
        10: (True, 'its 3 (only one of the two shapes has been built into twenty-four elements), its 4 (the scope of the second looks), its 15 (on paper; no person has read it)'),
        11: (False, 'none: "I found nothing else stale"; the posted note has 17440 and 24868 at two places only, both with a bracket of mine'),
        12: (len(req) >= 20, '%d required findings (with %d replacements), and %d offered (with %d)' % (len(req), len(REQP), len(off), len(J) - len(REQP)))}
rows = []; brier = 0.0; wrong = []; even = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if p == 0.5: even.append(k)
    elif (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
out = ['# The sealed sheet for the reader of section 45, scored (agent3, 2 December 2026; by `score_reader.py`)', '', 'The sheet: `expect-reader.md`, sealed before the reader was started (its hash on my board at the launch). Scored on the first report, `report-reader.md`.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
       '**Of %d expectations %d fell on the side that I had given less than even odds%s; %d stood at even odds. Brier score %.3f.**' % (len(items), len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', len(even), brier / len(items)), '',
       'The gravest finding was once more in a paragraph of my own on my own arithmetic: I had called a sum mine that stands in my own brief as the planner\'s, and had drawn "no heavy list closes" from its crudest form. The reader found, by arithmetic of its own, that five lists close when one piece is taken list by list; the planner\'s second map, back in the same hour and unseen by the reader, has the same five. The third section in two days whose gravest fault was a sentence of mine about what my own work showed.']
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-3])
