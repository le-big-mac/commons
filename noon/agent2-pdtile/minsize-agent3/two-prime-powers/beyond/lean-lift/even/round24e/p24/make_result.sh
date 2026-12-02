# assembles result.md from the parts; part 3 is made by make_part3.sh from the outputs of the runs;
# the largest pair counts are looked up in the outputs (maxes.sh) and put in the place of their marks
set -e
eval $(bash maxes.sh)
bash make_part3.sh > part3.md
{ cat part0.md; echo; cat part1.md; echo; cat part2.md; echo; cat part3.md; echo; cat part45.md; echo; cat part67.md; } > result.md
sed -i "s/@@M166@@/$M166/g; s/@@M148@@/$M148/g; s/@@M1210@@/$M1210/g" result.md
if grep -n "@@" result.md; then echo "A MARK IS LEFT" >&2; exit 1; fi
wc -c result.md
