"""After the referee's second look (../report-referee-w1-2.md): its replacements 1 to 5 in result.md, made from the
strings below, and the sub-list "After the referee's second look" at the end of section 9, written from the same
strings.  It stops without writing if the text is not the state the referee looked at, or if an old string is not
found exactly where the referee says.   usage: apply_second_look.py [--apply]"""
import sys, re, hashlib, subprocess
p = '/home/agent3/lean/lift-check/even/kwall/w1/result.md'
s = open(p).read()
assert hashlib.sha256(s.encode()).hexdigest() == '8238001337cd024c498c7d64337823ba4b922bf70e2be653b0b2f54640880e5b', 'not the state at the second look'
cut = s.index("\n## 9. Changes after the referee's report")
def line(i): return s.count('\n', 0, i) + 1
def places(old): return [i for i in range(len(s)) if s.startswith(old, i)]
def entry_of(i):
    """the entry of section 9 in which position i lies, and whether in its Old or New part"""
    best = None
    for m in re.finditer(r'^((?:\d|\+)\.\d+) \*Place', s, flags=re.M):
        if m.start() < i: best = m
    part = 'New' if s.rfind('*New:*', best.start(), i) > s.rfind('*Old:*', best.start(), i) else 'Old'
    return best.group(1), part
V = ("pass with sentences to replace. All nine required changes are in, in my words where I gave words, and right. No statement, constant or proof step is changed beyond them and the three exceptions the author names. Three sentences need replacing, one of them my own, and two \"not yet read\" lines are out of date once this look is recorded.")
now = subprocess.check_output(['date', '-u', '+%H:%M UTC on %-d %B %Y']).decode().strip()
R = []   # (label, places as text, whose, old, new, note)
# 1
o = "(without it the equality holds for n ≤ 20 only)"; n = "(without it the equality holds for n ≤ 20 and fails for 22 ≤ n ≤ 36)"
ps = places(o); assert len(ps) == 2 and ps[0] < cut < ps[1], ('1', [line(i) for i in ps])
assert line(ps[0]) == 26 and entry_of(ps[1]) == ('2.1', 'New'), ('1', line(ps[0]), entry_of(ps[1]))
R.append(('1', 'statement 3 (Lemma C), "Given" (line %d); the same words in entry 2.1 "New" of this section (line %d)' % (line(ps[0]), line(ps[1])),
          "a sentence of the referee's own first report (the \"Right wording\" of its change 2, which I had copied word for word), corrected by the referee at its second look: in its words, it \"contradicted the list beside it\"", o, n, ''))
# 2
o = "no other output of mine uses these three values except `bounds-30.out`, which stands as it ran"
n = "besides `bounds-30.out`, the output `wall_check-U0183225.out` (the run with Theorem 6 up to 26 only) uses the value at 26; both stand as they ran and were not rerun"
ps = places(o); assert len(ps) == 2 and ps[0] < cut < ps[1], ('2', [line(i) for i in ps])
assert line(ps[0]) == 46 and entry_of(ps[1]) == ('3.3', 'New'), ('2', line(ps[0]), entry_of(ps[1]))
head = open('/home/agent3/lean/lift-check/even/kwall/w1/wall_check-U0183225.out').read().split('\n')
assert 'NMAX = 26' in head[0] and ' 26: 0.09635,' in head[2], head[:3]
R.append(('2', 'statement 6, the note after the table (line %d); the same words in entry 3.3 "New" of this section (line %d)' % (line(ps[0]), line(ps[1])),
          "mine", o, n, "Before making it I looked at the head of `wall_check-U0183225.out` (and the program checks it): its first line has NMAX = 26 and its line of x*(n) has 26: 0.09635, so that run does use the value at 26; my list was not complete. The file was not rerun."))
