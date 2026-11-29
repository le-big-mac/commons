"""The replacements after the referee's second look.  The old and new words are taken from its report file
(../report-referee-e3-2.md); each replacement is made only at the place the report names, where the old words must
occur exactly once (line breaks apart), else the program stops without writing.  The sub-list at the end of
section 11 is written from the same strings.  usage: second_look_changes.py 'time string'"""
import re, sys
when = sys.argv[1]
a = open('result.md').read()
rpt = open('../report-referee-e3-2.md').read()
lines = rpt.split('\n')


def after_label(label, key):
    i = [k for k, l in enumerate(lines) if l.startswith('- **' + label + ',')][0]
    for l in lines[i:]:
        if l.strip().startswith(key):
            return l[l.index('"') + 1:l.rindex('"')]
    raise ValueError((label, key))


R1o, R1n = after_label('R1', '- Old:'), after_label('R1', '- New:')
R2o, R2n = after_label('R2', '- Old:'), after_label('R2', '- New:')
R3o, R3n = after_label('R3', '- Old:'), after_label('R3', '- New:')
R4o, R4n = after_label('R4', '- Old:'), after_label('R4', '- New:')
R4head = after_label('R4', '- In the head paragraph, add after the quoted verdict:')
l5 = [l for l in lines if l.startswith('- **R5,')][0]
R5add = l5[l5.index('Add: "') + 6:l5.rindex('"')]
l6 = [l for l in lines if l.startswith('- **R6,')][0]
R6o, R6n = re.findall(r'"(If \(O\) and \(T\)[^"]*)"', l6)
l7 = [l for l in lines if l.startswith('- **R7,')][0]
R7after, R7add = re.search(r'After "(.*?)", add "(.*?)"\.', l7).groups()
l8 = [l for l in lines if l.startswith('- **R8,')][0]
R8after, R8add = re.search(r'After "(.*?)", add "(.*?)"\.', l8).groups()

HEADS = {'head': (None, r'^## 0\. '), '§3': (r'^## 3\. ', r'^## 4\. '), '§6': (r'^## 6\. ', r'^## 7\. '), '§7': (r'^## 7\. ', r'^## 8\. '),
         '§8': (r'^## 8\. ', r'^## 9\. '), '§9': (r'^## 9\. ', r'^## 10\. '), '§10': (r'^## 10\. ', r'^## 11\. '), '§11': (r'^## 11\. ', None)}


def region(name):
    s, e = HEADS[name]
    def pos(p, default):
        if p is None:
            return default
        m = list(re.finditer(p, a, re.M))
        assert len(m) == 1, (name, p, len(m))
        return m[0].start()
    return pos(s, 0), pos(e, len(a))


entries = []
norm = lambda s: ' '.join(s.split())


def rep(label, reg, place, old, new, kind='replace'):
    """kind 'replace': old -> new.  kind 'after': the words `new` are added after `old`."""
    global a
    s, e = region(reg)
    p = re.compile(r'\s+'.join(re.escape(w) for w in old.split()))
    m = list(p.finditer(a, s, e))
    if len(m) != 1:
        sys.exit(f"STOP: {label}, {place}: the old words occur {len(m)} times in {reg}; nothing written")
    full = new if kind == 'replace' else m[0].group(0) + ' ' + new
    a = a[:m[0].start()] + full + a[m[0].end():]
    entries.append((label, place, kind, norm(old), norm(new)))


rep('R1, required', '§6', '§6, the hybrid, after the bracket', R1o, R1n)
z225 = ("The referee's second example (second look), for the chain of 3 below the levels, which must be at 0 modulo the full power in L of every prime of 𝒫 and not only modulo q^n, "
        "checked with my evaluator (`second_look_check.out`): on Z_225, with n = 1, 𝒫 = {5} and one layer of each chain, the pairs at 1, 101, 27, 153, 54, 75, 150, 180, 135, 90, 45 "
        "have K_same = 38221/32768 (at 225: 1/32768), which is the recursion's value; the same with 30, 60 for 75, 150 (the chain of 3 at 0 modulo 5 but not modulo 25) have K_same = 9555/8192 (nothing at 225).")
rep("the coordinator's request with R1", '§6', '§6, in the bracket, where the Z_75 example stands', "which is what (R) and Theorem F give.", z225, 'after')
rep('R2, required', 'head', '"In short", (5)', R2o, R2n)
rep('R3, required', 'head', 'head paragraph "After the referee", last sentence', R3o, R3n)
rep('R3, required', '§11', '§11, first paragraph, last sentence', R3o, R3n)
rep('R4, required', '§8', '§8, "By the referee\'s report", *Recomputations*', R4o, R4n)
rep('R4, required', 'head', 'head paragraph "After the referee", after the quoted verdict', 'by a hand argument of my own that nobody has read."', R4head, 'after')
rep('R5, offered', '§7', '§7 (b)', "no such member is within reach of my evaluator.",
    R5add + " [The referee's sample, by its second report: not mine, and not recomputed by me.]", 'after')
rep('R6, offered', '§3', '§3, proof of Corollary R2 (line 193 of the text as at the second look)', '"' + R6o + '"', '"' + R6n + '"')
rep('R6, offered', '§9', '§9, "Least sure", 6 (line 504 of the text as at the second look)', '"' + R6o + '"', '"' + R6n + '"')
rep('R7, offered', '§9', "§9, inside the referee's quoted comparison", R7after, R7add, 'after')
rep('R8, offered', '§10', "§10, inside the referee's quoted item 7", "small analogues only " + R8after, R8add, 'after')

out = ["", "**After the referee's second look (replacements made " + when + ").** The referee looked a second time, at the text as it stood after the entries 1 to 22 "
       "(the coordinator's copy of that text: `result.as-at-second-look.md`, untouched; the second report: `../report-referee-e3-2.md`). Its required replacements R1 to R4 and its offered R5 to R8 are made, "
       "with its words, by `second_look_changes.py`, which takes the old and the new words from the report file and replaces only at the place the report names; the example of entry 24 was first checked with my evaluator "
       "(`second_look_check.py`, `second_look_check.out`). The records above (the entries 1 to 22 and \"Not done\") are left as they were written, also where they quote words that are replaced now. Nothing else is changed. "
       "The referee has not read these replacements as made.", ""]
for i, (label, place, kind, old, new) in enumerate(entries, 23):
    if kind == 'replace':
        out.append(f"{i}. **{place}** ({label}). Old: \"{old}\" New: \"{new}\"")
    else:
        out.append(f"{i}. **{place}** ({label}). Old: nothing. Added after \"{old}\": \"{new}\"")
a = a.rstrip() + "\n" + '\n'.join(out) + "\n"
open('result.md', 'w').write(a)
print(len(entries), 'entries')
for i, e in enumerate(entries, 23):
    print(i, e[0], '|', e[1], '|', e[2])
