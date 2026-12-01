#!/bin/bash
# Checks the finished files of the task "twice, less what is counted double, for any binary digit" (30 November 2026,
# late evening) without trusting the instances' reports.
# 1. each fixed declaration stands character for character (check_fixed.py against the frozen skeleton), no escape hatch;
# 2. nothing that could change the meaning of a statement (instance, notation, macro, attribute, local, set_option, open ... in);
# 3. each instance's copy differs from the base copy only in its own file;
# 4. the three files together, in a fresh copy of the base ~/lean/digit-all (the shared library as it stands with the two
#    files of the first run of this evening): build, statements as Lean prints them = the skeleton's print, axioms of the
#    four theorems.
# usage: digit-check.sh [LETTERS]    LETTERS: which provers' files to take from their copies (default "S M D")
set -u
PY=~/welch/.venv/bin/python; SK=~/lean/digit-skeleton; BASE=~/lean/minus-all; LOG=~/lean/digit-check.log; W=~/lean/signs-briefs/lean1.sh
ALL=/home/agent3/lean/digit-all
LETTERS="${1:-S M D}"
declare -A FILE=( [S]=EvenShift [M]=EvenMul [D]=EvenDigit )
date -u +"check started %H:%M:%S UTC %d %b %Y; files taken from the provers: $LETTERS" > $LOG
echo "== 0. skeleton hashes" >> $LOG; (cd $SK && sha256sum -c SHA256-as-fixed) >> $LOG 2>&1
echo "   sha256 of the list: $(sha256sum $SK/SHA256-as-fixed | cut -d' ' -f1)" >> $LOG
echo "== 1. fixed declarations and escape hatches" >> $LOG
for c in $LETTERS; do f=${FILE[$c]}; $PY ~/lean/min-skeleton/check_fixed.py $SK/Pnq/$f.lean ~/lean/digit-$c/Pnq/$f.lean >> $LOG 2>&1; done
echo "== 1a. the whole block from 'open Classical in' through the doc comment to ':= by' stands in the finished file" >> $LOG
for c in $LETTERS; do f=${FILE[$c]}; $PY - $SK/Pnq/$f.lean ~/lean/digit-$c/Pnq/$f.lean >> $LOG 2>&1 <<'PYEOF'
import sys
sk = open(sys.argv[1]).read(); fin = open(sys.argv[2]).read()
import re
for m in re.finditer(r'(?m)^(open Classical in\n)?/-- \*\*(?:.|\n)*?:= by', sk):
    b = m.group(0)
    print(f"{sys.argv[2]}: block of {len(b.splitlines())} lines (theorem {re.search(r'theorem (\S+)', b).group(1)}) found {fin.count(b)} time(s)")
for m in re.finditer(r'(?m)^/-- (?!\*\*)(?:.|\n)*?\ndef (?:.|\n)*?\n\n', sk):
    b = m.group(0)
    print(f"{sys.argv[2]}: definition block of {len(b.splitlines())} lines found {fin.count(b)} time(s)")
PYEOF
done
echo "== 2. lines with instance, notation, macro, attribute, local, set_option, syntax, elab, open ... in (each to be looked at)" >> $LOG
for c in $LETTERS; do f=${FILE[$c]}; grep -nHE "^\s*(@\[|instance\b|notation\b|macro\b|attribute\b|local\b|set_option\b|syntax\b|elab\b|scoped\b|infix|prefix|postfix)|\bopen .* in\b|\bunseal\b|\bderiving\b|\bnative_decide\b|\bsorry\b|\badmit\b|^\s*axiom\b" ~/lean/digit-$c/Pnq/$f.lean >> $LOG 2>&1; done
echo "== 3. each copy against the skeleton project (source files only; only its own file may differ)" >> $LOG
for c in $LETTERS; do echo "-- digit-$c (against the skeleton project ~/lean/digit)" >> $LOG; diff -rq --exclude .lake --exclude "*.log" ~/lean/digit ~/lean/digit-$c >> $LOG 2>&1; done
echo "== 4. assembled in a fresh copy of the base" >> $LOG
if [ -e $ALL ]; then [ "$(realpath -- $ALL)" = "$ALL" ] && [ ! -L $ALL ] || { echo "digit-all resolves elsewhere or is a link: stopping" >> $LOG; cat $LOG; exit 1; }; rm -rf $ALL; fi
cp -a $BASE $ALL
cp $SK/PrintDigit.lean $ALL/
for c in $LETTERS; do f=${FILE[$c]}; cp ~/lean/digit-$c/Pnq/$f.lean $ALL/Pnq/; done
cd $ALL
wc -l Pnq/EvenShift.lean Pnq/EvenMul.lean Pnq/EvenDigit.lean >> $LOG
touch Pnq/EvenShift.lean Pnq/EvenMul.lean Pnq/EvenDigit.lean
bash $W lake build Pnq.EvenDigit 2>&1 | awk -v c=/home/agent3/lean/digit-all-build.warning-count.txt '/designed for use with the module system/ {n++; next} {print} END {print n+0 > c}' > ~/lean/digit-all-build.log; echo "lake build Pnq.EvenDigit: exit ${PIPESTATUS[0]}; $(tail -1 ~/lean/digit-all-build.log)" >> $LOG
echo "lines with 'error' in the build log: $(grep -c 'error' ~/lean/digit-all-build.log); with 'sorry': $(grep -c 'sorry' ~/lean/digit-all-build.log)" >> $LOG
grep "declaration uses" ~/lean/digit-all-build.log | cut -c1-120 >> $LOG
bash $W lake env lean PrintDigit.lean 2>&1 | grep -v "designed for use with the module system" > ~/lean/digit-all-PrintDigit.out
echo "statements as Lean prints them, against the skeleton's print: $(cmp -s ~/lean/digit-all-PrintDigit.out $SK/PrintDigit.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
cat > CheckDigitAxioms.lean <<'LEAN'
import Pnq.EvenDigit
#print axioms Pnq.badAt_congr
#print axioms Pnq.badAt_add_left_iff
#print axioms Pnq.badAt_mul_left_iff
#print axioms Pnq.card_exists_badAt_add_card_le_of_digit
LEAN
bash $W lake env lean CheckDigitAxioms.lean 2>&1 | grep -v "designed for use with the module system" > ~/lean/digit-all-axioms.out; cat ~/lean/digit-all-axioms.out >> $LOG
echo "axiom lines: $(grep -c 'depends on axioms' ~/lean/digit-all-axioms.out); exactly the standard three: $(grep -c 'depends on axioms: \[propext, Classical.choice, Quot.sound\]$' ~/lean/digit-all-axioms.out); with sorryAx: $(grep -c 'sorryAx' ~/lean/digit-all-axioms.out)" >> $LOG
echo "theorems and definitions in the three files: $(grep -cE '^(theorem|lemma) ' Pnq/EvenShift.lean Pnq/EvenMul.lean Pnq/EvenDigit.lean | tr '\n' ' '); defs: $(grep -cE '^(noncomputable def|def|abbrev) ' Pnq/EvenShift.lean Pnq/EvenMul.lean Pnq/EvenDigit.lean | tr '\n' ' ')" >> $LOG
date -u +"check ended %H:%M:%S UTC" >> $LOG
cat $LOG
