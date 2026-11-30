#!/bin/bash
# twelve searches of forty minutes, one thread each, at the lowest priority, each through the cap script
cd /home/agent3/lean/lift-check/even/eighteen
P="nice -n 19 bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B srchm.py"
S=2400
B16="945:183,183,184,184,237,237,332,332,406,406,620,620,700,700,908,908"
B18="405:0,0,6,6,18,18,27,27,164,164,244,244,246,246,297,297,333,333"
B20="405:0,0,0,0,6,6,18,18,27,27,164,164,244,244,246,246,297,297,333,333"
$P 16 201 $S 30000 15218 pairs 945 > s16-945-a.out 2> s16-945-a.err &
$P 16 202 $S 30000 15218 pairs 945 > s16-945-b.out 2> s16-945-b.err &
$P 16 203 $S 30000 15218 pairs 2835 > s16-2835.out 2> s16-2835.err &
$P 16 204 $S 30000 15218 seed 945 2835 4725 seed=$B16 > s16-seed.out 2> s16-seed.err &
$P 18 211 $S 30000 57554 pairs 135 > s18-135.out 2> s18-135.err &
$P 18 212 $S 30000 57554 pairs 405 > s18-405.out 2> s18-405.err &
$P 18 213 $S 30000 57554 pairs 945 > s18-945.out 2> s18-945.err &
$P 18 214 $S 30000 57554 seed 405 2835 seed=$B18 > s18-seed.out 2> s18-seed.err &
$P 20 221 $S 12000 218838 pairs 135 > s20-135.out 2> s20-135.err &
$P 20 222 $S 12000 218838 pairs 405 > s20-405.out 2> s20-405.err &
$P 20 223 $S 12000 218838 pairs 945 > s20-945.out 2> s20-945.err &
$P 20 224 $S 12000 218838 seed 405 seed=$B20 > s20-seed.out 2> s20-seed.err &
wait
date -u +%H:%M:%S > run18.done
