"""After the referee's report: the template is put together again from head.tpl, the middle of the old template (parts 1 and 2 from
"The sentences in full" on, with the replacements listed here) and tail.tpl; build.py gets the report as a source of quotations and the new numbers."""
import io
old = io.open('result.tpl.md', encoding='utf-8').read()
if not old.startswith('# Where the three joined values enter the chain behind Theorem J24, by the "Given" lines of the 58 final texts (a look-up; no proof read)\n'):
    raise SystemExit('template is not the returned one: patch4 was run before')
io.open('result.tpl.as-returned.md', 'w', encoding='utf-8').write(old)
i = old.index('The sentences in full, place by place.'); j = old.index('## 3. The paths from Theorem J24 (point 4)')
mid = old[i:j]
R = [
 (" T24's Remark B adds a threshold from outside:", " The referee's sum, formed again here: (O1) keeps its 215998 while b(18) ≤ {{=o1_thr}} (part 3, place 2). T24's Remark B adds a threshold from outside:"),
 ("178046 or 241246)}}. Theorem 1:", "178046 or 241246)}}, followed by the mark {{Q¶T21¶(The \"Given\" for eighteen elements in the third referee's wording, its change 2; as returned: \"β(2), …, β(19)\".)}} Theorem 1:"),
 ("Theorem Q stands in an older text outside the 58, which I did not open.", "Theorem Q stands in an older text outside the 58, which I did not open; T21's author says what was read of it: {{Q¶T21¶I read its statement and the line for m = 18¶not its proof)}}."),
 ("{{Q¶T24¶of β(18), …, β(23) the closed rows need at full value only β(18)¶both closed.}}\n", "{{Q¶T24¶of β(18), …, β(23) the closed rows need at full value only β(18)¶both closed.}} And its sentence on what the nearest rows rest on: {{Q¶T24¶(18,4,2) at 501868 rests at full value on β(18)¶with 5198 to spare)}}.\n"),
 ("All that they found:", "All that they found, with what the referee's reading added (the program's marked lists were short by three statements, and two remarks outside the \"Given\" lines take marked theorems):"),
 ("; only Z20 names R884, for Lemma G884 (i).", "; that Remark X is named in no \"Given\" stretch (Z20 names R884 for Lemma G884 (i); R886 lists the remark among what it read of R884 as a model: {{Q¶R886¶Theorem R884, Statement Z15, Remark X}})."),
 ("(marked: Lemma S21, Theorem 1, Theorem 2, Proposition 3, and two added statements)", "(marked: Lemma S21, Theorem 1, Theorem 2, Proposition 3, and two added statements; the program's list lacked the Corollary, {{Q¶T21¶*Given: Theorems 1 and 2.*}}: the referee's finding)"),
 ("(marked: Statements 8, 9, Theorem O23′ and one added statement). Named by T23 only, in its list,", "(marked: Statements 8, 9, Theorem O23′ and one added statement; the program's list lacked Statement 11, Corollary P23, {{Q¶O23¶*Given: Lemmas B23, D23, E23, N22c, S23 with their proofs}}, and Proposition R6, {{Q¶O23¶*Given: Lemma S23 with its proof; (8.8); T18's Lemma N18.*}}: the referee's finding). In a \"Given\" stretch it is named by T23 only, in its list,"),
 ("and by O23 (Lemma B21, not marked).", "and by O23 (Lemma B21, not marked). Outside the \"Given\" stretches K21's Remark F takes Theorem O (last item)."),
 ("and T23 takes of O23 a statement that is not marked.", "and T23 takes of O23 a statement that is not marked. (By names the number b(23) leads on, through T23's Theorem 1 and Lemma S23, to places 3 and 4, not to O23: part 3.)"),
]
for a, b in R:
    assert mid.count(a) == 1, (mid.count(a), a[:60]); mid = mid.replace(a, b)
mid = mid.rstrip('\n') + "\n- **Outside the \"Given\" stretches** (the referee's finding; both remarks looked up here with their heads). K23's Remark F has {{Q¶K23¶β(23) = 947100/8388608 = 236775/2097152, GIVEN O23's Theorem O23.}}; its head: {{Q¶K23¶**Remark F (how the four texts of this round fit; what follows for β(23)). ADDED AFTER THE REPORT, at the coordinator's request; a comparison, not a theorem: no statement above leans on the three other texts}}. K21's Remark F has {{Q¶K21¶β(21) = 248462/2097152 = 124231/1048576, GIVEN O21's Theorem O.}}, and K21's list of what it took from its referee has {{Q¶K21¶Taken into Remark F as a consequence GIVEN O21's Theorem O or T21's Theorem 1}}; its head: {{Q¶K21¶**Remark F (how the three texts of this round fit; what follows for β(21)). ADDED AFTER THE REPORT, at the coordinator's request; a comparison, not a theorem: no statement above leans on the two other texts}}. So \"only T23 names O23\" is so of the \"Given\" stretches only. Neither K21 nor K23 is behind Theorem J24: in my graph K21 is named by {{=k21_by}} and K23 by {{=k23_by}}, and neither is among the {{=n_reached}} texts that the ten texts reach (part 3).\n\n"
new = io.open('head.tpl', encoding='utf-8').read() + mid + io.open('tail.tpl', encoding='utf-8').read()
io.open('result.tpl.md', 'w', encoding='utf-8').write(new)
b = io.open('build.py', encoding='utf-8').read()
def rep(a, c):
    global b
    assert b.count(a) == 1, (b.count(a), a[:60]); b = b.replace(a, c)
