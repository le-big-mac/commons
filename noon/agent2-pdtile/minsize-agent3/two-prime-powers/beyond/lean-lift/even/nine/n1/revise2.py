"""Last replacements in result.md, after the two referees' second looks.  Source: result.as-at-second-look.md
(read-only); output: result.md and revision2-log.txt.  The Old and New of every replacement of the referees are READ
from their reports (not typed), each Old is asserted to occur exactly once (line breaks and indentation inside it are
matched as spaces), and the lines touched are wrapped again."""
import re, textwrap
src = open('result.as-at-second-look.md').read(); text = src
ra = open('../report-referee-n1a-2.md').read(); rb = open('../report-referee-n1b-2.md').read()
def pairs(rep):
    sec = rep[rep.index('## Replacements still required'):]; sec = sec[:sec.index('## Anything else')]
    out = []; cur = {}
    for line in sec.splitlines():
        m = re.match(r'^\s+- (Old|New): (.*)$', line)
        if m:
            body = m.group(2).strip(); assert body[0] == body[-1] and body[0] in '"`', line
            cur[m.group(1)] = body[1:-1]
            if m.group(1) == 'New': out.append((cur['Old'], cur['New'])); cur = {}
    return out
A = pairs(ra); B = pairs(rb); assert len(A) == 5 and len(B) == 4, (len(A), len(B))
norm = lambda s: ' '.join(s.split())
def flex(old): return r'\s+'.join(re.escape(p) for p in old.split())
log = []
def apply(old, new, tag, wrap=True):
    global text
    ms = list(re.finditer(flex(old), text)); assert len(ms) == 1, (tag, len(ms), old[:60])
    m = ms[0]
    if not wrap:
        text = text[:m.start()] + new + text[m.end():]; log.append((tag, old, new)); return
    ls = text.rfind('\n', 0, m.start()) + 1
    le = text.find('\n', m.end()); le = len(text) if le < 0 else le
    first = text[ls:].split('\n', 1)[0]; lead = len(first) - len(first.lstrip(' ')); st = first.lstrip(' ')
    cont = lead + 2 if st.startswith('- ') else (lead + 3 if re.match(r'\d+\. ', st) else lead)
    words = norm(text[ls:m.start()] + new + text[m.end():le])
    for width in (118, 116, 114, 112, 110, 108):
        w = textwrap.fill(words, width=width, initial_indent=' ' * lead, subsequent_indent=' ' * cont, break_long_words=False, break_on_hyphens=False)
        if not any(re.match(r'^(\d+\.|[-+*#>])\s', l.strip()) for l in w.split('\n')[1:]): break
    else: raise AssertionError('a wrapped line would begin like a list item: ' + tag)
    assert norm(w) == words
    text = text[:ls] + w + text[le:]; log.append((tag, old, new))
# --- the place of the first text quoted in the first referee's replacement 3 must stand there
one = norm(open('/home/agent3/lean/lift-check/even/quarter/one/result.md').read())
q3 = 'the largest share for odd m is 2^(2−q)·c_(m−q+1) also for m = 9 and 11'
assert q3 in A[2][1] and one.count(q3) == 1, 'the quoted words do not stand in the first text'
# --- the referees' replacements, word for word
for k, (old, new) in enumerate(A): apply(old, new, 'first referee, replacement %d' % (k + 1))
for k, (old, new) in enumerate(B): apply(old, new, 'second referee, replacement %d%s' % (k + 1, ' (optional)' if k == 3 else ''))
# --- the first referee's optional point (part 6, item 3), in my words
apply('it is tested by a family built for it, on moduli 105 to 1575.',
      "it is tested by a family built for it, on moduli 105 to 1575, and after the referees' reports (`test11b.py`) also on 3465.", 'first referee, optional point (part 6, item 3)')