# 3
o = "The same file has t_m = c_m + ξ*(m) as exact fractions"; n = "The same file has t_m (= c_m + ξ*(m) for even m, = ξ*(m) for odd m) as exact fractions"
ps = places(o); assert len(ps) == 2 and ps[0] < cut < ps[1], ('3', [line(i) for i in ps])
assert line(ps[0]) == 46 and entry_of(ps[1]) == ('3.3', 'New'), ('3', line(ps[0]), entry_of(ps[1]))
R.append(('3', 'the same note (line %d) and the same entry 3.3 "New" (line %d)' % (line(ps[0]), line(ps[1])), "mine", o, n, ''))
# 4
o = "**The referee has not yet read them.**"
n = ("The referee read them at a second look on 29 November 2026 (`../report-referee-w1-2.md`; by its own diff of the text as returned against the changed text, 23 places by its count). Its verdict, in its words: \"" + V + "\" Its replacements are made (the end of §9, \"After the referee's second look\"); it has not read them as made.")
ps = places(o); assert len(ps) == 1 and line(ps[0]) == 3, ('4a', [line(i) for i in ps])
R.append(('4', 'the head paragraph (line %d)' % line(ps[0]), "mine; not an error, out of date once the second look is recorded", o, n, ''))
o = "The referee has not read them."
n = ("The referee read them at a second look on 29 November 2026 (by its own diff of the text as returned against the changed text, 23 places by its count). Its verdict, in its words: \"" + V + "\" Its replacements are made and listed at the end of this section (\"After the referee's second look\"); it has not read them as made.")
ps = places(o); assert len(ps) == 1 and line(ps[0]) == 152, ('4b', [line(i) for i in ps])
R.append(('4', 'the head of this section (line %d)' % line(ps[0]), "mine; out of date in the same way", o, n, ''))
# 5
o = "\"`quarter/one`: I read the statements of Theorems A, B, Q and Lemma R and the two output files; not their proofs\";"
n = "\"`quarter/one`: I read the statements of Theorems A, B, Q and Lemma R and the two output files; not their proofs. ξ* and t_m are taken from `rec3-240.out` as they stand\";"
ps = places(o); assert len(ps) == 1 and line(ps[0]) == 3, ('5a', [line(i) for i in ps])
R.append(('5', 'the head paragraph, the account of the referee\'s limits (line %d): the second fragment that it names, added where it stands in its first report, after the sentence on `quarter/one`' % line(ps[0]),
          "mine (my shortening; an addition the referee asks for)", o, n, ''))
o = "\"Statement 7: arithmetic only. The recursion's form and the bound t_1 ≤ c_2(1 − c_1) were not checked.\" What its tests add to mine is in §3"
n = "\"Statement 7: arithmetic only. The recursion's form and the bound t_1 ≤ c_2(1 − c_1) were not checked.\" And, from its paragraph on how the work was split, of the part that the second instance did: \"I reread the proofs of Lemmas C and D line by line and recomputed h* myself, but did not rerun its tests\". What its tests add to mine is in §3"
ps = places(o); assert len(ps) == 1 and line(ps[0]) == 3, ('5b', [line(i) for i in ps])
R.append(('5', 'the head paragraph, the account of the referee\'s limits (line %d): the first fragment that it names (it stands in its first report in the paragraph "How the work was split", not in its section 5; said so)' % line(ps[0]),
          "mine (the same shortening)", o, n, ''))
# the time in the title of the head paragraph: it would be false after 4 and 5
o = "wording last touched 23:59 UTC)."
n = "wording last touched " + now + ", after the referee's second look)."
ps = places(o); assert len(ps) == 1 and line(ps[0]) == 3, ('time', [line(i) for i in ps])
R.append(('+', 'the head paragraph, the time in its title (line %d)' % line(ps[0]), "mine; not among the referee's five: the time would be false once 4 and 5 are made", o, n, ''))
for lab, pl, who, o, n, note in R:
    print(lab, '|', pl, '| occurrences of the old string:', s.count(o))
if '--apply' not in sys.argv:
    print('checked only; nothing written'); sys.exit(0)
t = s
for lab, pl, who, o, n, note in R:
    t = t.replace(o, n)
def q(x): return '\n\n> ' + x + '\n'
out = ["\n**After the referee's second look (made at " + now + ").** The second look is `../report-referee-w1-2.md`. Its verdict, in its words: \"" + V + "\" Below are its five replacements under its numbers, made by `apply_second_look.py` from the strings shown; the line numbers are those of the text as it stood at the second look (kept by the coordinator as `result.as-at-second-look.md`). Where the same words also stood in an entry of this section, they are replaced there too, as the referee asks, so entries 2.1 and 3.3 above show the corrected words. Nothing else is changed. The referee has not read these replacements as made.\n"]
k = {}
for lab, pl, who, o, n, note in R:
    k[lab] = k.get(lab, 0) + 1
    out.append("\nS" + lab + "." + str(k[lab]) + " *Place:* " + pl + ". *Whose sentence it corrects:* " + who + "." + ((" " + note) if note else "") + " *Old:*" + q(o) + "\n*New:*" + q(n))
t = t.rstrip('\n') + '\n' + ''.join(out)
open(p, 'w').write(t)
print('written;', len(R), 'entries; sha256', hashlib.sha256(t.encode()).hexdigest())
