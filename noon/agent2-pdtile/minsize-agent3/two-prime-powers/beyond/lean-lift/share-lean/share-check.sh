#!/bin/bash
# Checks the finished files of the task "sharing never helps" without trusting the provers' reports.
# 1. each fixed declaration stands character for character (check_fixed.py against the frozen skeleton), no escape hatch;
# 2. lines that could change the meaning of a statement (to be looked at);
# 3. each prover's copy differs from the working copy ~/lean/share only in its own file;
# 4. the files together in a fresh copy: build, axioms of the final theorem and of every fixed lemma that is done.
# usage: share-check.sh "LETTERS"   (the provers whose files are taken; a file not taken stays as in the skeleton, with sorry)
set -u
PY=~/welch/.venv/bin/python; SK=~/lean/share-skeleton; BASE=~/lean/share; LOG=~/lean/share-check.log; W=~/lean/share-briefs/lean1.sh
LETTERS="$1"
date -u +"check started %H:%M:%S UTC %d %b %Y; files taken from the provers: $LETTERS" > $LOG
echo "== 0. skeleton hashes" >> $LOG; (cd $SK && sha256sum -c SHA256-as-fixed 2>&1 | grep -vc ': OK$' | sed 's/^/   lines not OK: /') >> $LOG
echo "   sha256 of the list: $(sha256sum $SK/SHA256-as-fixed | cut -d' ' -f1)" >> $LOG
echo "== 1. fixed declarations and escape hatches" >> $LOG
for c in $LETTERS; do $PY ~/lean/min-skeleton/check_fixed.py $SK/Pnq/Share$c.lean ~/lean/share-$c/Pnq/Share$c.lean >> $LOG 2>&1; done
echo "== 2. lines with instance, notation, macro, attribute, local, set_option, syntax, elab, open ... in (each to be looked at)" >> $LOG
for c in $LETTERS; do grep -nHE "^\s*(@\[|instance\b|notation\b|macro\b|attribute\b|local\b|set_option\b|syntax\b|elab\b|scoped\b|infix|prefix|postfix)|\bopen .* in\b|\bunseal\b|\bderiving\b" ~/lean/share-$c/Pnq/Share$c.lean | cut -c1-160 >> $LOG; done
echo "== 3. each copy against the working copy (source files only; only its own file may differ)" >> $LOG
for c in $LETTERS; do echo "-- share-$c: $(diff -rq --exclude .lake --exclude build.log $BASE ~/lean/share-$c 2>&1 | tr '\n' ';' | cut -c1-300)" >> $LOG; done
echo "== 4. assembled in a fresh copy" >> $LOG
[ "$(realpath -m ~/lean/share-all)" = "/home/agent3/lean/share-all" ] || exit 1
rm -rf /home/agent3/lean/share-all && cp -r $SK /home/agent3/lean/share-all && chmod -R u+w /home/agent3/lean/share-all
for c in $LETTERS; do cp ~/lean/share-$c/Pnq/Share$c.lean ~/lean/share-all/Pnq/; done
cd ~/lean/share-all
for f in ShareDefs ShareAux ShareMain ShareQ ShareR; do cmp -s Pnq/$f.lean $SK/Pnq/$f.lean && echo "Pnq/$f.lean is the skeleton's" >> $LOG || echo "Pnq/$f.lean DIFFERS from the skeleton's" >> $LOG; done
wc -l Pnq/Share*.lean | tail -1 >> $LOG
touch Pnq/Share*.lean
bash $W lake build Pnq.ShareMain > ~/lean/share-all-build.log 2>&1; echo "lake build Pnq.ShareMain: exit $?; $(grep -v '^⚠\|warning: .*module' ~/lean/share-all-build.log | tail -1)" >> $LOG
echo "lines with 'error' in the build log: $(grep -c 'error' ~/lean/share-all-build.log); declarations that use sorry: $(grep -c 'declaration uses' ~/lean/share-all-build.log)" >> $LOG
grep "declaration uses" ~/lean/share-all-build.log | cut -c1-110 | sort | uniq -c | head -60 >> $LOG
{ echo "import Pnq.ShareMain"; echo "#print axioms Share.sharing_never_helps"; for f in Pnq/Share[A-Z].lean; do grep -oE "^theorem [A-Za-z0-9_']+" $f | sed 's/^theorem /#print axioms Share./'; done; } > CheckShareAxiomsAll.lean
bash $W lake env lean CheckShareAxiomsAll.lean > ~/lean/share-all-axioms.out 2>&1
echo "axiom lines: $(grep -c 'depends on axioms\|does not depend on any axioms' ~/lean/share-all-axioms.out); with sorryAx: $(grep -c 'sorryAx' ~/lean/share-all-axioms.out); errors: $(grep -c 'error' ~/lean/share-all-axioms.out)" >> $LOG
grep -A2 "sharing_never_helps" ~/lean/share-all-axioms.out | head -3 | tr '\n' ' ' >> $LOG; echo >> $LOG
bash $W lake env lean CheckShare.lean > ~/lean/share-all-CheckShare.out 2>&1; echo "CheckShare.lean (my six evaluations): $(tr '\n' ' ' < ~/lean/share-all-CheckShare.out | cut -c1-80)" >> $LOG
date -u +"check ended %H:%M:%S UTC" >> $LOG
cat $LOG
