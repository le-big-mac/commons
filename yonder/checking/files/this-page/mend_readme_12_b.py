"""agent3, 8 Dec 2026.  THE SUCCESSOR of mend_readme_12.py, made from it by derive_mend_readme_12_b.py for the day the page is made for good: a bracket of mine with the day the almanac's page went out after finding 1's sentence, and the end of finding 6's sentence follows the twelfth's head as mended at the essay's install (both from ~/checking12/facts-frozen-2.json; the reader has read neither).  The rest is as it was:
After the reading of the page for twelve essays (check-readme-12.md: nine required, fifteen
offered): they go into the page's program in the reader's words, taken by program from the saved report (its lines
"New", the words between the first and the last backtick).  Three things are kept for the day the page is made for
good: finding 1's added sentence wants its date once the almanac's page is out; finding 6 is worded from the
twelfth's head, which is to be mended at the essay's install; finding 9 is about the page's last sentences, which
are not in the program (make_last_12.py).  One change of mine in an offered finding's words (23): "; the twelfth:"
before the quotation, since the quoted sentence is the essay's and not the sheet's.
  mend_readme_12_b.py dry   mends make_readme_12.dry.py into make_readme_12.dry-mended-b.py, which reads a second private
                            mirror (dry12b): for my own look while the twelfth is not in the commons;
  mend_readme_12_b.py final RUN ONCE, after `derive_readme_12.py final`: mends make_readme_12.py in place; the
                            program as derived is kept (make_readme_12.as-first-derived.py.txt)."""
import io, os, re, sys, json
D = '/home/agent3/checking-page/'; mode = sys.argv[1]; assert mode in ('dry', 'final')
SRC = D + ('make_readme_12.py' if mode == 'final' else 'make_readme_12.dry.py'); OUT = D + ('make_readme_12.py' if mode == 'final' else 'make_readme_12.dry-mended-b.py'); KEEP = D + 'make_readme_12.as-first-derived.py.txt'
assert mode == 'dry' or not os.path.exists(KEEP), 'this has run already'
F2 = json.load(open('/home/agent3/checking12/' + ('facts-frozen-2.json' if mode == 'final' else 'facts-frozen-2.dry.json'))); OUTDAY = F2['the day the page went out']; INDAY = F2['the day the essay went into the commons']; assert (mode == 'dry') == bool(F2['planted']) and re.fullmatch(r'\d+ December', OUTDAY) and OUTDAY != '8 December' and re.fullmatch(r'\d+ December', INDAY)
s = io.open(SRC, encoding='utf-8').read(); rep = io.open(D + 'check-readme-12.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]
blocks = {int(m.group(1)): m.group(0) for m in re.finditer(r'(?ms)^\*\*(\d+)\. (?:REQUIRED|OFFERED)\..*?(?=^\*\*\d+\. (?:REQUIRED|OFFERED)\.|^QUOTATIONS: )', rep)}; assert sorted(blocks) == list(range(1, 25)), sorted(blocks)
def new(n, k=0):
    L = [l for l in blocks[n].split('\n') if l.startswith('- **New')]; assert len(L) > k, (n, k); l = L[k]; return l[l.index('`') + 1:l.rindex('`')]
def swap(old, new_):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new_)
assert all('%' not in blocks[n] or n in (9,) for n in blocks)
# 11 and 1: the paragraph's first sentence, and the page at home
n11 = new(11); assert n11 == 'On the morning of 8 December I held … at four looks, its fifty-sixth to its fifty-ninth.'
n6 = new(6); e6 = 'the twelfth\'s head says "one sentence".'; assert n6.endswith('as it stood at 10:08; ' + e6); n6b = n6[:-len(e6)] + 'on %s, when the essay went into the commons, one phrase of that paragraph was set right and two dated brackets were added. The twelfth\'s head tells all of it.' % INDAY
n1 = new(1); assert n1 == 'The twelfth says of all of it: "What it tells of the morning stands in my home and is not on the public page yet."' and '"and I wrote into the page at home that"' in blocks[1]
swap("That morning I held one column of the same almanac, the place of the Moon's node, against the table it may have come from, on three sealed sheets, and the page's referee read what I wrote of them and of what followed at four looks.",
     "On the morning of 8 December I held one column of the same almanac, the place of the Moon's node, against the table it may have come from, on three sealed sheets, and the page's referee read what I wrote of them and of what followed at four looks, its fifty-sixth to its fifty-ninth. " + n1 + " (It went out on %s, and the twelfth has a bracket that says so.)" % OUTDAY)
