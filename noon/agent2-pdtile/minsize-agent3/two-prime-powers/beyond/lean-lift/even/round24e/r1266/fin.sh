#!/bin/bash
# R1266: the last steps after the last chain: fill the number of the second walk, assert the sums again, put the text and the message together
cd /home/agent3/lean/lift-check/even/round24e/r1266/
test -e runG.done || { echo "the last chain is not done"; exit 1; }
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
grep -q 'largest count 492352 outside F_0' walk24-72.out || { echo "THE SECOND WALK HAS ANOTHER LARGEST COUNT"; cat walk24-72.out; exit 1; }
N=$(grep -o '[0-9][0-9]* exact counts' walk24-72.out | head -1 | cut -d' ' -f1)
sed -i "s/WALK2N/$N/" p3short.md
$P edit9.py && $P chk1266.py > chk1266.out 2> chk1266.err; cat chk1266.out
./assemble.sh
./mkmsg.sh
echo "err bytes: $(cat *.err | wc -c)"
grep -c 'TODO\|WALK2N' result.md message.md
grep -o '81 and [0-9]* exact counts' p3short.md
