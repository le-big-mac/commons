#!/bin/bash
# summary by command of the top18 runs of the second look
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266a/ || exit 1
echo "runs:"; grep -h "referee r1266a's count" top18-[0-9]*.out top18b-*.out 2>/dev/null | cut -c1-200
echo "unions in the top18 runs together:"; grep -h "referee r1266a's count" top18-[0-9]*.out | sed 's/.*: \([0-9]*\) unions.*/\1/' | paste -sd+ | bc
echo "of them under (6,6,4,4,4):"; grep -ho "'(6,6,4,4,4)': [0-9]*" top18-[0-9]*.out | sed 's/.*: //' | paste -sd+ | bc
echo "under (8,4,4,4,4):"; grep -ho "'(8,4,4,4,4)': [0-9]*" top18-[0-9]*.out | sed 's/.*: //' | paste -sd+ | bc
echo "failure lines:"; grep -h '   failures' top18-[0-9]*.out top18b-*.out 2>/dev/null | sort | uniq -c
echo "unions with 72, 48, 32 signings outside F_0 bad at a power of 5 (summed over the runs):"
for k in 72 48 32; do grep -ho "'(6,6,4,4,4)', $k), [0-9]*" top18-[0-9]*.out | sed 's/.*, //' | paste -sd+ | bc; done | paste -sd' '
echo "largest |N'| lines:"; grep -h "largest (6,6,4,4,4) |N'|:\|largest (8,4,4,4,4) |N'|:" top18-[0-9]*.out | sort | uniq -c
echo "bytes of the error files of the second look:"; cat top18-*.err top18b-*.err sums9.err 2>/dev/null | wc -c