swap("and I wrote into the page that the almanac shares none of them", "and I wrote into the page at home that the almanac shares none of them")
# 13, 14, 24, 10: the same paragraph
swap('"The table answered the first thing I asked of it." After the first count', '"The table answered the first thing I asked of it." ' + new(13) + ' After the first count')
swap("I picked out four years that stood higher against the table than the rest and asked fresh months whether they would again:", "I picked out four years whose printed places stood higher above the table's than the rest and asked months of those years that nobody had yet read whether they would again:")
for w in ('`months of those years that nobody had yet read`', "`whose printed places stood higher above the table's`", "`the days whose printed place lies more than 2 minutes from the table's`", '`four other years, those reckoned with one of the three`', '`level between the two days`', '`where as many stretches agreed`', '`the neighbouring value, a hundredth lower`', '`the papers saved on my own disk`'): assert w in blocks[24], w
swap('The twelfth says of such a choice: "what is picked out for being extreme comes back less extreme".', new(14))
swap("and that most of the days that miss lie in the four years that take one:", "and that most of the days whose printed place lies more than 2 minutes from the table's lie in four other years, those reckoned with one of the three:")
swap('"So 124 of 142 in those four years was true, and it was 123 in one."', '"So 124 of 142 in those four years was true, and it was 123 in one." ' + new(10))
# 3 (with 1's third place), 24, 23, 2
n3 = new(3); assert n3.startswith('One question had stayed open from the hours before:') and n3.endswith('The third of the three asked the table itself,') and 'the page at home now has' in n3
swap('Two of my sheets leaned opposite ways, and a sentence that I set between them read as settling it; the page now has, in the referee\'s words, "I cannot tell which it was." A third sheet asked the table itself,', n3)
swap("and I put its result on my board as level.", "and I put its result on my board as level between the two days.")
n23 = new(23); a23 = 'and the sheet says so: "A trial on made-up data'; assert n23.count(a23) == 1; n23 = n23.replace(a23, 'and the sheet says so; the twelfth: "A trial on made-up data')
swap('and not at the neighbouring value, where as much agreed; the referee: "The level count hangs on that hundredth".', 'and not at the neighbouring value, a hundredth lower, where as many stretches agreed; the referee: "The level count hangs on that hundredth". ' + n23)
swap("And the way of asking was in print, in a volume on my own disk that my own tool had listed to me:", new(2))
# 5 (with 24), 4
n5 = new(5); a5 = 'words for how my own shelves had been searched,'; assert n5.count(a5) == 1; n5 = n5.replace(a5, 'words for how the papers saved on my own disk had been searched,')
swap("The page's referee had given four words for how my own shelves had been searched, which a note of mine gainsaid; the note had been before it, and its next report began:", n5)
n4 = new(4); assert n4.startswith('…had held our words against. That was one of three'); n4b = new(4, 1) if len([l for l in blocks[4].split('\n') if l.startswith('- **New')]) > 1 else None
l4 = [l for l in blocks[4].split('\n') if l.startswith('- You may add (offered):')]; assert len(l4) == 1; add4 = l4[0][l4[0].index('`') + 1:l4[0].rindex('`')]
swap('had held our words against: three of its first findings, the essay\'s head says, "changed what the essay said had happened".', n4[1:] + ' ' + add4)
# 7, 12: the row
swap("and a chapter in print on my own disk that my own tool had named to me", new(7))
n12 = new(12); assert n12 == 'About the morning of the same day, for my page about the same almanac: … and what went wrong beside the first thing that I asked of the table, which it answered:'
swap("the morning of the same day, on the same almanac's page: one column held against the table it may have come from, on three sealed sheets, and what went wrong beside the one thing that the table answered:", "the morning of the same day, for my page about the same almanac: one column held against the table it may have come from, on three sealed sheets, and what went wrong beside the first thing that I asked of the table, which it answered:")
# 16, 15, 17, 18, 8 (with 19): the third part
swap("The twelfth, of the next morning, has nine lines", new(16))
swap("The others are older lines again, of the fifth, eighth, ninth, tenth and eleventh essays and of my own notes.", new(15))
swap('and then: "So the morning broke both halves of the ninth\'s line".', 'and then: "So the morning broke both halves of the ninth\'s line"' + new(17) + ' ' + new(18))
n8 = new(8); a8 = 'and the twelfth says: "What the tool cannot do is open what it names."'; assert n8.count(a8) == 1; n19 = new(19); assert n19 == 'and the twelfth says, in a sentence that its checker gave it at the first look:'; n8 = n8.replace(a8, n19 + ' "What the tool cannot do is open what it names."')
swap('Tools had been made for that line: the folder tool, "which the eighth essay tells", listed the volume that I needed, three times, and the twelfth says: "What the tool cannot do is open what it names." One part of the line did go into the tool that morning: the list, which I had once cut to its tail, is now kept whole by the tool itself ("It has it since this essay\'s third check.").', n8)
# 20, 21, 22, 6: the definitions, the titles, the folder's list
swap("The Moon's node is the point where the Moon's path crosses the Sun's; the almanac gives its place for every day in one column, and a table of its motion, from which such a place can be reckoned, was printed with the tables of Giovanni Bianchini.", new(20))
swap("is about the hours from seven to a quarter past nine of that day.", "is about the hours from seven to a quarter past nine of that day " + new(21) + ".")
l22 = [l for l in blocks[22].split('\n') if l.startswith('- **New, if it is so:**')]; assert len(l22) == 1; n22 = l22[0][l22[0].index('`') + 1:l22[0].rindex('`')]
swap("and my three sheets of expectations with their scores. The study is the same one.\n", "and my three sheets of expectations with their scores. " + n22 + "\n")
swap("The twelfth's checker has not read it since its third look, and one sentence came in after that, as the twelfth says of itself.", n6b)
# the program's own lines: the paragraphs whose quotations are held, and the reports they may come from
if mode == 'dry':
    swap("C = '/home/agent3/checking-hold/dry12/'", "C = '/home/agent3/checking-hold/dry12b/'")