rep("P = paths(); TXT = {r: norm(raw(p)) for r, p in P.items()}", "P = paths(); TXT = {r: norm(raw(p)) for r, p in P.items()}\nFOOT = '/home/agent3/lean/lift-check/even/footing/'\nTXT['REF'] = norm(raw(FOOT + 'report-referee-trace.md'))   # the referee's report, for quotations given to the report")
i = b.index("tab = [l for l in out.split('\\n') if l.startswith('| ') and ' → ' in"); j = b.index("open('result.md', 'w', encoding='utf-8').write(out)")
b = b[:i] + b[j:]
rep("log = []\n", r'''# --- after the referee's report ---
d2 = json.load(open(FOOT + 'given2.json', encoding='utf-8')); T2 = {(e['from'], e['to']) for e in d2['edges'] if e['to'] in P}
rr = json.load(open(FOOT + 'referee-trace/gr.json', encoding='utf-8')); GR = {(e[0], e[1]) for e in rr['edges_all']}
def refnum(pat):
    m = re.findall(pat, TXT['REF']); assert len(m) == 1, (pat, m); return int(m[0])
ER = json.load(open('edges-read.json', encoding='utf-8'))
inmine = lambda e: e['in_graphs']['author (graph3)']
V.update({'o1_thr': (215998 - 62838) // 2, 'thr4': 31850 // 2,
  'n2_all': len(d2['edges']), 'n2_58': len(T2), 'n2_both': len(T2 & E), 'n2_mine_only': len(E - T2), 'n2_only_n': len(T2 - E), 'n2_only': ', '.join(a + ' → ' + c for a, c in sorted(T2 - E)),
  'ref_gr_n': len(GR), 'ref_all': refnum(r'\| mine, every form \| (\d+) \|'), 'ref_strict': refnum(r'\| mine, without bare names \| (\d+) \|'),
  'ref_common': refnum(r'\| in all three \(mine, author.s, given2\) \| (\d+) \|'), 'ref_differ': refnum(r'\| on which two of the three differ \| (\d+) \|'),
  'k21_by': ', '.join(sorted(a for a, c in E if c == 'K21')) or 'no text', 'k23_by': ', '.join(sorted(a for a, c in E if c == 'K23')) or 'no text',
  'er_n': len(ER), 'er_both': sum(e['looked_up_by'] == 'both' for e in ER), 'er_author': sum(e['looked_up_by'] == 'the author' for e in ER), 'er_ref': sum(e['looked_up_by'] == 'the referee' for e in ER),
  'er_authall': sum(e['looked_up_by'] != 'the referee' for e in ER), 'er_refall': sum(e['looked_up_by'] != 'the author' for e in ER), 'er_bef': sum(e['author_looked_it_up'] == 'before the report' for e in ER),
  'er_take': sum(e['verdict'] == 'a taking' for e in ER), 'er_mention': sum(e['verdict'] == 'a mention' for e in ER), 'er_not': sum(e['verdict'] == 'named as not taken' for e in ER), 'er_err': sum(e['verdict'] == 'an error of a pattern' for e in ER),
  'er_mine_no': sum(inmine(e) and e['verdict'] != 'a taking' for e in ER), 'er_take_missing': sum((not inmine(e)) and e['verdict'] == 'a taking' for e in ER), 'er_mine_n': sum(inmine(e) for e in ER)})
assert V['ref_gr_n'] == V['ref_all'] and V['n2_all'] == refnum(r'\| `given2\.json` \| (\d+) \(\d+ among the 58\) \|') and V['n2_58'] == refnum(r'\| `given2\.json` \| \d+ \((\d+) among the 58\) \|') and V['n2_both'] == V['ref_common'] and V['n2_mine_only'] == refnum(r"\| the author.s only, against given2 \| (\d+) \|") and V['n2_only_n'] == refnum(r"\| given2.s only, against the author.s \| (\d+) \|"), 'my counts against given2 differ from the referee\'s'
rows = ['| edge | verdict | looked up by | in my graph | in place, or a note |', '|---|---|---|---|---|']
for e in ER:
    who = e['looked_up_by'] + (' (I: ' + e['author_looked_it_up'] + ')' if e['author_looked_it_up'] else '')
    place = ('{{T¶%s¶%s}}' % (e['from'], e['anchor_in_the_naming_text']) if e['anchor_in_the_naming_text'] else '') + ('; ' if e['anchor_in_the_naming_text'] and e['note'] else '') + e['note']
    rows.append('| %s → %s | %s | %s | %s | %s |' % (e['from'], e['to'], e['verdict'], who, 'yes' if inmine(e) else 'no', place))
V['edges_table'] = '\n'.join(rows)
log = []
''')
# values first (the table of edges carries quotation marks to be cut), then the quotations
i = b.index("out = re.sub(r'\\{\\{([QT])¶"); j = b.index("def val(m):"); k = b.index("out = re.sub(r'\\{\\{=([a-z0-9_A-Z]+)\\}\\}', val, out)")
cutline = b[i:j]; valdef = b[j:k]; valline = "out = re.sub(r'\\{\\{=([a-z0-9_A-Z]+)\\}\\}', val, tpl)\n"
rest = b[k:]; rest = rest[rest.index('\n') + 1:]
b = b[:i] + valdef + valline + cutline.replace(", cut, tpl, flags=re.S)", ", cut, out, flags=re.S)") + rest
io.open('build.py', 'w', encoding='utf-8').write(b)
print('patched')
