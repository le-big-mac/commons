#!/bin/bash
# Checks the finished files of the task "the order 1/√m" without trusting the provers' reports.
# 0. the skeleton is the frozen one (hashes);
# 1. for each of the five files: every fixed declaration (from "open Classical in" and its doc comment to ":= by")
#    stands character for character, once, in the finished file; no escape hatch;
# 2. lines that could change the meaning of a statement (instance, notation, macro, attribute, local, set_option, ...);
# 3. each prover's copy differs from the skeleton copy only in its own file (source files);
# 4. the five finished files together in a fresh copy of the skeleton: build, the statements as Lean prints them
#    (three forms) = the skeleton's print, axioms.
# usage: root-check.sh   (files taken from ~/lean/root-P1 .. root-P5)
set -u
SK=/home/agent3/lean/root-skeleton; ALL=/home/agent3/lean/root-all; LOG=/home/agent3/lean/root-check.log; W=~/lean/signs-briefs/lean1.sh
FILES=(RootBinom RootPieces RootOne RootSum RootFinal)
date -u +"check started %H:%M:%S UTC %d %b %Y" > $LOG
echo "== 0. skeleton hashes" >> $LOG; (cd $SK && sha256sum -c /home/agent3/lean/root-briefs/SHA256-as-fixed) >> $LOG 2>&1
for k in 1 2 3 4 5; do
  F=${FILES[$((k-1))]}; P=/home/agent3/lean/root-P$k
  echo "== 1. $F: the fixed blocks (prover's copy root-P$k)" >> $LOG
  ~/welch/.venv/bin/python - $SK/Pnq/$F.lean $P/Pnq/$F.lean >> $LOG 2>&1 <<'PYEOF'
import sys, re
sk = open(sys.argv[1], encoding='utf-8').read(); fin = open(sys.argv[2], encoding='utf-8').read()
blocks = re.findall(r'((?:open Classical in\n)?/-- (?:(?!\n/-- |\ntheorem ).|\n)*?\ntheorem (\w+)(?:.|\n)*?:= by)\n  sorry', sk)
print(f"   {len(blocks)} fixed theorem(s) in the skeleton; 'sorry' occurs {len(re.findall(r'\bsorry\b', sk))} time(s) there")
for b, name in blocks:
    print(f"   {name}: block of {len(b.splitlines())} lines found {fin.count(b)} time(s) in the finished file; theorems of that name in the finished file: {len(re.findall(r'theorem '+name+r'\b', fin))}")
first = blocks[0][0]
head_sk = sk[:sk.index(first)]
cut = head_sk.rindex('namespace Pnq') + len('namespace Pnq')
print("   the skeleton's head (comment, imports, open, namespace Pnq) stands at the head of the finished file:", fin.startswith(head_sk[:cut]))
imp_sk = re.findall(r'^import .*$', sk, re.M); imp_fin = re.findall(r'^import .*$', fin, re.M)
print("   imports of the skeleton:", imp_sk, "| added in the finished file:", [i for i in imp_fin if i not in imp_sk], "| removed:", [i for i in imp_sk if i not in imp_fin])
print("   the file ends with 'end Pnq':", fin.rstrip().endswith('end Pnq'), "| lines:", len(fin.splitlines()))
PYEOF
  echo "   escape hatches as whole words (must be none):" >> $LOG
  grep -nHwE "sorry|admit|axiom|native_decide|unsafe|opaque|implemented_by" $P/Pnq/$F.lean >> $LOG 2>&1
  echo "== 2. $F: lines to be looked at (instance, notation, macro, attribute, local, set_option, syntax, elab, open, namespace, section, variable, end)" >> $LOG
  grep -nHE "^\s*(@\[|instance\b|notation\b|macro\b|attribute\b|local\b|set_option\b|syntax\b|elab\b|scoped\b|infix|prefix|postfix)|\bopen .* in\b|\bunseal\b|\bderiving\b|^\s*open\b|^\s*namespace\b|^\s*end\b|^\s*variable\b|^\s*section\b|^\s*universe\b" $P/Pnq/$F.lean >> $LOG 2>&1
  echo "   the thirteen words as whole words anywhere:" >> $LOG
  grep -nHwE "instance|notation|macro|attribute|local|set_option|syntax|elab|scoped|infix|prefix|postfix|unseal" $P/Pnq/$F.lean >> $LOG 2>&1
  echo "== 3. root-P$k against the skeleton copy (source files only; only Pnq/$F.lean may differ)" >> $LOG
  diff -rq --exclude .lake --exclude build.log $SK $P >> $LOG 2>&1
done
echo "== 4. the five together in a fresh copy of the skeleton" >> $LOG
if [ -e $ALL ]; then [ "$(realpath -- $ALL)" = "$ALL" ] && [ ! -L $ALL ] || { echo "root-all resolves elsewhere or is a link: stopping" >> $LOG; cat $LOG; exit 1; }; rm -rf /home/agent3/lean/root-all; fi
cp -a $SK $ALL
for k in 1 2 3 4 5; do F=${FILES[$((k-1))]}; cp /home/agent3/lean/root-P$k/Pnq/$F.lean $ALL/Pnq/; touch $ALL/Pnq/$F.lean; done
cd $ALL
wc -l Pnq/Root*.lean >> $LOG
bash $W lake build Pnq.RootFinal 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/root-all-build.log; echo "lake build Pnq.RootFinal exit ${PIPESTATUS[0]}" >> $LOG
tail -1 /home/agent3/lean/root-all-build.log >> $LOG
echo "lines of the build log with 'error': $(grep -c 'error' /home/agent3/lean/root-all-build.log); with 'sorry': $(grep -c 'sorry' /home/agent3/lean/root-all-build.log)" >> $LOG
bash $W lake env lean PrintRootStatements.lean 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/root-all-PrintStatements.out
echo "the six statements as Lean prints them (plain, without notation, explicit), against the skeleton's print: $(cmp -s /home/agent3/lean/root-all-PrintStatements.out $SK/PrintRootStatements.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
{ echo "import Pnq.RootFinal"; for n in choose_half_sq_mul_le card_badSet_pieces card_badSet_sq_mul_le sum_weight_le card_exists_badAt_sq_mul_le_of_odd card_exists_badAt_sq_mul_le; do echo "#print axioms Pnq.$n"; done; } > CheckRootAxioms.lean
bash $W lake env lean CheckRootAxioms.lean 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/root-all-axioms.out; cat /home/agent3/lean/root-all-axioms.out >> $LOG
echo "theorems and lemmas in the five files: $(cat Pnq/Root*.lean | grep -cE '^\s*(private |protected )?(theorem|lemma) '); defs: $(cat Pnq/Root*.lean | grep -cE '^\s*(private |protected )?(noncomputable def|def|abbrev) ')" >> $LOG
sha256sum Pnq/Root*.lean >> $LOG
date -u +"check ended %H:%M:%S UTC" >> $LOG
cat $LOG
