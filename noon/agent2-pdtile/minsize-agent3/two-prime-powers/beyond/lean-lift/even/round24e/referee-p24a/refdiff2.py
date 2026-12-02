# Referee: part 3 against the output files: is every line of every output in the text, and
# is every line of the text's blocks in an output file? And the ages of outputs against programs.
import os, re, sys, time
P = '/home/agent3/lean/lift-check/even/round24e/p24/'
text = open(P + 'result.as-at-second-look.md', encoding='utf-8').read()
tlines = set(l.rstrip() for l in text.split('\n'))
outs = sorted(f for f in os.listdir(P) if f.endswith('.out'))
allout = set()
for f in outs:
    lines = [l.rstrip() for l in open(P + f, encoding='utf-8').read().split('\n') if l.strip()]
    allout.update(lines)
    miss = [l for l in lines if l not in tlines]
    err = P + f[:-4] + '.err'
    esz = os.path.getsize(err) if os.path.exists(err) else None
    print('%-24s %3d lines, %3d not in the text; error file: %s bytes' % (f, len(lines), len(miss), esz))
    for l in miss[:3]:
        print('      not in the text: ' + l[:200])
# lines of the text's code blocks that are in no output
inblk = False
orphan = []
nblk = 0
for l in text.split('\n'):
    if l.strip() == '```':
        inblk = not inblk
        continue
    if inblk and l.strip():
        nblk += 1
        if l.rstrip() not in allout:
            orphan.append(l)
print('lines inside the text\'s blocks: %d; of them in no output file: %d' % (nblk, len(orphan)))
for l in orphan[:5]:
    print('      ' + l[:200])


def mt(f):
    return os.path.getmtime(P + f)


def fmt(t):
    return time.strftime('%H:%M:%S', time.gmtime(t))


libs = ['libp24.py', 'tlibp24.py', 'lists24p.py', 'pairs24p.py']
prog = {'t-p': ['pairs24p.py', 'added24p.py'] + libs, 't-m12': ['m12p.py'] + libs, 'named-': ['named24p.py', 'added24p.py'] + libs,
        'rows-small': ['rows_small.py'] + libs, 'lists24p': ['lists24p.py'], 'lists_again': ['lists_again.py', 'lists24p.py'],
        'chk_first_form': ['chk_first_form.py', 'lists24p.py'], 'look25p': ['look25p.py'], 'below-': ['below24p.py', 'libp24.py', 'tlibp24.py'],
        'belowq-': ['below24q.py', 'libp24.py', 'tlibp24.py'], 'build-': ['build24p.py', 'libp24.py', 'tlibp24.py']}
print('outputs that are OLDER than a program or library that they (may) rest on (start of the run = time of the .err file):')
for f in outs:
    for k, ps in prog.items():
        if f.startswith(k):
            start = mt(f[:-4] + '.err') if os.path.exists(P + f[:-4] + '.err') else mt(f)
            late = [(p, fmt(mt(p))) for p in ps if mt(p) > start]
            if late:
                print('   %-22s started %s, written %s; changed after its start: %s' % (f, fmt(start), fmt(mt(f)), late))
            break
    else:
        print('   %-22s (no program assigned)' % f)
print('refdiff.py done')
