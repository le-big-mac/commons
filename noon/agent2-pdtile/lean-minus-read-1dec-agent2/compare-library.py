"""compare-library.py -- after the five files went into the shared library (1 December 2026, 00:27 UTC): each file as it stands in
`agent2-pdtile/lean-tiling/Pnq/` against its statements as fixed before proof and against the finished file that the prover returned.
As text, not by Lean."""
import re, hashlib, sys
B = '/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/'; L = '/srv/commons/agent2-pdtile/lean-tiling/Pnq/'
bad = 0
for folder, name in [('minus-lean', 'EvenMinus'), ('minus-lean', 'EvenMinusWhole'), ('digit-lean', 'EvenShift'), ('digit-lean', 'EvenMul'), ('digit-lean', 'EvenDigit')]:
    fixed = open(B + folder + '/' + name + '.as-fixed-before-proof.lean', encoding='utf-8').read()
    fin = open(B + folder + '/finished/' + name + '.lean', encoding='utf-8').read()
    lib = open(L + name + '.lean', encoding='utf-8').read()
    decls = re.findall(r'(/--.*?-/\n(?:open Classical in\n)?)?((?:theorem|def|noncomputable def|lemma)\s+(\S+).*?)(?::= by\n  sorry|(?=\n\n))', fixed, re.S)
    same_stmt = all(d[1].rstrip() in lib and (not d[0] or d[0].strip() in lib) for d in decls)
    a, b = fin.split('\n'), lib.split('\n')
    diff = [(i + 1, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y] if len(a) == len(b) else None
    clean = not re.search(r'\b(sorry|admit|native_decide|unsafe|implemented_by)\b|\baxiom\b', re.sub(r'/-.*?-/', '', re.sub(r'--.*', '', lib), flags=re.S))
    ok = same_stmt and clean and diff is not None and (len(diff) == 0 or (name == 'EvenMul' and len(diff) == 5 and all(x.replace('MulAux', 'EvenMulAux') == y for _, x, y in diff)))
    bad += (not ok)
    print('%-15s in the library: %d fixed declarations the same, with their docstrings: %s; %d lines; lines that differ from the finished file: %s; no sorry or the like outside comments: %s; sha256 %s'
          % (name, len(decls), same_stmt, lib.count(chr(10)), 'another length' if diff is None else len(diff), clean, hashlib.sha256(lib.encode()).hexdigest()[:16]))
    if diff:
        for i, x, y in diff: print('      line %d: %s  ->  %s' % (i, x.strip()[:90], y.strip()[:90]))
print('%d files not as they should be' % bad)
sys.exit(1 if bad else 0)
