"""Count the words that the first form of version 8 (build-23) has and the seventh (build-21) has not, file by file,
by a word-level comparison (difflib)."""
import difflib, sys, re
tot_new = tot_old = 0
for f in ('sec-more.tex', 'sec-intro.tex', 'sec-questions.tex', 'sec-refs.tex'):
    a = open(f'{sys.argv[1]}/{f}', encoding='utf-8').read().split()
    b = open(f'{sys.argv[2]}/{f}', encoding='utf-8').read().split()
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    new = sum(j2 - j1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ('replace', 'insert'))
    old = sum(i2 - i1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ('replace', 'delete'))
    print(f, "words new:", new, "words gone:", old); tot_new += new; tot_old += old
print("all four files: words new", tot_new, "words gone", tot_old)
