"""other_readings.py -- the strictest and the loosest count.  Each judge listed the rows it was least sure of, each with the other verdict a careful
reader could defend.  other-verdicts.tsv is my table of those alternatives (id, attribution, wording, whose: judge A's or B's list; a judge's own
given verdict where it differs from the final one; "B-grade" where judge B's note allows the grade N, which by the rule bars OWN and so means not
traced; "checker" for the one verdict the checker would rule otherwise); this program holds every row of it against the judge's notes (the note on
that quotation must name the attribution, and the wording where one is given), the judge's table or the checker's report, and then counts, for the 65 quotations under a person's
name: by the verdicts as they stand, with every alternative taken against the quotation, and with every alternative taken for it.
Left out of the table, and why: Lincoln's EXACT "if fall is the machine's misreading" (judge B's notes say the scan tells the two words apart, and my
earlier study has "fall" in every print before 1865); alternatives that change only the grade of the evidence.  Prints FIG lines."""
import csv, os, re
O = os.path.expanduser('~/quotes/'); J = os.path.expanduser('~/quotes-data/judge/')
rd = lambda p: [r for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
V = {r['id']: r for r in rd(O + 'verdicts-final.tsv')}; A = {r['id']: r for r in rd(J + 'judge-A.tsv')}; B = {r['id']: r for r in rd(J + 'judge-B.tsv')}
notes = {k: open(J + 'judge-%s-notes.md' % k, encoding='utf-8').read() for k in 'AB'}
def sec(k):
    t = notes[k]; i = t.index('least sure of'); j = t.find('\n## ', i); return t[i:j if j > 0 else len(t)]
SEC = {k: sec(k) for k in 'AB'}; CHECK = open(O + 'reader/check-report.md', encoding='utf-8').read()
# the note on a quotation: the line or the table row of the section that names it
def note(k, i): return [ln for ln in SEC[k].split('\n') if re.search(r'\b%s\b' % i, ln)]
OT = rd(O + 'other-verdicts.tsv'); alt = {}; altseen = {}
for r in OT:
    i, a, w, who = r['id'], r['attribution'], r['wording'], r['whose']; assert i in V, i
    if who.endswith('-given'):
        g = (A if who[0] == 'A' else B)[i]; assert (g['attribution'], g['wording']) == (a, w) and (a, w) != (V[i]['attribution'], V[i]['wording']), ('not the judge\'s own verdict', r)
    elif who.endswith('-grade'):
        t = ' '.join(note(who[0], i)); assert a == 'UNTRACED' and re.search(r'\bS or N\b', t), ('the note does not allow the grade N', r)
    elif who == 'checker':
        t = ' '.join(ln for ln in CHECK.split('\n') if i in ln or 'UNTRACED' in ln); assert a in t and re.search(r'%s[^\n]*:\s*not well' % i, CHECK) and 'not in other-verdicts.tsv' in CHECK, ('the checker\'s report does not say so', r)
    else:
        lines = note(who, i); assert lines, ('no note on it', r); t = ' '.join(lines)
        # where only the wording differs from the final verdict, the note need name only the wording
        assert a in t or (a == V[i]['attribution'] and w != 'NA'), ('the note does not name the attribution', r)
        if w != 'NA': assert w in t, ('the note does not name the wording', r)
    assert (a, w) != (V[i]['attribution'], V[i]['wording']), ('the same as the final verdict', r)
    alt.setdefault(i, set()).add((a, w))
    # the way of seeing that an alternative rests on, where it is not the final row's (the column seen)
    if (r.get('seen') or '').strip(): assert r['seen'] in ('passage', 'snippet', 'report'), r; altseen[(i, a, w)] = r['seen']
P = [i for i in sorted(V) if V[i]['kind'] == 'person']; fin = {i: (V[i]['attribution'], V[i]['wording']) for i in P}
tests = {'SOUND': lambda v: v[0] == 'OWN' and v[1] in ('EXACT', 'CLOSE'), 'EXACT': lambda v: v == ('OWN', 'EXACT'), 'NOT': lambda v: v[0] == 'NOT_THEIRS', 'UNTRACED': lambda v: v[0] == 'UNTRACED', 'BORROWED': lambda v: v[0] == 'BORROWED',
         'OFF': lambda v: v[0] in ('BORROWED', 'NOT_THEIRS') or v == ('OWN', 'CHANGED'), 'OWN': lambda v: v[0] == 'OWN', 'CHANGED': lambda v: v[1] == 'CHANGED'}
print('FIG rows_with_another_verdict %d' % len(alt)); print('FIG alternatives %d' % sum(len(s) for s in alt.values()))
for name, f in tests.items():
    asis = [i for i in P if f(fin[i])]; least = [i for i in asis if all(f(v) for v in alt.get(i, ()))]; most = [i for i in P if f(fin[i]) or any(f(v) for v in alt.get(i, ()))]
    print('FIG %s as_ruled %d least %d most %d' % (name, len(asis), len(least), len(most)))
    print('   fall out when every other reading is taken against: %s' % ' '.join(i for i in asis if i not in least)); print('   come in when every other reading is taken for: %s' % ' '.join(i for i in most if i not in asis))
# the checker's "one thing": the same three counts of "theirs word for word or nearly" when only some ways of seeing the source are allowed.
# How a source was seen is the final row's word for it; another verdict takes the way of seeing that IT rests on where the table names one
# (Gardner's "nearly" rests on reports, not on the passage that makes the final verdict "changed"; Singer's "nearly" on fragments of a book)
EK = {i: V[i]['evidence_kind'] for i in P}; f = tests['SOUND']; ekof = lambda i, v: altseen.get((i, v[0], v[1]), EK[i])
for name, kinds in (('SEEN_ANY', ('passage', 'snippet', 'report')), ('SEEN_OWN_TEXT', ('passage', 'snippet')), ('SEEN_PASSAGE', ('passage',))):
    g = lambda i, v: f(v) and ekof(i, v) in kinds
    asis = [i for i in P if f(fin[i]) and EK[i] in kinds]; least = [i for i in asis if all(g(i, v) for v in alt.get(i, ()))]; most = [i for i in P if (f(fin[i]) and EK[i] in kinds) or any(g(i, v) for v in alt.get(i, ()))]
    print('FIG %s as_ruled %d least %d most %d' % (name, len(asis), len(least), len(most)))
    print('   come in at the most: %s' % ' '.join(i for i in most if i not in asis))
for e in ('passage', 'snippet', 'report'): print('FIG SOUND_BY_%s %d' % (e.upper(), sum(1 for i in P if f(fin[i]) and EK[i] == e)))
# line 5 of the sheet is a share: of those with a source (OWN or BORROWED), a half or more are EXACT.  It holds when the exact ones less half of
# those with a source is nought or more, and that sum can be made least and most quotation by quotation, each taking the verdict that suits
src = lambda v: v[0] in ('OWN', 'BORROWED'); val = lambda v: (0.5 if v[1] == 'EXACT' else -0.5) if src(v) else 0.0
def pick(best):
    ch = {i: best([fin[i]] + sorted(alt.get(i, ())), key=val) for i in P}; return sum(1 for v in ch.values() if src(v) and v[1] == 'EXACT'), sum(1 for v in ch.values() if src(v))
r_ = (sum(1 for i in P if src(fin[i]) and fin[i][1] == 'EXACT'), sum(1 for i in P if src(fin[i]))); lo_ = pick(min); hi_ = pick(max)
print('FIG L5_SHARE as_ruled %d of %d least %d of %d most %d of %d' % (r_ + lo_ + hi_))
