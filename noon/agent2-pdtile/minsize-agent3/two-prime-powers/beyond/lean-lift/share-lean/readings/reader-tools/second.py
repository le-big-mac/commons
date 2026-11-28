"""Second look: (1) the 54 names of axioms-of-every-theorem.out against the skeleton's theorems with their namespaces;
(2) every pair of apply_first_reading.py: is the new text in the file now, and is it found word for word in my report?"""
import re, os, glob, sys, ast
P = '/home/agent3/lean/share-post'
full = []
for f in sorted(glob.glob(P + '/skeleton-as-fixed/*.lean')):
    ns = []
    for l in open(f, encoding='utf-8').read().split('\n'):
        m = re.match(r'^namespace (\S+)', l)
        if m: ns.append(m.group(1)); continue
        m = re.match(r'^end (\S+)\s*$', l)
        if m and ns and ns[-1] == m.group(1): ns.pop(); continue
        m = re.match(r'^(?:private |protected )?(?:theorem|lemma) (\S+)', l)
        if m: full.append('.'.join(ns + [m.group(1)]))
out = open(P + '/axioms-of-every-theorem.out', encoding='utf-8').read().splitlines()
names = [re.match(r"'(\S+)' depends on axioms: \[propext, Classical\.choice, Quot\.sound\]$", l) for l in out]
print('lines:', len(out), '; lines that are exactly "<name> depends on axioms: [propext, Classical.choice, Quot.sound]":', sum(1 for m in names if m))
got = [m.group(1) for m in names if m]
print('different names:', len(set(got)), '; skeleton theorems with namespaces:', len(full), len(set(full)))
print('in the print, not in the skeleton:', sorted(set(got) - set(full)), '; in the skeleton, not in the print:', sorted(set(full) - set(got)))
print('names with a sub-namespace:', [n for n in got if n.count('.') > 1])
src = open(P + '/CheckShareAxiomsEvery.lean', encoding='utf-8').read().splitlines()
print('commands in CheckShareAxiomsEvery.lean:', sum(1 for l in src if l.startswith('#print axioms ')), '; same order as the output:', [l.split()[-1] for l in src if l.startswith('#print')] == got)
