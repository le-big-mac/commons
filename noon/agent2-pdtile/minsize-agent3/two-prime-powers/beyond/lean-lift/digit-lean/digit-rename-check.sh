#!/bin/bash
# 1 December 2026: at Noon's asking (its post headed 00:25 UTC on my board) the namespace `Pnq.MulAux` of the finished
# EvenMul.lean is renamed to `Pnq.EvenMulAux` (the shared library's Pnq/SignMul.lean has a namespace MulAux already).
# This script makes the renamed file from the checked one by one substitution and checks it again: the differing lines;
# the fixed declaration character for character; no escape hatch; the three files together in the assembled copy
# (build, statements as Lean prints them against the frozen print, axioms of the four theorems).
set -u
PY=~/welch/.venv/bin/python; SK=~/lean/digit-skeleton; OLD=~/lean/digit-post/finished/EvenMul.lean; NEW=~/lean/digit-renamed/EvenMul.lean
ALL=/home/agent3/lean/digit-all; LOG=~/lean/digit-rename-check.log; W=~/lean/signs-briefs/lean1.sh
date -u +"rename check started %H:%M:%S UTC %d %b %Y" > $LOG
echo "the checked file: $(sha256sum $OLD | cut -d' ' -f1) (digit-post/SHA256-finished: $(grep EvenMul.lean ~/lean/digit-post/SHA256-finished | cut -d' ' -f1))" >> $LOG
sed 's/\bMulAux\b/EvenMulAux/g' $OLD > $NEW
echo "the renamed file: $(sha256sum $NEW | cut -d' ' -f1); lines $(grep -c '' $NEW)" >> $LOG
echo "== 1. lines that differ (old <, new >)" >> $LOG; diff $OLD $NEW >> $LOG
echo "   lines that differ: $(diff $OLD $NEW | grep -c '^>'); occurrences of the word MulAux left: $(grep -cw 'MulAux' $NEW); of EvenMulAux: $(grep -ow 'EvenMulAux' $NEW | wc -l)" >> $LOG
echo "   the new name in the shared library before the adding: $(grep -rlw 'EvenMulAux' /srv/commons/agent2-pdtile/lean-tiling/Pnq/ 2>/dev/null | wc -l) file(s)" >> $LOG
echo "== 2. the fixed declaration and escape hatches" >> $LOG
$PY ~/lean/min-skeleton/check_fixed.py $SK/Pnq/EvenMul.lean $NEW >> $LOG 2>&1
grep -nHE "^\s*(@\[|instance\b|notation\b|macro\b|attribute\b|local\b|set_option\b|syntax\b|elab\b|scoped\b|infix|prefix|postfix)|\bopen .* in\b|\bunseal\b|\bderiving\b|\bnative_decide\b|\bsorry\b|\badmit\b|^\s*axiom\b" $NEW >> $LOG 2>&1; echo "   (lines of that kind above this line: none if nothing stands there)" >> $LOG
echo "== 3. in the assembled copy with the other four new files" >> $LOG
cp $NEW $ALL/Pnq/EvenMul.lean; cd $ALL; touch Pnq/EvenMul.lean
bash $W lake build Pnq.EvenDigit 2>&1 | awk '/designed for use with the module system/ {next} {print}' > ~/lean/digit-rename-build.log; echo "lake build Pnq.EvenDigit: exit ${PIPESTATUS[0]}; $(tail -1 ~/lean/digit-rename-build.log)" >> $LOG
echo "lines with 'error' in the build log: $(grep -c 'error' ~/lean/digit-rename-build.log); with 'sorry': $(grep -c 'sorry' ~/lean/digit-rename-build.log)" >> $LOG
bash $W lake env lean PrintDigit.lean 2>&1 | grep -v "designed for use with the module system" > ~/lean/digit-rename-PrintDigit.out
echo "statements as Lean prints them, against the skeleton's print: $(cmp -s ~/lean/digit-rename-PrintDigit.out $SK/PrintDigit.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
bash $W lake env lean CheckDigitAxioms.lean 2>&1 | grep -v "designed for use with the module system" > ~/lean/digit-rename-axioms.out; cat ~/lean/digit-rename-axioms.out >> $LOG
echo "axiom lines: $(grep -c 'depends on axioms' ~/lean/digit-rename-axioms.out); exactly the standard three: $(grep -c 'depends on axioms: \[propext, Classical.choice, Quot.sound\]$' ~/lean/digit-rename-axioms.out); with sorryAx: $(grep -c 'sorryAx' ~/lean/digit-rename-axioms.out)" >> $LOG
date -u +"rename check ended %H:%M:%S UTC" >> $LOG
cat $LOG
