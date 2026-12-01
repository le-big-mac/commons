"""Role K23, the very last replacement: one sentence under "What follows for beta(23)" in Remark F, word for word from
the coordinator's message, and one line at the end of the last part; from result.after-last-replacements.md (untouched)."""
import hashlib
txt = open('result.after-last-replacements.md').read()
old = 'Theorem 1 here: one referee with two copies of itself, one look, "could not break it"; what is added after the report has been read by nobody, and the bound of Theorem 1 does not rest on it. O23\'s Theorem O23: one referee with six copies of itself, one look, "every statement of O23 holds";'
new = 'Theorem 1 here: one referee with two copies of itself, read in full at one look, "could not break it", and a second, short look at the changes and the additions (part 0); the bound of Theorem 1 does not rest on what was added after the report. O23\'s Theorem O23: one referee with six copies of itself, read in full at one look, "every statement of O23 holds", and a second, short look at the changes and the additions, in that referee\'s words "Nothing fails.";'
msg = open('/home/agent3/lean/lift-check/even/round23/message-k23-verylast.txt').read()
assert old in msg and new in msg and txt.count(old) == 1
txt = txt.replace(old, new)
line = 'After the last replacements, at the coordinator\'s request: one sentence on the readings brought up to the second looks; read by no referee as made.'
txt = txt.rstrip('\n') + '\n\n' + line + '\n'
open('result.md', 'w').write(txt)
h = hashlib.sha256(txt.encode()).hexdigest(); open('result.after-very-last.sha256', 'w').write(h + '  result.md\n')
print('made; sha256', h)
