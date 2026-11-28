"""Reader's counts, from the posted folder only (no Lean).  usage: counts.py /home/agent3/lean/share-post"""
import sys, re, os, glob, hashlib
P = sys.argv[1]
sk = sorted(glob.glob(P + '/skeleton-as-fixed/*.lean')); fin = sorted(glob.glob(P + '/finished/*.lean'))
print('skeleton .lean files:', len(sk), '; finished .lean files:', len(fin))
print('finished lines (newline count):', sum(open(f, encoding='utf-8').read().count('\n') for f in fin))
# theorem declarations of the skeleton, by file
tot_sorry = 0; names = {}; lemma_files = []
for f in sk:
    t = open(f, encoding='utf-8').read(); b = os.path.basename(f)
    th = re.findall(r'^(?:private |protected )?(?:theorem|lemma) (\S+)', t, re.M)
    ns = re.findall(r'^namespace (\S+)', t, re.M)
    s = len(re.findall(r'\bsorry\b', t))
    names[b] = th; tot_sorry += s
    if s: lemma_files.append(b)
    print(f'  {b:16s} theorems {len(th):2d}  sorry {s:2d}  namespaces {ns}')
print('skeleton: files with sorry:', len(lemma_files), '; sorry in all:', tot_sorry,
      '; theorem declarations in all:', sum(len(v) for v in names.values()))
print('  theorems in files without sorry:', {b: v for b, v in names.items() if b not in lemma_files and v})
# every fixed theorem text (theorem NAME ... := by) once in the finished file
bad = 0; n = 0
for f in sk:
    b = os.path.basename(f); t = open(f, encoding='utf-8').read(); u = open(P + '/finished/' + b, encoding='utf-8').read()
    for m in re.finditer(r'^theorem (\S+)', t, re.M):
        rest = t[m.start():]; blk = rest[:rest.index(':= by') + 5]; n += 1
        if u.count(blk) != 1: bad += 1; print('   NOT ONCE:', b, m.group(1), u.count(blk))
print('fixed theorem texts up to ":= by":', n, '; not found exactly once in the finished file:', bad)
# same five files
for b in ('ShareDefs.lean', 'ShareAux.lean', 'ShareMain.lean', 'ShareQ.lean', 'ShareR.lean'):
    a = open(P + '/skeleton-as-fixed/' + b, 'rb').read(); c = open(P + '/finished/' + b, 'rb').read()
    print('  ', b, 'finished == skeleton:', a == c)
# hash lists
lst = [l.split() for l in open(P + '/SHA256-as-fixed').read().splitlines() if l.strip()]
print('SHA256-as-fixed lines:', len(lst))
for h, name in lst:
    cand = P + '/skeleton-as-fixed/' + os.path.basename(name) if name.startswith('Pnq/') else P + '/' + name
    ok = os.path.exists(cand) and hashlib.sha256(open(cand, 'rb').read()).hexdigest() == h
    if not ok: print('   MISMATCH or missing:', name, cand)
print('   (all others match the files in the posted folder)')
print('sha256 of SHA256-as-fixed:', hashlib.sha256(open(P + '/SHA256-as-fixed', 'rb').read()).hexdigest(), '; skeleton-list.sha256:', open(P + '/skeleton-list.sha256').read().strip())
# axioms file
ax = open(P + '/axioms-of-the-fixed-theorems.out', encoding='utf-8').read().splitlines()
dep = [l for l in ax if 'depends on axioms' in l]; err = [l for l in ax if 'error' in l]
three = [l for l in dep if l.endswith('depends on axioms: [propext, Classical.choice, Quot.sound]')]
axn = [re.match(r"'Share\.(\S+)'", l).group(1) for l in dep]
print('axioms file: lines', len(ax), '; "depends on axioms" lines', len(dep), '; of them exactly the three', len(three), '; error lines', len(err), '; distinct names', len(set(axn)))
for l in err: print('   ', l)
allsk = [x for v in names.values() for x in v]
print('  skeleton theorem names not among the axiom lines:', sorted(set(allsk) - set(axn)))
print('  axiom-line names not skeleton theorems:', sorted(set(axn) - set(allsk)))
# forbidden words in the finished files
pat = re.compile(r'\b(sorry|admit|native_decide|unsafe|opaque|implemented_by)\b|^\s*axiom\b|set_option')
pat2 = re.compile(r'^\s*(@\[|instance\b|notation\b|macro\b|attribute\b|local\b|set_option\b|syntax\b|elab\b|scoped\b|infix|prefix|postfix)|\bopen .* in\b|\bunseal\b|\bderiving\b')
pat3 = re.compile(r'^\s*(open|variable|universe|section|namespace|end|import|private|protected|noncomputable|omit|include|export|alias|abbrev|def|structure|inductive|class)\b')
for b in sorted(lemma_files):
    u = open(P + '/finished/' + b, encoding='utf-8').read().split('\n'); t = open(P + '/skeleton-as-fixed/' + b, encoding='utf-8').read().split('\n')
    h1 = [l for l in u if pat.search(l)]; h2 = [l for l in u if pat2.search(l)]
    k3 = sorted(set(l.strip()[:60] for l in u if pat3.match(l)) - set(l.strip()[:60] for l in t if pat3.match(l)))
    if h1 or h2: print('   ', b, 'escape/meaning lines:', h1[:3], h2[:3])
    kinds = {}
    for l in k3: kinds[l.split()[0]] = kinds.get(l.split()[0], 0) + 1
    print(f'   {b:14s} lines {len(u) - 1:3d}; new top-level keyword lines not in the skeleton: {kinds}', [l for l in k3 if l.split()[0] in ('open', 'variable', 'universe', 'import', 'section', 'namespace', 'omit', 'include', 'export', 'alias')])
