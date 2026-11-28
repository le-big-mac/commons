#!/bin/bash
# Third check of the task "two factors at one divisor": the file after a dated note was added to its head comment.
# 0. hashes of the file as proved and of the file with the note;
# 1. the two differ only by lines added inside the head comment (before the first import);
# 2. both fixed blocks stand once each in the file with the note;
# 3. whole-word search of the file with the note for the escape hatches and for the words that could change a meaning;
# 4. in the third copy, which holds the file with the note: both statements as Lean prints them = the frozen prints;
#    axioms; the outputs are kept.
# usage: twofac-check3.sh
set -u
POST=/home/agent3/lean/twofac-post; SK=/home/agent3/lean/twofac-skeleton; SK2=/home/agent3/lean/twofac-skeleton2; ALL=/home/agent3/lean/twofac-all3; LOG=/home/agent3/lean/twofac-check3.log; W=~/lean/signs-briefs/lean1.sh
date -u +"third check started %H:%M:%S UTC %d %b %Y" > $LOG
echo "== 0. hashes" >> $LOG; (cd $POST && sha256sum -c SHA256-as-proved && sha256sum -c SHA256-finished) >> $LOG 2>&1
echo "the third copy's file is the file with the note: $(cmp -s $ALL/Pnq/TwoFactors.lean $POST/TwoFactors.lean && echo yes || echo NO)" >> $LOG
echo "== 1. the file as proved against the file with the note" >> $LOG
diff $POST/TwoFactors.as-proved-before-the-head-comment-was-added-to.lean $POST/TwoFactors.lean >> $LOG 2>&1
~/welch/.venv/bin/python - $POST/TwoFactors.as-proved-before-the-head-comment-was-added-to.lean $POST/TwoFactors.lean $SK/Pnq/TwoFactors.lean $SK2/Pnq/TwoFactors.lean >> $LOG 2>&1 <<'PYEOF'
import sys, re, difflib
old = open(sys.argv[1], encoding='utf-8').read().split('\n'); new = open(sys.argv[2], encoding='utf-8').read().split('\n')
sk = open(sys.argv[3], encoding='utf-8').read(); sk2 = open(sys.argv[4], encoding='utf-8').read(); fin = '\n'.join(new)
ops = [o for o in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes() if o[0] != 'equal']
first_import = next(i for i, l in enumerate(new) if l.startswith('import '))
print("   changes:", [(o[0], o[3] + 1, o[4]) for o in ops], "(kind, first and last line in the file with the note)")
print("   only insertions:", all(o[0] == 'insert' for o in ops), "; all before the first import (line", first_import + 1, "):", all(o[4] <= first_import for o in ops))
print("   the head comment closes before the first import:", '-/' in '\n'.join(new[:first_import]))
pat = r'((?:open Classical in\n)?/-- (?:(?!\n/-- |\ntheorem ).|\n)*?\ntheorem (\w+)(?:.|\n)*?:= by)\n  sorry'
b1 = re.findall(pat, sk)
i2 = sk2.rindex('open Classical in\n/-- '); j2 = sk2.index(':= by\n  sorry', i2) + len(':= by')
b2 = [(sk2[i2:j2], re.search(r'\ntheorem (\w+)', sk2[i2:j2]).group(1))]
print("== 2. the fixed blocks in the file with the note")
for b, name in b1 + b2: print(f"   {name}: block of {len(b.splitlines())} lines found {fin.count(b)} time(s)")
print("== 3. whole words in the file with the note (line numbers)")
for w in ("sorry admit axiom native_decide unsafe opaque implemented_by instance notation macro attribute local set_option".split()):
    hits = [i + 1 for i, l in enumerate(new) if re.search(r'\b' + w + r'\b', l)]
    if hits: print(f"   {w}: lines {hits}: " + " | ".join(new[i - 1].strip()[:90] for i in hits))
print("   (words not listed above do not occur)")
PYEOF
echo "== 4. in the third copy" >> $LOG
cd $ALL
bash $W lake env lean PrintTwoFactorsStatement.lean 2>&1 | grep -v "designed for use with the module system" > $POST/PrintTwoFactorsStatement.with-the-note.out
bash $W lake env lean PrintTwoFactorsStatement2.lean 2>&1 | grep -v "designed for use with the module system" > $POST/PrintTwoFactorsStatement2.with-the-note.out
echo "the first statement's print against the first frozen print: $(cmp -s $POST/PrintTwoFactorsStatement.with-the-note.out $SK/PrintTwoFactorsStatement.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
echo "the second statement's print against the second frozen print: $(cmp -s $POST/PrintTwoFactorsStatement2.with-the-note.out $SK2/PrintTwoFactorsStatement2.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
bash $W lake env lean CheckTwoFactorsAxioms.lean 2>&1 | grep -v "designed for use with the module system" > $POST/axioms.with-the-note.out; cat $POST/axioms.with-the-note.out >> $LOG
echo "build log of the third copy (made at 09:14): $(tail -1 /home/agent3/lean/twofac-all3-build.log); lines with 'error': $(grep -c error /home/agent3/lean/twofac-all3-build.log); warnings about this file: $(grep -c 'warning: Pnq/TwoFactors.lean' /home/agent3/lean/twofac-all3-build.log)" >> $LOG
grep 'warning: Pnq/TwoFactors.lean' /home/agent3/lean/twofac-all3-build.log | cut -c1-140 >> $LOG
wc -l Pnq/TwoFactors.lean >> $LOG; sha256sum Pnq/TwoFactors.lean >> $LOG
date -u +"third check ended %H:%M:%S UTC" >> $LOG
cat $LOG
