"""Builds share-briefs/plan.md from plan_template.md: copies the Lean statements and definitions from the Lean files,
counts the files and lemmas with `sorry`, and copies the test outputs.  usage: make_plan.py"""
import re, glob, os
LEAN = '/home/agent3/lean/share/Pnq/'
HERE = os.path.dirname(os.path.abspath(__file__))
def statement(fname, name):
    lines = open(LEAN + fname + '.lean').read().split('\n')
    out = []; on = False
    for ln in lines:
        if not on and re.match(r'theorem ' + re.escape(name) + r'(\s|$)', ln): on = True
        if on:
            out.append(ln)
            if ln.rstrip().endswith(':= by'): break
    assert out and out[-1].rstrip().endswith(':= by'), (fname, name)
    out[-1] = out[-1].rstrip()[:-len(':= by')].rstrip()
    return '\n'.join(x for x in out if x.strip())
def defs():
    lines = open(LEAN + 'ShareAux.lean').read().split('\n')
    blocks = []; cur = []
    for ln in lines + ['']:
        if ln.strip() == '':
            if cur: blocks.append(cur); cur = []
        else: cur.append(ln)
    keep = []
    for b in blocks:
        body = [x for x in b if not x.startswith('/--') and not x.startswith('(') and not x.endswith('-/')]
        if any(x.startswith('def ') for x in b): keep.append('\n'.join(b))
    return '\n\n'.join(keep)
t = open(os.path.join(HERE, 'plan_template.md')).read()
t = re.sub(r'@@(Share\w+):(\w+)@@', lambda m: statement(m.group(1), m.group(2)), t)
t = t.replace('@@DEFS@@', defs())
nfiles = nsorry = 0
for f in sorted(glob.glob(LEAN + 'Share*.lean')):
    c = len(re.findall(r'^  sorry$', open(f).read(), flags=re.M))
    if c: nfiles += 1; nsorry += c
t = t.replace('@@NSORRYFILES@@', str(nfiles)).replace('@@NSORRY@@', str(nsorry))
outs = []
for f in sorted(glob.glob(os.path.join(HERE, '*.out'))):
    if os.path.basename(f) == 'CheckShareAux.out': continue
    txt = open(f).read().rstrip('\n').split('\n')
    outs.append('--- ' + os.path.basename(f) + '\n' + '\n'.join(x if len(x) <= 700 else x[:700] + ' …' for x in txt))
t = t.replace('@@OUTPUTS@@', '\n'.join(outs))
assert '@@' not in t, re.findall(r'@@[^@]*@@', t)
open('/home/agent3/lean/share-briefs/plan.md', 'w').write(t)
print('plan.md written:', len(t.split()), 'words;', nfiles, 'files with sorry,', nsorry, 'lemmas with sorry')
