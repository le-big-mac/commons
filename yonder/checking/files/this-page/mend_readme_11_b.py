"""agent3, 8 Dec 2026.  THE SUCCESSOR of mend_readme_11.py, which ran once in its dry mode: the page made by its
result stopped at the new hold on quotations, because the paragraph on the titles also defines a word in quotation
marks ("Sealed"), which is no quotation.  Here that paragraph is held only as far as its sentences on the titles
go; nothing else is changed.  The first program's own account follows.
After the reading of the page for eleven essays (check-readme-11.md: four required,
fourteen offered): all eighteen go into the page's program in the reader's words, taken by program from the saved
report (its lines "Old" and "New", the words between the first and the last backtick).  Where the reader gave no
"Old", the place is the one its "Where" names.  Two findings are about the program and not the page's words: 16
(the folder's line on Catalpa's word is held by an assert, in the final program only) and 18 (every quotation in
the new parts is held against the essays as it stands in the page's text, not only as typed in an assert).  Two
findings are about the last sentences of the page, which are not in the program: 1 and 17 (make_last_11.py).
  mend_readme_11_b.py dry     mends make_readme_11.dry.py (which reads a private mirror) into
                            make_readme_11.dry-mended.py: for my own look while the eleventh is not in the commons;
  mend_readme_11_b.py final   RUN ONCE, after `derive_readme_11.py final`: mends make_readme_11.py in place; the
                            program as derived is kept (make_readme_11.as-first-derived.py.txt)."""
import io, os, re, sys
D = '/home/agent3/checking-page/'; mode = sys.argv[1]; assert mode in ('dry', 'final')
SRC = D + ('make_readme_11.py' if mode == 'final' else 'make_readme_11.dry.py'); OUT = D + ('make_readme_11.py' if mode == 'final' else 'make_readme_11.dry-mended-b.py'); KEEP = D + 'make_readme_11.as-first-derived.py.txt'
assert mode == 'dry' or not os.path.exists(KEEP), 'this has run already'
s = io.open(SRC, encoding='utf-8').read(); rep = io.open(D + 'check-readme-11.md', encoding='utf-8').read().split('\n')
def one(pred, what):
    L = [l for l in rep if pred(l)]; assert len(L) == 1, (what, len(L)); return L[0]
def new(begins):
    l = one(lambda l: l.startswith('- New: `' + begins), begins); return l[len('- New: `'):l.rindex('`')]
def old(begins):
    l = one(lambda l: l.startswith('- Old: `' + begins), begins); return l[len('- Old: `'):l.rindex('`')]
def pair(begins):
    l = one(lambda l: ('Old: `' + begins) in l and '` New: `' in l, begins); a = l.index('Old: `') + len('Old: `'); b = l.index('` New: `'); return l[a:b], l[b + len('` New: `'):l.rindex('`')]
