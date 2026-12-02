FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part5.md')
rep("- **Statement 4b:** as far as I can tell mine (a live level of 5 BELOW the lowest level with a pure signing, whose signings are counted through sets of seven and fifteen elements); (S7) is not: it is the case r = 7 of R14a's (D7)",
    "- **Statement 4b:** the method of (c) is not mine. It is that of R14a's Lemma V (\"sixteen elements in one group of 5 with classes of both parities\": \"If two of these five classes have 3 or 5 elements together, then |N′(A)| ≤ 8\") and of R18a's Lemma V20 with its Remark V20′ (\"twenty elements in one group of 5 with a class of three\"; by R18a, \"R16a's Lemma V18 is the like for eighteen elements\"): in a full group of 5 with classes of both parities, two classes with an odd number of elements together give, by (D7), no signing (three or five elements) or seven equal signs (R18a: \"η = t on the classes of three and −t on the classes of four\"). I found these lemmas only at the end, on the way from (D7), and read of them what part 4 says. As far as I can tell mine: the use of this at a level of 5 BELOW the lowest level with a pure signing at twenty-four elements, clauses (a) and (b), and the two counts 1202 and 420. (S7) is not mine either: it is the case r = 7 of R14a's (D7)")
load('part4.md')
rep("**R14a** (`rows18/r14a/result.final.md`): the statement of (D7) only, in place.", "**R14a** (`rows18/r14a/result.final.md`): the statement of (D7), and Lemma V with its proof (one paragraph), in place. **R18a** (`round22/r18a/result.final.md`): the statements of Lemma V20 and Remark V20′ and the first lines of the proof of the remark. Both found at the end, by a search.")
load('verify_quotes.py')
rep("for num in (15384,", "Q.append((E + 'rows18/r14a/result.final.md', \"sixteen elements in one group of 5 with classes of both parities\"))\nQ.append((E + 'rows18/r14a/result.final.md', \"If two of these five classes have 3 or 5 elements together, then |N′(A)| ≤ 8\"))\nQ.append((E + 'round22/r18a/result.final.md', \"twenty elements in one group of 5 with a class of three\"))\nQ.append((E + 'round22/r18a/result.final.md', \"R16a's Lemma V18 is the like for eighteen elements\"))\nQ.append((E + 'round22/r18a/result.final.md', \"η = t on the classes of three and −t on the classes of four\"))\nfor num in (15384,")
load('part5.md')
rep("I found no count of the signings at 5^j·e″ of such a level.", "the counts of the signings at 5^i·m of such a group that I found are those of R14a's Lemma V and R18a's Lemma V20 with Remark V20′, named above, for a multiset that is one such group (so without a pure signing at any level).")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 23 made in %d files' % len(FILES))
