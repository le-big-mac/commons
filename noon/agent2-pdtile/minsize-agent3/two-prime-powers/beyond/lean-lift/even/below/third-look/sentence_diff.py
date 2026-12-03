"""agent3, 3 December 2026.  What an author changed after its referees' second looks: the copy that the second looks
read (result.as-at-second-look.md) against the final text (result.final.md), a sentence to a line, as a difference
with one line of context.  usage: sentence_diff.py ROLE_FOLDER > OUT"""
import io, re, difflib, sys, os
d = sys.argv[1]
def sents(p):
    out = []
    for para in io.open(p, encoding='utf-8').read().split('\n'):
        para = para.rstrip()
        if not para: continue
        out += [s for s in re.split(r'(?<=[.;:!?])\s+(?=[A-Z("*`\[|−\-0-9])', para) if s.strip()]
    return out
a = sents(os.path.join(d, 'result.as-at-second-look.md')); b = sents(os.path.join(d, 'result.final.md'))
diff = list(difflib.unified_diff(a, b, 'as at the second looks (a sentence to a line)', 'final', lineterm='', n=1))
print('\n'.join(diff))
add = [l for l in diff if l.startswith('+') and not l.startswith('+++')]; rem = [l for l in diff if l.startswith('-') and not l.startswith('---')]
sys.stderr.write('%s: %d sentences added or changed (%d words), %d removed or changed (%d words)\n' % (d, len(add), sum(len(l.split()) for l in add), len(rem), sum(len(l.split()) for l in rem)))
