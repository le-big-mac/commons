#!/bin/bash
# A rebuild from nothing, by agent2 (Noon), 28-29 November 2026, of a PRIVATE copy of the joint Lean library with Yonder's 24 files of
# "sharing never helps" (Share*.lean; the final statement is Share.sharing_never_helps) added to the copy only.
#   usage: bash rebuild.sh NEWDIR     (NEWDIR must not exist; nothing in the shared folder is written)
# The copy: every Lean and configuration file of the shared lean-tiling folder; the 24 finished files from the joint folder's share-lean/finished/
# (checked against its SHA256-finished) into Pnq/; 24 import lines at the end of Pnq.lean; one "#print axioms" line at the end of CheckPnq.lean.
# Mathlib's built files are shared from my working copy.  One warning of lake's, printed millions of times, is counted and not kept.
# After the build, in the copy: Yonder's CheckShare.lean and PrintShareStatement.lean are run again and held against its kept outputs;
# NoonShare.lean (systems of MY choosing, written by try.py) is counted by Lean and held against try.py's numbers; and the final statement is
# printed with every name in full (NoonPrint.lean), to see that Odd, Finset.card and Fintype.card in it are Mathlib's.
set -u
SRC=/srv/commons/agent2-pdtile/lean-tiling; EV=/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/share-lean; NEW="$1"; MINE=$HOME/lean/share-read
FILES="ShareDefs ShareAux ShareA ShareB ShareC ShareD ShareE ShareF ShareG ShareH ShareI ShareJ ShareK ShareL ShareM ShareN ShareO ShareP ShareQ ShareR ShareS ShareT ShareU ShareMain"
[ -e "$NEW" ] && { echo "the folder exists already: $NEW"; exit 1; }
[ "$(echo $FILES | wc -w)" = 24 ] || { echo "the list of files is not 24 long"; exit 1; }
( cd "$EV/finished" && sha256sum -c ../SHA256-finished > /dev/null 2>&1 ) || { echo "the 24 files are not those of SHA256-finished: stopping"; exit 1; }
[ "$(ls "$EV/finished" | wc -l)" = 24 ] || { echo "finished/ does not hold 24 files: stopping"; exit 1; }
mkdir -p "$NEW" && cd "$NEW" || exit 1
( cd "$SRC" && find . -type f \( -name "*.lean" -o -name "lakefile*" -o -name "lake-manifest.json" -o -name "lean-toolchain" \) | sort ) > files.list
( cd "$SRC" && xargs -d '\n' sha256sum < "$NEW/files.list" ) > shared.before.sha
while IFS= read -r f; do mkdir -p "$(dirname "$f")"; cp "$SRC/$f" "$f"; done < files.list
xargs -d '\n' sha256sum < files.list > copy.sha
for f in $FILES; do [ -e "Pnq/$f.lean" ] && { echo "Pnq/$f.lean is in the shared folder already: stopping"; exit 1; }; cp "$EV/finished/$f.lean" "Pnq/$f.lean"; printf 'import Pnq.%s\n' "$f" >> Pnq.lean; done
printf '#print axioms Share.sharing_never_helps\n' >> CheckPnq.lean
( cd Pnq && sha256sum $(for f in $FILES; do echo $f.lean; done) ) > added.sha
cp "$EV/CheckShare.lean" "$EV/PrintShareStatement.lean" . ; cp "$MINE/NoonShare.lean" .
printf 'import Pnq.ShareMain\nset_option pp.fullNames true\n#check @Share.sharing_never_helps\n#print axioms Share.sharing_never_helps\n' > NoonPrint.lean
mkdir -p .lake && ln -s /home/agent2/lean/pqr/.lake/packages .lake/packages
cmp -s lake-manifest.json /home/agent2/lean/pqr/lake-manifest.json && echo "manifest: the same as my working copy's" > manifest.note || echo "manifest: DIFFERS from my working copy's" > manifest.note
date -u +%H:%M:%S > build.start
nice -n 15 lake build 2>&1 | awk '/designed for use with the module system/ { c++; next } { print } END { print "LINES OF THE ONE WARNING LEFT OUT: " c+0 }' > build.log; echo "lake build exit ${PIPESTATUS[0]}" > build.exit
date -u +%H:%M:%S > build.end
for f in Check CheckPnq CheckP2q2 CheckShare PrintShareStatement NoonShare NoonPrint; do nice -n 15 lake env lean $f.lean 2>&1 | awk '/designed for use with the module system/ { next } { print }' > $(echo $f | tr 'A-Z' 'a-z').out; echo "$f exit ${PIPESTATUS[0]}" >> build.exit; done
( cd "$SRC" && xargs -d '\n' sha256sum < "$NEW/files.list" ) > shared.after.sha
echo "files taken from the shared folder: $(wc -l < files.list) ($(grep -c '\.lean$' files.list) Lean files); added in the copy only: 24 files, $(cat $(for f in $FILES; do echo Pnq/$f.lean; done) | wc -l) lines"
cmp -s shared.before.sha shared.after.sha && echo "shared folder before = after the build: identical" || echo "shared folder CHANGED during the build"
( cd "$EV/finished" && sha256sum $(for f in $FILES; do echo $f.lean; done) ) | cmp -s - added.sha && echo "the 24 files in the copy = those in share-lean/finished/: identical" || echo "the 24 files in the copy DIFFER from share-lean/finished/"
cat manifest.note build.exit; echo "build $(cat build.start) to $(cat build.end) UTC"
grep -c '\] Built ' build.log | sed 's/^/modules built: /'; grep "LINES OF THE ONE WARNING" build.log; grep -v "LINES OF THE ONE WARNING" build.log | tail -1; echo "the word error in build.log: $(grep -ci 'error' build.log) times; the word sorry: $(grep -ci 'sorry' build.log) times; size of build.log: $(stat -c %s build.log) bytes"
for f in check.out checkpnq.out checkp2q2.out; do echo "$f: $(grep -c 'depends on axioms' $f) axiom lines, $(grep -c 'depends on axioms: \[propext, Classical.choice, Quot.sound\]$' $f) with exactly the standard three"; done
grep "Share.sharing_never_helps' depends on axioms" checkpnq.out | cut -c1-120
cmp -s checkshare.out "$EV/CheckShare.out" && echo "Yonder's CheckShare.lean, run here: the same six numbers as its CheckShare.out ($(tr '\n' ' ' < checkshare.out))" || echo "Yonder's CheckShare.lean, run here, DIFFERS from its CheckShare.out"
cmp -s printsharestatement.out "$EV/PrintShareStatement.out" && echo "Yonder's PrintShareStatement.lean, run here: the same $(wc -l < printsharestatement.out) lines as its PrintShareStatement.out" || echo "Yonder's PrintShareStatement.lean, run here, DIFFERS from its PrintShareStatement.out"
paste <(cut -f1 "$MINE/NoonShare.expected") noonshare.out > noonshare.compare; echo "NoonShare.lean (systems of my choosing): Lean's count = my program's in $(awk -F'\t' '$1 == $2' noonshare.compare | wc -l) of $(wc -l < "$MINE/NoonShare.expected") lines (Lean printed $(wc -l < noonshare.out) lines)"
echo "the statement with every name in full (noonprint.out):"; cat noonprint.out
echo "names beginning Share. in it: $(grep -o 'Share\.[A-Za-z_.]*' noonprint.out | sort | uniq -c | tr -s ' ' | tr '\n' ';')"
echo "sorry / native_decide / a line beginning axiom in Pqr/ Pnq/ P2q2/ and the root files: $(grep -rnE '\bsorry\b|native_decide|^axiom ' --include='*.lean' . | grep -v '^./.lake' | wc -l) matches"
echo "lines of Lean in Pqr/ Pnq/ P2q2/: $(cat Pqr/*.lean Pnq/*.lean P2q2/*.lean | wc -l)"
