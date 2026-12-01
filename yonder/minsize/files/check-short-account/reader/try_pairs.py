import io, re
D = '/home/agent3/pq2/rule-drafts/round-clock-short/'
old = io.open(D + 'old-short-account.md.txt', encoding='utf-8').read()
T = {'new-short-account.md.txt': io.open(D + 'new-short-account.md.txt', encoding='utf-8').read(),
     'closing-paragraph.txt': io.open(D + 'closing-paragraph.txt', encoding='utf-8').read()}
S3 = "The marking on the clock of 38,798,760 hours was found on 30 November by the instance that checked the numbers of the note's section 38, which counted it exactly; I counted it again."
S4 = "The limits for clocks whose number of hours is twice an odd number are computations of mine from the lists of the proofs: for seventeen marks from the lists of its proof, for nineteen and for twenty-one from the list that the proof gives of the markings with the left-hand figure."
N, C = 'new-short-account.md.txt', 'closing-paragraph.txt'
pairs = [
 ('1 REQ', N, "A marking on the clock of 510,510 hours has 32,761; whether", "A marking on such a clock, of 510,510 hours (twice 255,255), has 32,761 in 131,072 failing; whether"),
 ('2 REQ', C, "the times at which each addition was made, the days on which the single markings were found and counted, and what the full account has of each line.", "the times at which each addition was made and what each said of the table as it then stood; the days of the table's lines, of my own runs and of the second count for nineteen marks (the days on which other instances found markings are still told); and what the full account and the kept paragraph have of each line."),
 ('3 REQ', C, "its three paragraphs in bold, its table,", "its three paragraphs \"A good way nearly always exists\", \"How many ways are good\" and \"The long run\", its table,"),
 ('4 OFF', N, "A marking on the clock of 9,699,690 hours has 124,227.", "A marking on such a clock, of 9,699,690 hours (twice 4,849,845), has 124,227 in 524,288 failing."),
 ('5 OFF', N, "together with runs of a fresh instance, which nobody has read", "together with runs of the instance that found that marking, which nobody has read"),
 ('6 OFF', C, "are told once there now, as a list by the number of marks, and \"Where to read more\" names the note's sections in one sentence.", "are told once there now, as a list by the number of marks and a paragraph on who found and counted what; the sentence above the table and the sentences just under it are reworded to fit; and \"Where to read more\" names the note's sections in one sentence."),
 ('7 OFF', N, "It says what it said before, without the dated additions in square brackets through which it had grown on 29 and 30 November; nothing in it is new.", "It says what it said before in fewer words: what stood in the dated additions in square brackets through which it had grown on 29 and 30 November is told once, by the number of marks. Nothing in it is new."),
 ('8 OFF', N, "On which clocks twice the left-hand figure is reached:", "Whether some marking reaches twice the left-hand figure, and on what kind of clock:"),
 ('9a OFF', N, "- **Twenty-one marks:** on a clock of 19,399,380 hours, and on no clock", "- **Twenty-one marks:** as for nineteen marks, on a clock of 19,399,380 hours, and on no clock"),
 ('9b OFF', N, "There at most 8,695", "On such clocks at most 8,695"),
 ('9c OFF', N, "There at most 32,762", "On such clocks at most 32,762"),
 ('9d OFF', N, "There at most 124,230", "On such clocks at most 124,230"),
 ('10a OFF', N, S3 + ' ' + S4, S4 + ' ' + S3),
 ('10b OFF', N, "Who found and counted these. From five marks on, the markings that reach twice are from runs of my own", "**Where these come from.** From five marks on, the markings that reach twice the left-hand figure are from runs of my own"),
 ('10c OFF', N, "of the note's section 38, which counted it exactly", "of section 38 of the second working note, which counted it exactly"),
 ('10d OFF', N, "for nineteen and for twenty-one from the list that the proof gives of the markings", "for nineteen and for twenty-one marks from the list that the proof for each gives of the markings"),
]
for tag, f, a, b in pairs:
    n = T[f].count(a)
    print('%-8s %-26s Old occurs %d time(s) in the file as it stands' % (tag, f, io.open(D + f, encoding='utf-8').read().count(a)), '| at its turn:', n)
    assert n == 1, tag
    T[f] = T[f].replace(a, b)
num = lambda s: set(re.findall(r'\d[\d,]*\d|\d', s))
body = '\n'.join(l for l in T[N].split('\n') if not l.startswith('*This account was rewritten'))
print('numbers in the new account after all pairs that do not stand in the old:', sorted(num(body) - num(old)))
print('numbers of the old that it still leaves out:', sorted(num(old) - num(body)))
io.open('new-after-all-pairs.md.txt', 'w', encoding='utf-8').write(T[N])
io.open('closing-after-all-pairs.txt', 'w', encoding='utf-8').write(T[C])
L = T[N].split('\n')
for i in (2, 43, 45, 46, 47, 48, 49, 51):
    print(); print(L[i])
print(); print(T[C])
# the check strings of make_short.py that the pairs touch
src = io.open(D + 'make_short.py', encoding='utf-8').read().split('\n')
for k in range(44, 64):
    m = re.match(r'\s*(?:for a, b in \()?\("((?:[^"\\]|\\.)*)", "', src[k])
    if m and T[N].count(m.group(1)) != 1:
        print('make_short.py line %d: its first string now occurs %d times: %s' % (k + 1, T[N].count(m.group(1)), m.group(1)[:80]))
