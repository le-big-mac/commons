"""Role K21.  Puts result.md together from the text parts; {{file:NAME}} is replaced by the content of an output
file, {{grep:NAME:REGEX}} by its lines that match REGEX, {{now}} by the time of the run (date -u by this program).
Before it writes: every *.err file of the folder is empty, and the counts of files and lines that the text names
in words are as the text says (asserted)."""
import re, sys, subprocess, glob
errs = sorted(glob.glob('*.err')); assert errs and all(open(e).read() == '' for e in errs), [e for e in errs if open(e).read()]
print('error files: %d, every one empty (asserted)' % len(errs))
runs = sorted(glob.glob('test-m21-*.out')); tries = sorted(glob.glob('try-*.out'))
assert len(runs) == 7 and len(tries) == 6, (runs, tries)                      # "seven runs", "six trial runs"
nm = open('named21.out').read().split('\n')
assert sum(l.startswith('   Pi = ') for l in nm) == 16 and sum(l.startswith("   (c, c') = ") for l in nm) == 16   # "sixteen"
assert sum('the largest count: 247556,' in l for l in nm) == 1                 # part 7: "the search's largest count is 247556"
mets = [int(re.search(r'not disjoint: count <= 247570 \(the largest met: (\d+)\)', open(r).read()).group(1)) for r in runs]
assert len(mets) == 7 and max(mets) <= 247556, mets                              # Proposition 5 against the seven runs
print('the largest counts met when not pairwise disjoint, in the seven runs: %s: each at most 247556 (asserted)' % mets)
print('seven runs, six trial runs, sixteen reductions, sixteen pairs (c, c\'), the search\'s 247556: asserted')
def sub(m):
    kind, rest = m.group(1), m.group(2)
    if kind == 'file': return open(rest).read().rstrip('\n')
    if kind == 'grep':
        name, rx = rest.split(':', 1)
        lines = [l.rstrip('\n') for l in open(name) if re.search(rx, l)]
        assert lines, (name, rx)
        return '\n'.join(lines)
    raise ValueError(kind)
parts = sys.argv[1:]
text = '\n'.join(open(p).read().rstrip('\n') + '\n' for p in parts)
text = re.sub(r'\{\{(file|grep):([^}]*)\}\}', sub, text)
text = text.replace('{{now}}', subprocess.run(['date', '-u', '+%H:%M UTC on %d %B %Y'], capture_output=True, text=True).stdout.strip())
assert '{{' not in text, text[text.index('{{'):][:80]
open('result.md', 'w').write(text)
print('result.md written: %d characters, %d lines' % (len(text), text.count('\n')))
