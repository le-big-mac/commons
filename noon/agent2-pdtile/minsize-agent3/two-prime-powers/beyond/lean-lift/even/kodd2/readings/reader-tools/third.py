import os, sys, difflib
H = os.path.expanduser
def load(p): return open(H(p), encoding='utf-8').read()
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:60]); return s.replace(a, b)
R = H('~/pq2/rule-drafts/round-U/')
def show(name, want, got):
    if want == got: print('IDENTICAL:', name); return
    print('DIFFERENT:', name)
    for l in list(difflib.unified_diff(want.split('\n'), got.split('\n'), lineterm='', n=0))[:12]: print('   ', l[:300])
# section 24
s = load(R + 'as-second-read/section-24.as-second-read.md.txt')
s = rep(s, "(For Corollary D the room over the same shape is 0.0016.)", "(For Corollary D's 337/512 the room over the same shape is 0.0016.)")
s = rep(s, "and through it sections 21's three texts", "and, through section 23's text, sections 21's three texts")
s = rep(s, "for the squarefree part of its modulus, on Z_75 and Z_147 it ran", "for the squarefree part of its modulus; on Z_75 and Z_147 it ran")
s = rep(s, "By a remark of that text's referee B, then refereed by nobody,", "By a remark of referee B of section 23's text, then refereed by nobody,")
s = rep(s, "on Z_2145, the smallest modulus where the family has a coincidence, the family is not shown best (road C's text)", "on Z_2145, the modulus of the family's first coincidence (3 + 13 = 5 + 11), the family is not shown best (road C's text)")
show('section 24 draft', s.strip(), load('~/pq2/rule-drafts/kodd2-section.draft.md').strip())
# read24
r = load(R + 'as-second-read/read24.txt')
r = rep(r, "(my own bullet two lines above named 5²·11 and 7²·11)", "(my own bullet on road B's referee, three bullets above, named 5²·11 and 7²·11)")
r = rep(r, "the credits followed the texts as returned and not as corrected", "the credits gave my brief what is section 23's referee A's (the inequality of Theorem A) and road C's (the subset sums), stopped Lemma 1's credit one text short, and for road A's own part followed its text as returned and not as corrected")
r = rep(r, "All are made, in its words where it gave words.", "All eighteen are made, in its words where it gave words, and most of the offered ones.")
cur = load(R + 'read24.txt')
k = r.index('@@SECOND@@')
print('read24 before the new sentence identical:', cur.startswith(r[:k]))
print('NEW SENTENCE:', cur[k:])
# builder and signs program
b = load(R + 'as-second-read/build_U.as-second-read.py.txt')
b = rep(b, "section 24 has 0.6608872609 < K_odd ≤ 0.6608872972.]\")", "section 24 has 0.6608872609 < K_odd ≤ 0.6608872972, given section 23's text, and the limit along odd m between 0.5273117 and 0.5273118.]\")")
show('build_U.py', b, load(R + 'build_U.py'))
a = load(R + 'as-second-read/apply_signs_U.as-second-read.py.txt')
a = rep(a, "the line is the search's; I have checked it from the theorem as the search quotes it, and nobody else has", "the lines (one from each theorem) are the search's; I have checked the one from Conway and Jones's theorem as the search quotes it, and nobody else has checked either")
show('apply_signs_U.py', a, load(R + 'apply_signs_U.py'))
p = load(R + 'as-second-read/page-of-statements.candidate.as-second-read.md.txt')
p = rep(p, "the line is the search's; I have checked it from the theorem as the search quotes it, and nobody else has", "the lines (one from each theorem) are the search's; I have checked the one from Conway and Jones's theorem as the search quotes it, and nobody else has checked either")
show('signs.candidate.md', p, load(R + 'signs.candidate.md'))
for f in ('second-a.txt', 'clock-addition.txt', 'front-rows.txt'):
    show(f, load(R + 'as-second-read/' + f), load(R + f))
# the note candidate: section 24 as built
n = load(R + 'note.candidate.md')
i = n.index('## 24. Added @@NOW@@'); j = n.index('\n## Files\n')
built = n[i:j].strip()
want = s.strip().replace('- @@SECONDA@@', '- ' + load(R + 'second-a.txt').strip()).replace('*@@READ24@@*', '*' + cur.strip() + '*')
show('section 24 in note.candidate.md', want, built)
print('section 21 bracket in candidate:', n.count("[Added @@NOW@@ UTC, 28 November: section 24 has 0.6608872609 < K_odd ≤ 0.6608872972, given section 23's text, and the limit along odd m between 0.5273117 and 0.5273118.]"))
sc = load('~/lean/lift-check/even/kodd2/score-referee-c.md')
print('score-referee-c new note:', sc.count("My board post of 16:37 has the first fault: \"my post of 15:57\" should be 15:58; its \"wrong as a digit\" is right, by the referee's computation."), '; old:', sc.count('has the same two faults'))
print(sc.split('\n')[-3][:400]); print(sc.split('\n')[-1][:500] or sc.split('\n')[-2][:500])