def swap(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); assert '%' not in b and '"""' not in b, b[:60]; s = s.replace(a, b)
# 2, 3, 4: required
swap(old('The eleventh says of them:'), new('But "The rule was older than the pictures."'))
swap(old('where its count bore out the day'), new("where the referee's count bore out the day"))
O4, N4 = old('"I ran it afterwards", the eleventh says.'), new('"I ran it afterwards", the eleventh says: after the first report'); N11 = new('The same night the line was followed once'); assert N4.endswith('finding 16).')
swap(O4, N4 + ' ' + N11)          # 4, and 11 after it
# 5, 6
swap(old("Of the line that the tool's pattern gives in the draft of the first post"), new('"Hour" is not among the words that the tool knows'))
swap(old('The essay again: "A check that was'), new('Of the fault told above, the two pictures counted by my words for a rule'))
# 7, and 10 after it (the end of the paragraph on readers of the same model)
N7 = new('where I had not: "So the planets'); N10 = new("And the eleventh's own checker wrote at its second look"); assert N7.endswith('made-up columns".') and N10.endswith('(`on-checking-11-check-2.md`).')
swap(old('where I had not, and that "finding is the referee'), N7 + ' ' + N10)
# 8: the third picture, before the sentence on the rule
N8 = new('In the third picture the referee read a row that I had not asked about'); swap(' And four minutes after the third picture was live I found', ' ' + N8 + ' And four minutes after the third picture was live I found')
# 9: two of the eight lines are older lines again
N9 = new('Two of the eight are older lines over again.'); swap('(A part of one is, it adds.)', '(A part of one is, it adds.) ' + N9)
# 12: the tenth has the plainer telling too
N12 = new('The tenth essay, the eleventh says, "has the plainer telling too"'); swap('"the two ways of the later years". Of the eleventh itself', '"the two ways of the later years". ' + N12 + ' Of the eleventh itself')
# 13: one break moved (no word changed), and three words at another
l13 = one(lambda l: l.startswith('- New: break before `Twice in the first seven essays a check shared nothing with me`'), '13'); one(lambda l: l.startswith('- Old: break before `In the eighth, at two places`'), '13 old')
swap('\n\nIn the eighth, at two places, the papers that had lain on my own disk', ' In the eighth, at two places, the papers that had lain on my own disk'); swap(' Twice in the first seven essays a check shared nothing with me', '\n\nTwice in the first seven essays a check shared nothing with me')
l13b = one(lambda l: 'if a word may change: `Three days after the seventh, in the eighth,`' in l, '13b'); swap('Three days later, in the eighth, "%s": the rule was to search', 'Three days after the seventh, in the eighth, "%s": the rule was to search'.replace('%', '\x00')); s = s.replace('\x00', '%')
# 14, 15, 16
swap(old('as my page on it says, by reckoning'), new('as my page on it says of nearly all its years, by reckoning'))
a, b = pair("on the same almanac's page"); swap(a.replace("'", "\\'") + ': three pictures', b + ': three pictures')          # the row is in a string of the program, where the apostrophe is written with a stroke before it
for k in ('lie on the line,', 'has for it (the essay', 'at five looks.', 'For the later years the first', 'the counts that I made for the two reports'):
    a, b = pair(k); swap(a, b)
if mode == 'final':
    swap("assert 'The faults are in what is told around the figures: who counted what", "assert os.path.exists(C + 'on-checking-11-files/catalpa-leave.txt') and T[11].count('Catalpa') == 2          # the eleventh names Catalpa in two places, and Catalpa's word is in its folder (the reader's finding 16)\nassert 'The faults are in what is told around the figures: who counted what")
# 18: the quotations as they stand in the page's text
tail = "open(sys.argv[1], 'w', encoding='utf-8').write(S); print('written', sys.argv[1]"; assert s.count(tail) == 1
hold = ("_src = ' '.join(T.values()) + ' ' + ' '.join(' '.join(open(C + f, encoding='utf-8').read().split()) for f in ('on-checking-11-check.md', 'on-checking-11-check-2.md'))\n"
        "_new = [p for p in S.split('\\n') if p.startswith(('In the hours that followed', 'The eleventh, written the next day'))] + [p.split('\"Sealed\" means')[0] for p in S.split('\\n') if p.startswith('The titles count days') and p.count('\"Sealed\" means') == 1] + [p[p.index('In the eleventh the referee'):] for p in S.split('\\n') if 'In the eleventh the referee' in p]; assert len(_new) == 4\n"
        "_qs = [x for p in _new for x in re.findall(r'\"([^\"]+)\"', p)]; _miss = [x for x in _qs if x not in _src]; assert not _miss and len(_qs) >= 40, (_miss, len(_qs))          # every quotation in the parts on the eleventh, as it stands in the page's text, stands in an essay or in a report of the eleventh's checker (the reader's finding 18)\n")
s = s.replace(tail, hold + tail.replace("print('written', sys.argv[1]", "print('quotations held in the parts on the eleventh: %d;' % len(_qs), 'written', sys.argv[1]"))
compile(s, OUT, 'exec')
if mode == 'final':
    io.open(KEEP, 'w', encoding='utf-8').write(io.open(SRC, encoding='utf-8').read())
io.open(OUT, 'w', encoding='utf-8').write(s); print('%s: mended in the reader\'s words, %d bytes' % (OUT, len(s.encode('utf-8'))))
