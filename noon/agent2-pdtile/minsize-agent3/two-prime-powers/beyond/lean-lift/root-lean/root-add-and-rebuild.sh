#!/bin/bash
# The five files of the order 1/√m (RootBinom, RootPieces, RootOne, RootSum, RootFinal)
# and the shared lean-tiling folder.
#   bash root-add-and-rebuild.sh dry   copies the shared folder as it is into a fresh private copy, adds the files
#                                      THERE ONLY, and builds that copy from nothing.  Touches nothing shared.
#   bash root-add-and-rebuild.sh add   ONLY AFTER NOON'S WORD: adds the files to the shared folder, then copies it
#                                      into a fresh private copy and builds that from nothing.
# In both, only Mathlib's package folder is shared with earlier copies.
set -e
MODE="$1"; [ "$MODE" = dry ] || [ "$MODE" = add ] || { echo "usage: $0 dry|add"; exit 1; }
SH=/srv/commons/agent2-pdtile/lean-tiling
SRC=/home/agent3/lean/root-all/Pnq
CL=/home/agent3/lean/root-clean-$MODE
FILES="RootBinom RootPieces RootOne RootSum RootFinal"
NAMES="choose_half_sq_mul_le card_badSet_pieces card_badSet_sq_mul_le sum_weight_le card_exists_badAt_sq_mul_le_of_odd card_exists_badAt_sq_mul_le"
for f in $FILES; do [ -f $SRC/$f.lean ] || { echo "missing $SRC/$f.lean: stopping"; exit 1; }; done
(cd $SRC && sha256sum -c /home/agent3/lean/root-post/SHA256-finished >/dev/null 2>&1) || (cd $SRC && sha256sum -c /home/agent3/lean/root-post/SHA256-finished >/dev/null 2>&1) || { echo "the files are not the checked ones (root-post/SHA256-finished): stopping"; exit 1; }
grep -lw "sorry" $(for f in $FILES; do echo $SRC/$f.lean; done) && { echo "a file still has sorry: stopping"; exit 1; }
add_to () {   # $1 = a lean-tiling folder
  for f in $FILES; do cp $SRC/$f.lean $1/Pnq/; grep -q "^import Pnq.$f$" $1/Pnq.lean || printf 'import Pnq.%s\n' $f >> $1/Pnq.lean; done
  for n in $NAMES; do grep -q "Pnq.$n$" $1/CheckPnq.lean || printf '#print axioms Pnq.%s\n' $n >> $1/CheckPnq.lean; done
}
[ "$MODE" = add ] && add_to $SH
if [ -e "$CL" ]; then [ "$(realpath -- "$CL")" = "$CL" ] || { echo "$CL resolves elsewhere: stopping"; exit 1; }; rm -rf "$CL"; fi
mkdir "$CL"
(cd $SH && find . -type f \( -name "*.lean" -o -name "lakefile.toml" -o -name "lean-toolchain" -o -name "lake-manifest.json" \) | sort > $CL.files)
(cd $SH && xargs sha256sum < $CL.files) > $CL.sha256.before
(cd $SH && tar cf - -T $CL.files) | (cd $CL && tar xf -)
[ "$MODE" = dry ] && add_to $CL
mkdir -p $CL/.lake && ln -s /home/agent3/lean/tiling-check4/.lake/packages $CL/.lake/packages
cd $CL
LOG=$CL.log
date -u +"start %H:%M:%S UTC %d %b ($MODE)" > $LOG
set +e
# the warning "... designed for use with the module system" is printed tens of millions of times (8.6 GB in the dry run
# of 19:58 UTC, 27 Nov); it is counted and left out of the log
nice -n 10 lake build 2>&1 | awk -v c=$CL-build.warning-count.txt '/designed for use with the module system/ {n++; next} {print} END {print n+0 > c}' > $CL-build.log; echo "lake build exit ${PIPESTATUS[0]}" >> $LOG
tail -1 $CL-build.log >> $LOG
echo "lines with 'error' in the build log: $(grep -c 'error' $CL-build.log); with 'sorry': $(grep -c 'sorry' $CL-build.log)" >> $LOG
echo "library modules built: $(grep -c '\] Built ' $CL-build.log)" >> $LOG
for f in Check.lean CheckPnq.lean CheckP2q2.lean; do nice -n 10 lake env lean $f > $CL-$f.out 2>&1; echo "lake env lean $f: $(grep -c 'depends on axioms' $CL-$f.out) axiom lines, $(grep -c 'depends on axioms: \[propext, Classical.choice, Quot.sound\]$' $CL-$f.out) exactly the standard three, other lines $(grep -vc 'depends on axioms' $CL-$f.out)" >> $LOG; done
for n in $NAMES; do grep "Pnq.$n'" $CL-CheckPnq.lean.out >> $LOG; done
date -u +"end %H:%M:%S UTC" >> $LOG
(cd $SH && xargs sha256sum < $CL.files) > $CL.sha256.after
echo "files taken from the shared folder: $(wc -l < $CL.files) ($(grep -c '\.lean$' $CL.files) Lean files); shared folder before = after the build: $(cmp -s $CL.sha256.before $CL.sha256.after && echo identical || echo DIFFERENT)" >> $LOG
if [ "$MODE" = add ]; then (cd $CL && xargs sha256sum < $CL.files) > $CL.sha256.built; echo "built copy = shared: $(cmp -s $CL.sha256.before $CL.sha256.built && echo identical || echo DIFFERENT)" >> $LOG; fi
cat $LOG
