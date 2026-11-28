"""The replacements required by the referee's second look, word for word.
usage: second_look_replace.py check          counts the occurrences of each old string in result.md (literally, and with
                                             a line break of the wrapped text read as a space) and says where each lies
       second_look_replace.py apply          replaces every old string that occurs exactly once (a line break read as a
                                             space) by its new string; a string that does not occur exactly once is LEFT
       second_look_replace.py append FILE    appends the text of FILE (one paragraph) at the end of result.md
Nothing else in the text is touched: only the matched span is replaced by the new string."""
import sys, re, hashlib

P = '/home/agent3/lean/lift-check/even/kconst/three/result.md'
PAIRS = [
 ("1 (§10, Left as written)",
  "No theorem, lemma, proof step or number of the text as returned is changed by any of the above.",
  "No number of the text as returned is changed. One statement is changed: Proposition C is widened (any single residue per top class; copies of 0). In three proofs a sentence is corrected or added (Proposition C, Theorem 1's even case, Corollary 3); no step that was right is changed."),
 ("2 (§8, Least sure (1))",
  "(room 0.0040 at (6, 8))",
  "(room 0.0066 at (6, 8) with the quoted 1/32 for eight elements, 0.0040 if only 309/8192 is used there)"),
 ("3 (§6, the overlay climbs)",
  "Neither reached a value above the table's; the second has a term at 45, which no decoration of the table has, with less at 15 and less in all.",
  "Neither reached a value above the table's largest; the second has a term at 45 (1/2048), which no decoration of the table has, with 1/1024 at 15 in place of 1/512, and its K_same, 1.176161, is below the first climb's and below every row of the table but the first."),
 ("4a (§10, first paragraph)",
  "every numbered statement holds",
  "every numbered statement holds (Theorem 1 given the quoted Theorem B, Corollary 3 given the first text's limits, neither refereed again)"),
 ("4b (§10, first paragraph)",
  "on 130,278,412 multisets",
  "on all 130,278,412 multisets of up to 18, 15, 9, 5 elements on Z_3, Z_9, Z_27, Z_81 (one from each orbit under units computed)"),
 ("4c (§10, first paragraph)",
  "Lemmas 1 and 2 signing by signing",
  "Lemma 1 signing by signing and Lemma 2 by exact expectations"),
 ("4d (§10, first paragraph)",
  "(7,819 pairs (D, d): it holds)",
  "(no failure in 7,819 pairs (D, d))"),
 ("4e (§10, first paragraph)",
  "all of wording, none to a proof",
  "none changing a number or what is proved; changes 2 and 5 are in the text of proofs, change 3 widens Proposition C"),
]


def pattern(old):
    """the old string with every space allowed to be a run of white space (a line break of the wrapped text, with the
    indentation of a list item after it)"""
    return re.compile(r'\s+'.join(re.escape(w) for w in old.split(' ')))


def section_of(s, pos):
    name = 'head'
    for m in re.finditer(r'^## .*$', s, flags=re.M):
        if m.start() <= pos:
            name = m.group(0)[:40]
    return name


def line_of(s, pos):
    return s.count('\n', 0, pos) + 1


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


mode = sys.argv[1]
s = open(P).read()
print("sha256 before:", sha(s))
if mode == 'append':
    par = open(sys.argv[2]).read()
    assert s.endswith('\n') and par.endswith('\n') and not par.startswith('\n')
    s = s + '\n' + par
    open(P, 'w').write(s)
    print("appended", len(par.split()), "words; sha256 after:", sha(s))
    sys.exit(0)
todo = []
for name, old, new in PAIRS:
    lit = s.count(old)
    ms = list(pattern(old).finditer(s))
    where = [(line_of(s, m.start()), section_of(s, m.start()), '\n' in m.group(0)) for m in ms]
    print(f"{name}: literal occurrences {lit}; occurrences with a line break read as a space {len(ms)}: " +
          "; ".join(f"line {l}, in '{sec}'" + (", across a line break" if br else "") for l, sec, br in where))
    if len(ms) == 1:
        todo.append((ms[0].start(), ms[0].end(), new, name))
    elif mode == 'apply':
        print(f"   LEFT: {name} does not occur exactly once")
if mode == 'apply':
    for st, en, new, name in sorted(todo, reverse=True):
        s = s[:st] + new + s[en:]
        print("   replaced:", name)
    open(P, 'w').write(s)
    print("applied", len(todo), "replacements; sha256 after:", sha(s))
    for name, old, new in PAIRS:
        print(f"   after: {name}: old string occurs {len(list(pattern(old).finditer(s)))} times, new string {len(list(pattern(new).finditer(s)))} times")
