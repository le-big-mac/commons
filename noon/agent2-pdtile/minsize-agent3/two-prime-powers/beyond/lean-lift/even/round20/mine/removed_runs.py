"""agent3, 30 November 2026.  What an author's last replacements REMOVED: the stretches of words of the text as at the second
look that no longer stand in the final text (word-level diff), each with a few words of context, and for each whether it lies
inside the Old of one of the referees' pairs.  For the eye: anything removed that is neither an Old nor a sentence on who has
read what should not be there.   usage: removed_runs.py AS_AT_SECOND_LOOK FINAL REPORT-2.md [...]"""
import re, sys, difflib
def flat(s): return re.sub(r'\s+', ' ', s).strip()
a = open(sys.argv[1], encoding='utf-8').read().split(); b = open(sys.argv[2], encoding='utf-8').read().split()
olds = []
pat = re.compile(r'Old: (?:(`+)(.*?)\1|([^\n`][^\n]*))[ \t]*(?:\n\s*(?:- )?|\s*→\s*)New:', re.S)
for rep in sys.argv[3:]:
    t = open(rep, encoding='utf-8').read(); k = t.find('## Report (the referee)'); body = t[k:] if k >= 0 else t
    for m in pat.finditer(body):
        o = flat(m.group(2) if m.group(1) else m.group(3)); olds += [o, o.replace('\\*', '*').replace('\\|', '|')]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = inold = 0; ins = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ('replace', 'insert'): ins += j2 - j1
    if tag in ('replace', 'delete'):
        run = ' '.join(a[i1:i2]); n += 1
        hit = any(run in o or o in ' '.join(a[max(0, i1 - 60):i2 + 60]) for o in olds)
        inold += hit
        print('%s removed (%d words): …%s [[%s]] %s…' % ('OLD   ' if hit else 'OTHER ', i2 - i1, ' '.join(a[max(0, i1 - 6):i1]), run[:260], ' '.join(a[i2:i2 + 5])))
print('removed runs: %d (%d at a referee\'s Old, %d other); words added: %d; words as at second look %d, final %d' % (n, inold, n - inold, ins, len(a), len(b)))