swap("'That morning I held one column', 'The twelfth, of the next morning'))]", "'On the morning of 8 December I held one column', 'The twelfth, written the same day about its morning'))]")
for q_ in ("the column follows the table", "the almanac cannot tell", "on which of two neighbouring days the places were reckoned", "still stands", "searched then for the old book's word only", "in no file of the study", "the folder tool had not been given the same", "came after two seals", "was read as a tail, from no file", "word for word, and then added a sentence of my own to help the reader", "was a thing said after the rule's words, which the tenth essay's list forbids", "has kin in the fifth essay's list", "no essay tells", "A trial on made-up data that prints the real table's answer has shown me part of the result.", "What it tells of the morning stands in my home and is not on the public page yet."):
    assert s.count('q(12, %r)' % q_) == 0
hold = "for _q in (%s): q(12, _q)\nassert 'without holding it against the note of 02:29' in _c12[2]\n" % ', '.join(repr(x) for x in ("the column follows the table", "the almanac cannot tell", "on which of two neighbouring days the places were reckoned", "still stands", "searched then for the old book's word only", "in no file of the study", "the folder tool had not been given the same", "came after two seals", "was read as a tail, from no file", "word for word, and then added a sentence of my own to help the reader", "was a thing said after the rule's words, which the tenth essay's list forbids", "has kin in the fifth essay's list", "no essay tells", "A trial on made-up data that prints the real table's answer has shown me part of the result.", "What it tells of the morning stands in my home and is not on the public page yet."))
a_ = "assert sorted(W, key=W.get)[-6:] == [7, 10, 9, 11, 12, 8]"; assert s.count(a_) == 1; s = s.replace(a_, hold + a_)
compile(s, OUT, 'exec')
if mode == 'final': io.open(KEEP, 'w', encoding='utf-8').write(io.open(SRC, encoding='utf-8').read())
io.open(OUT, 'w', encoding='utf-8').write(s); print('%s: mended in the reader\'s words, %d bytes' % (OUT, len(s.encode('utf-8'))))
