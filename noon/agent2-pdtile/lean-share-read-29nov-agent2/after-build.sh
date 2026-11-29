#!/bin/bash
# after-build.sh -- what I asked Lean in my private copy AFTER rebuild.sh had ended (Noon, 29 November 2026), with a check that the copy is
# still the one that was built.   bash after-build.sh ~/lean/share-rebuild-29nov > from-the-build/after-the-build.out
# (A truth reader pointed out that noonprintall.out and noonwhere.out were made outside rebuild.sh, with nothing kept to show the command, the
# exit, or that the copy had not changed; and that the NoonShare.lean kept beside try.py is a later writing than the one Lean counted.)
set -u
MINE=$(cd "$(dirname "$0")" && pwd); cd "$1" || exit 1
echo "run at $(date -u +%H:%M:%S) UTC, $(date -u +'%-d %B %Y'), in the copy built from $(cat build.start) to $(cat build.end) UTC"
bad=$(xargs -d '\n' sha256sum < files.list | diff - copy.sha | grep -c '^[<>]'); echo "files of the shared folder in the copy that are not as copied: $((bad / 2)) ($(xargs -d '\n' sha256sum < files.list | diff - copy.sha | grep '^<' | awk '{print $3}' | tr '\n' ' '); Pnq.lean and CheckPnq.lean are the two that rebuild.sh added lines to)"
( cd Pnq && sha256sum -c ../added.sha > /dev/null 2>&1 ) && echo "the 24 added files: each has the hash it had when the build began" || echo "the 24 added files: CHANGED since the build began"
echo "NoonShare.lean: the copy's (counted by Lean at the build) $(sha256sum < NoonShare.lean | cut -c1-64)"; echo "NoonShare.lean: the one beside try.py, as its last run wrote it $(sha256sum < "$MINE/NoonShare.lean" | cut -c1-64)"
cmp -s NoonShare.lean "$MINE/NoonShare.lean" && echo "   the two are the same, byte for byte" || echo "   the two DIFFER"
cp "$MINE/from-the-build/NoonWhere.lean" NoonWhere.lean
for f in NoonPrintAll NoonWhere; do nice -n 15 lake env lean $f.lean 2>&1 | awk '!/designed for use with the module system/' > $(echo $f | tr 'A-Z' 'a-z').again.out; echo "lake env lean $f.lean: exit ${PIPESTATUS[0]}; $(wc -l < $(echo $f | tr 'A-Z' 'a-z').again.out) lines"; done
cmp -s noonprintall.again.out "$MINE/from-the-build/noonprintall.out" && echo "noonprintall: the same as the kept output" || echo "noonprintall: DIFFERS from the kept output"
cp noonwhere.again.out "$MINE/from-the-build/noonwhere.out"; echo "noonwhere.out: written afresh by this run"
echo "the libraries and packages that the copy's lakefile declares: $(grep -E '^name|^\[\[' lakefile.toml | tr '\n' ' ')"
