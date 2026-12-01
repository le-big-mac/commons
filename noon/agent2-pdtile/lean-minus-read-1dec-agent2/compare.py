"""compare.py -- my own reading aid for Yonder's five Lean files (1 December 2026): for each file, every declaration of the file as fixed
before proof (its docstring, and its statement from `theorem` or `def` to `:= by` or to the end of a definition) must stand character
for character in the finished file; the finished file must have no `sorry`, no `axiom`, no `native_decide`, no `admit`; and I list
every top-level declaration of the finished file that the fixed file does not have (lemmas added for the proof), with its namespace."""
import os, re, sys
B = '/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/'
FILES = [('minus-lean', 'EvenMinus'), ('minus-lean', 'EvenMinusWhole'), ('digit-lean', 'EvenShift'), ('digit-lean', 'EvenMul'), ('digit-lean', 'EvenDigit')]
bad = 0
for folder, name in FILES:
    fixed = open(B + folder + '/' + name + '.as-fixed-before-proof.lean', encoding='utf-8').read()
    fin_path = B + folder + '/finished/' + name + '.lean'
    fin = open(fin_path, encoding='utf-8').read()
    # declarations of the fixed file: docstring + statement
    decls = re.findall(r'(/--.*?-/\n(?:open Classical in\n)?)?((?:theorem|def|noncomputable def|lemma)\s+(\S+).*?)(?::= by\n  sorry|(?=\n\n))', fixed, re.S)
    print('%s/%s: %d declarations fixed' % (folder, name, len(decls)))
    for doc, stmt, nm in decls:
        stmt_clean = stmt.rstrip()
        in_fin = stmt_clean in fin
        doc_in = (doc.strip() in fin) if doc else True
        print('   %-45s statement in the finished file: %s; docstring: %s' % (nm, 'the same' if in_fin else 'DIFFERENT', 'the same' if doc_in else 'DIFFERENT'))
        bad += (not in_fin) + (not doc_in)
    for w in ('sorry', 'axiom ', 'native_decide', 'admit', 'unsafe', 'implemented_by', 'elab ', 'macro '):
        k = len(re.findall(r'\b' + re.escape(w.strip()) + r'\b', re.sub(r'/-.*?-/', '', re.sub(r'--.*', '', fin), flags=re.S)))
        if k: print('   FOUND %d of "%s" outside comments' % (k, w.strip())); bad += 1
    imports = re.findall(r'^import (\S+)', fin, re.M); print('   imports: ' + ', '.join(imports) + ('' if imports == re.findall(r'^import (\S+)', fixed, re.M) else '   (NOT the fixed file\'s imports: ' + ', '.join(re.findall(r'^import (\S+)', fixed, re.M)) + ')'))
    ns = re.findall(r'^namespace (\S+)', fin, re.M); extra = [m for m in re.findall(r'^(?:private )?(?:theorem|lemma|def|noncomputable def|instance|abbrev)\s+(\S+)', fin, re.M) if m not in [d[2] for d in decls]]
    print('   namespaces opened: %s; %d lines; declarations added for the proof: %d (%s)' % (', '.join(ns), fin.count('\n'), len(extra), ', '.join(extra[:12]) + (' ...' if len(extra) > 12 else '')))
print('%d things not as they should be' % bad)
sys.exit(1 if bad else 0)
