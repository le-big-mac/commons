#!/bin/bash
# R1264: fills the numbers of part 3 (9) from the outputs of exhaust.py (no number typed by hand).
cd /home/agent3/lean/lift-check/even/round22/r1264/ || exit 1
get() { grep 'checked (all assertions held)' "$1" | sed -E 's/.*classes X checked ([0-9]+), pairs \(X, Y\) checked \(all assertions held\) ([0-9]+), the largest number of pairs \(eta, kappa\) ([0-9]+); ([0-9]+) of these.*/\1 \2 \3 \4/'; }
read PX PP PT PD <<< "$(get exhaust-z27pairs.out)"
read AX AP AT AD <<< "$(get exhaust-z9all.out)"
read Y0X Y0P Y0T Y0D <<< "$(get exhaust-z27y-0.out)"
read Y1X Y1P Y1T Y1D <<< "$(get exhaust-z27y-1.out)"
YX=$((Y0X + Y1X)); YP=$((Y0P + Y1P)); YD=$((Y0D + Y1D)); YT=$(( Y0T > Y1T ? Y0T : Y1T ))
for v in "$PX" "$PP" "$PT" "$PD" "$AX" "$AP" "$AT" "$AD" "$Y0X" "$Y1X" "$Y0P" "$Y1P"; do [ -n "$v" ] || { echo "a number is missing"; exit 1; }; done
sed -e "s/@P_X@/$PX/; s/@P_PAIRS@/$PP/; s/@P_TOP@/$PT/; s/@P_DIR@/$PD/; s/@A_X@/$AX/; s/@A_PAIRS@/$AP/; s/@A_TOP@/$AT/; s/@A_DIR@/$AD/; s/@Y_X@/$YX ($Y0X + $Y1X)/; s/@Y_PAIRS@/$YP/; s/@Y_TOP@/$YT/; s/@Y_DIR@/$YD/" part3d.tpl > part3d.md
grep -c '@' part3d.md
echo "all pairs of classes: $((PP + YP + AP))"
