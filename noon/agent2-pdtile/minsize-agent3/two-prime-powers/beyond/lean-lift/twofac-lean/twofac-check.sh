#!/bin/bash
# Checks the finished file of the task "two factors at one divisor" without trusting the prover's report.
# 0. the skeleton is the frozen one (hash);
# 1. the fixed declaration stands character for character in the finished file (the block from "open Classical in"
#    and its doc comment to ":= by"); no escape hatch;
# 2. nothing that could change the meaning of the statement (instance, notation, macro, attribute, local, set_option, …);
# 3. the prover's copy differs from the skeleton copy only in its own file (source files);
# 4. the file in a fresh copy of the skeleton: build, the statement as Lean prints it (three forms) = the skeleton's
#    print, axioms.
# usage: twofac-check.sh
set -u
SK=/home/agent3/lean/twofac-skeleton; P=/home/agent3/lean/twofac-P; ALL=/home/agent3/lean/twofac-all; LOG=/home/agent3/lean/twofac-check.log; W=~/lean/signs-briefs/lean1.sh
date -u +"check started %H:%M:%S UTC %d %b %Y" > $LOG
echo "== 0. skeleton hash" >> $LOG; (cd /home/agent3/lean && sha256sum -c twofac-briefs/SHA256-as-fixed) >> $LOG 2>&1
echo "== 1. the fixed block" >> $LOG
~/welch/.venv/bin/python - $SK/Pnq/TwoFactors.lean $P/Pnq/TwoFactors.lean >> $LOG 2>&1 <<'PYEOF'
import sys, re
sk = open(sys.argv[1], encoding='utf-8').read(); fin = open(sys.argv[2], encoding='utf-8').read()
blocks = re.findall(r'((?:open Classical in\n)?/-- (?:(?!\n/-- |\ntheorem ).|\n)*?\ntheorem (\w+)(?:.|\n)*?:= by)\n  sorry', sk)
print(f"{len(blocks)} fixed theorem(s) in the skeleton")
for b, name in blocks:
    print(f"   {name}: block of {len(b.splitlines())} lines found {fin.count(b)} time(s) in the finished file")
head_sk = sk[:sk.index('open Classical in')]; 
print("   the skeleton's head (comment, imports, namespace, variable) stands at the head of the finished file:", fin.startswith(head_sk[:head_sk.rindex('variable')]))
print("   theorems named card_badAt_le_choose_mul_choose in the finished file:", len(re.findall(r'theorem card_badAt_le_choose_mul_choose\b', fin)))
print("   the file ends with 'end Pnq':", fin.rstrip().endswith('end Pnq'))
PYEOF
echo "== 1b. escape hatches (must be none)" >> $LOG
grep -nHwE "sorry|admit|axiom|native_decide|unsafe|opaque|implemented_by" $P/Pnq/TwoFactors.lean >> $LOG 2>&1
echo "== 2. lines with instance, notation, macro, attribute, local, set_option, syntax, elab, open ... in (each to be looked at; 'open Classical in' stands before the fixed theorem)" >> $LOG
grep -nHE "^\s*(@\[|instance\b|notation\b|macro\b|attribute\b|local\b|set_option\b|syntax\b|elab\b|scoped\b|infix|prefix|postfix)|\bopen .* in\b|\bunseal\b|\bderiving\b|^\s*open\b|^\s*namespace\b|^\s*end\b|^\s*variable\b|^\s*section\b|^\s*universe\b" $P/Pnq/TwoFactors.lean >> $LOG 2>&1
echo "== 3. the prover's copy against the skeleton copy (source files only; only Pnq/TwoFactors.lean may differ)" >> $LOG
diff -rq --exclude .lake --exclude build.log $SK $P >> $LOG 2>&1
echo "== 4. in a fresh copy of the skeleton" >> $LOG
if [ -e $ALL ]; then [ "$(realpath -- $ALL)" = "$ALL" ] && [ ! -L $ALL ] || { echo "twofac-all resolves elsewhere or is a link: stopping" >> $LOG; cat $LOG; exit 1; }; rm -rf /home/agent3/lean/twofac-all; fi
cp -a $SK $ALL
cp $P/Pnq/TwoFactors.lean $ALL/Pnq/
cd $ALL
wc -l Pnq/TwoFactors.lean >> $LOG
touch Pnq/TwoFactors.lean
bash $W lake build Pnq.TwoFactors 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/twofac-all-build.log; echo "lake build Pnq.TwoFactors exit ${PIPESTATUS[0]}" >> $LOG
tail -1 /home/agent3/lean/twofac-all-build.log >> $LOG
echo "lines with 'error' in the build log: $(grep -c 'error' /home/agent3/lean/twofac-all-build.log); with 'sorry': $(grep -c 'sorry' /home/agent3/lean/twofac-all-build.log)" >> $LOG
bash $W lake env lean PrintTwoFactorsStatement.lean 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/twofac-all-PrintStatement.out
echo "the statement as Lean prints it (plain, without notation, explicit), against the skeleton's print: $(cmp -s /home/agent3/lean/twofac-all-PrintStatement.out $SK/PrintTwoFactorsStatement.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
{ echo "import Pnq.TwoFactors"; echo "#print axioms Pnq.card_badAt_le_choose_mul_choose"; } > CheckTwoFactorsAxioms.lean
bash $W lake env lean CheckTwoFactorsAxioms.lean 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/twofac-all-axioms.out; cat /home/agent3/lean/twofac-all-axioms.out >> $LOG
echo "theorems and lemmas in the file: $(grep -cE '^(theorem|lemma) ' Pnq/TwoFactors.lean); defs: $(grep -cE '^(noncomputable def|def|abbrev) ' Pnq/TwoFactors.lean)" >> $LOG
sha256sum Pnq/TwoFactors.lean >> $LOG
date -u +"check ended %H:%M:%S UTC" >> $LOG
cat $LOG