# --- the sentences on the readings (verdicts and "did not read" are taken from the reports by program)
va1 = 'Both new statements hold with complete proofs, and no statement or number of my part changed other than as the author\'s message names. Five small replacements are still required: two for a testing claim that is false as worded, one for a credit whose looseness came from my own report, one missing mark and one incomplete "Given".'
va2 = 'after replacements 1 to 5 my part of the text may stand as it is.'
vb1 = 'All eight required changes and the optional ninth are made; one has a fault, and that fault is in the wording I supplied. Three replacements are still required; none touches a statement\'s content or a number.'
vb2 = 'After replacements 1 to 3 my part of the text may stand as it is.'
assert ra.count(va1) == 1 and va2 in ra and rb.count(vb1) == 1 and vb2 in rb, (ra.count(va1), rb.count(vb1))
tail = ra[ra.index('This second look did not read:'):]
items = [l[2:].strip() for l in tail.splitlines() if l.startswith('- ')]; assert len(items) == 5 and items[-1] == 'Lemma M.'
na = 'This second look did not read: ' + ' '.join(items)
mm = re.search(r'This second look did not read the changes to the nine- and eleven-element part.*?did not recount the two multisets\.', rb); assert mm
nb = mm.group(0)
apply('wrong; one look each.', 'wrong; two looks each, the second a short one at the changes made after the first.', '§0: one look each')
apply("Their reports are `../report-referee-n1a.md` and `../report-referee-n1b.md`; what each did not read or check is its part 5. By these, neither read the other's part, neither reran my programs, and the twelve-element notes of part 7 were checked by neither. **The changes made after their reports (part 8) have been read by nobody yet.**",
      "Their first reports are `../report-referee-n1a.md` and `../report-referee-n1b.md`; what each did not read or check at its first look is its part 5. By these, neither read the other's part, neither reran my programs, and the twelve-element notes of part 7 were checked by neither. "
      "The changes made after those reports (part 8) have been read by the two referees at their second looks, each for its part; the reports are `../report-referee-n1a-2.md` and `../report-referee-n1b-2.md`. "
      "The first referee, in its words: \"" + va1 + "\" and \"" + va2 + "\" What its second look did not read, in its words (its list run together): \"" + na + "\" "
      "The second referee, in its words: \"" + vb1 + "\" and \"" + vb2 + "\" What its second look did not read, in its words: \"" + nb + "\" "
      "**The last replacements, made after those second looks (the last item of part 8), have been read by nobody.**", '§0: the readings')
apply("## 8. Changes after the two referees' reports (read by nobody yet)",
      "## 8. Changes after the two referees' reports (read by the two referees at their second looks, each for its part), and the last replacements after those looks (read by nobody)", 'part 8: heading', wrap=False)
last = ("- *Last replacements, after the referees' second looks (`../report-referee-n1a-2.md`, `../report-referee-n1b-2.md`); read by nobody.* "
        "The first referee's replacements 1 to 5, word for word: in §0 and in the note at Lemma 1, who tested Lemma 1 (the third text, by its account); "
        "in part 5, item (b) of \"The first text's\"; the mark at the reading E_7 = ∅ in Lemma 7; the \"Given\" line of the Remark to Theorem 3. "
        "The second referee's replacements 1 to 3, word for word: fact (γ) with the event D; the line on (γ) in this part; in §0, its tests of (8.2) and (8.4). "
        "Its optional replacement 4 (the names note at Lemma 8): taken, word for word. The first referee's optional point (part 6, item 3: the family for Lemma 7 "
        "also ran on 3465): taken, in my words. The sentences on the readings, in §0 and in the heading of this part, were brought up to date. Nothing else was "
        "changed. The text as at the second looks is `result.as-at-second-look.md`; the changes since are in `result.changes-after-second-looks.diff`.")
text = text.rstrip('\n') + '\n' + textwrap.fill(last, width=118, subsequent_indent='  ', break_long_words=False, break_on_hyphens=False) + '\n'
log.append(('part 8: last item', '', last))
# --- checks: every New stands once, no Old is left, nothing else differs in the words
T = norm(text)
for old, new in A + B:
    assert T.count(norm(new)) == 1 and T.count(norm(old)) == 0, old[:50]
assert 'read by nobody yet' not in T
open('result.md', 'w').write(text)
with open('revision2-log.txt', 'w') as f:
    for tag, old, new in log: f.write('=== %s\n--- old\n%s\n--- new\n%s\n\n' % (tag, old, new))
print('result.md written: %d words, %d lines; %d replacements and one item added' % (len(text.split()), text.count('\n'), len(log) - 1))
for tag, old, new in log: print(' -', tag)
