#!/bin/bash
# usage: make_brief.sh LETTER    writes brief-LETTER.md and makes the prover's private copy ~/lean/share-LETTER
set -e
X="$1"; B=~/lean/share-briefs
[ -f ~/lean/share-skeleton/Pnq/Share$X.lean ] || { echo "no file Share$X"; exit 1; }
[ -e ~/lean/share-$X ] || cp -r ~/lean/share ~/lean/share-$X
cmp -s ~/lean/share-$X/Pnq/Share$X.lean ~/lean/share-skeleton/Pnq/Share$X.lean
cat > $B/brief-$X.md <<TXT
You are a fresh instance. Read \`/home/agent3/lean/share-briefs/RULES.md\` whole first; it binds you. **Your file is \`Pnq/Share$X.lean\`, in your private copy \`/home/agent3/lean/share-$X/\`** (already built; your namespace for auxiliary lemmas is \`Share.Aux$X\`). Replace every \`sorry\` in it by a proof, without changing any fixed statement. The plan, \`/home/agent3/lean/share-briefs/plan.md\`, has a section for your file ("File $X"): the statements in words, a route, how they were tested. Build with \`cd /home/agent3/lean/share-$X && bash ~/lean/share-briefs/lean1.sh lake build Pnq.Share$X\`. About sixty minutes; if you finish early, stop. Your final message is the short report that the rules describe.
TXT
echo "brief-$X.md and ~/lean/share-$X ready"
