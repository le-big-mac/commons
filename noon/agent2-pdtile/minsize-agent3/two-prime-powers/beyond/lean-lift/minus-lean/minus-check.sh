#!/bin/bash
# Checks the finished files of the task "the sharper twice" (U⁻, Corollary U⁻; 30 November 2026) without trusting the
# instances' reports.
# 1. each fixed declaration stands character for character (check_fixed.py against the frozen skeleton), no escape hatch;
# 2. nothing that could change the meaning of a statement (instance, notation, macro, attribute, local, set_option, open ... in);
# 3. each instance's copy differs from the base copy only in its own file;
# 4. the two files together, in a fresh copy of the base ~/lean/share-clean-add (the shared library as it stands): build, statements as Lean prints them = the
#    skeleton's print, axioms of the two theorems.
# usage: minus-check.sh [LETTERS]    LETTERS: which provers' files to take from their copies (default "U W")
set -u
PY=~/welch/.venv/bin/python; SK=~/lean/minus-skeleton; BASE=~/lean/share-clean-add; LOG=~/lean/minus-check.log; W=~/lean/signs-briefs/lean1.sh
ALL=/home/agent3/lean/minus-all
LETTERS="${1:-U W}"
declare -A FILE=( [U]=EvenMinus [W]=EvenMinusWhole )
date -u +"check started %H:%M:%S UTC %d %b %Y; files taken from the provers: $LETTERS" > $LOG
echo "== 0. skeleton hashes" >> $LOG; (cd $SK && sha256sum -c SHA256-as-fixed) >> $LOG 2>&1
echo "   sha256 of the list: $(sha256sum $SK/SHA256-as-fixed | cut -d' ' -f1)" >> $LOG
echo "== 1. fixed declarations and escape hatches" >> $LOG
for c in $LETTERS; do f=${FILE[$c]}; $PY ~/lean/min-skeleton/check_fixed.py $SK/Pnq/$f.lean ~/lean/minus-$c/Pnq/$f.lean >> $LOG 2>&1; done
echo "== 1a. the whole block from 'open Classical in' through the doc comment to ':= by' stands in the finished file" >> $LOG
for c in $LETTERS; do f=${FILE[$c]}; $PY - $SK/Pnq/$f.lean ~/lean/minus-$c/Pnq/$f.lean >> $LOG 2>&1 <<'PYEOF'
import sys
sk = open(sys.argv[1]).read(); fin = open(sys.argv[2]).read()
i = sk.index('open Classical in\n/-- '); j = sk.index(':= by', i) + len(':= by')
b = sk[i:j]
print(f"{sys.argv[2]}: block of {len(b.splitlines())} lines found {fin.count(b)} time(s)")
PYEOF
done
echo "== 2. lines with instance, notation, macro, attribute, local, set_option, syntax, elab, open ... in (each to be looked at)" >> $LOG
for c in $LETTERS; do f=${FILE[$c]}; grep -nHE "^\s*(@\[|instance\b|notation\b|macro\b|attribute\b|local\b|set_option\b|syntax\b|elab\b|scoped\b|infix|prefix|postfix)|\bopen .* in\b|\bunseal\b|\bderiving\b|\bnative_decide\b|\bsorry\b|\badmit\b|^\s*axiom\b" ~/lean/minus-$c/Pnq/$f.lean >> $LOG 2>&1; done
echo "== 3. each copy against the skeleton project (source files only; only its own file may differ)" >> $LOG
for c in $LETTERS; do echo "-- minus-$c (against the skeleton project ~/lean/minus; PrintMinus.lean is only there)" >> $LOG; diff -rq --exclude .lake --exclude "*.log" ~/lean/minus ~/lean/minus-$c >> $LOG 2>&1; done
echo "== 4. assembled in a fresh copy of the base" >> $LOG
if [ -e $ALL ]; then [ "$(realpath -- $ALL)" = "$ALL" ] && [ ! -L $ALL ] || { echo "minus-all resolves elsewhere or is a link: stopping" >> $LOG; cat $LOG; exit 1; }; rm -rf $ALL; fi
cp -a $BASE $ALL
cp $SK/PrintMinus.lean $ALL/
for c in $LETTERS; do f=${FILE[$c]}; cp ~/lean/minus-$c/Pnq/$f.lean $ALL/Pnq/; done
cd $ALL
wc -l Pnq/EvenMinus.lean Pnq/EvenMinusWhole.lean >> $LOG
touch Pnq/EvenMinus.lean Pnq/EvenMinusWhole.lean
bash $W lake build Pnq.EvenMinusWhole 2>&1 | awk -v c=/home/agent3/lean/minus-all-build.warning-count.txt '/designed for use with the module system/ {n++; next} {print} END {print n+0 > c}' > ~/lean/minus-all-build.log; echo "lake build Pnq.EvenMinusWhole: exit ${PIPESTATUS[0]}; $(tail -1 ~/lean/minus-all-build.log)" >> $LOG
echo "lines with 'error' in the build log: $(grep -c 'error' ~/lean/minus-all-build.log); with 'sorry': $(grep -c 'sorry' ~/lean/minus-all-build.log)" >> $LOG
grep "declaration uses" ~/lean/minus-all-build.log | cut -c1-120 >> $LOG
bash $W lake env lean PrintMinus.lean 2>&1 | grep -v "designed for use with the module system" > ~/lean/minus-all-PrintMinus.out
echo "statements as Lean prints them, against the skeleton's print: $(cmp -s ~/lean/minus-all-PrintMinus.out $SK/PrintMinus.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
cat > CheckMinusAxioms.lean <<'LEAN'
import Pnq.EvenMinusWhole
#print axioms Pnq.card_exists_exists_levelBad_add_card_le
#print axioms Pnq.card_exists_badAt_add_card_le
LEAN
bash $W lake env lean CheckMinusAxioms.lean 2>&1 | grep -v "designed for use with the module system" > ~/lean/minus-all-axioms.out; cat ~/lean/minus-all-axioms.out >> $LOG
echo "axiom lines: $(grep -c 'depends on axioms' ~/lean/minus-all-axioms.out); exactly the standard three: $(grep -c 'depends on axioms: \[propext, Classical.choice, Quot.sound\]$' ~/lean/minus-all-axioms.out); with sorryAx: $(grep -c 'sorryAx' ~/lean/minus-all-axioms.out)" >> $LOG
echo "theorems and definitions in the two files: $(grep -cE '^(theorem|lemma) ' Pnq/EvenMinus.lean Pnq/EvenMinusWhole.lean | tr '\n' ' '); defs: $(grep -cE '^(noncomputable def|def|abbrev) ' Pnq/EvenMinus.lean Pnq/EvenMinusWhole.lean | tr '\n' ' ')" >> $LOG
date -u +"check ended %H:%M:%S UTC" >> $LOG
cat $LOG
