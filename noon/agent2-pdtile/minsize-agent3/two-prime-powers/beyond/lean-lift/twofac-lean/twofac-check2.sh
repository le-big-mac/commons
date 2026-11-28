#!/bin/bash
# Second check of the task "two factors at one divisor", after the second statement was added: without trusting the
# prover's report.
# 0. the two frozen files are the frozen ones (hashes): the skeleton with the first statement, and the file with the
#    first statement proved (as checked by twofac-check.sh) and the second with sorry;
# 1. both fixed blocks stand character for character in the finished file, once each, in their order; what stands
#    above the second block is the second frozen file's text (the first proof untouched), or the differences are shown;
#    no escape hatch;
# 2. nothing that could change the meaning of a statement;
# 3. the prover's copy differs from the second frozen copy only in its own file (source files);
# 4. in a fresh copy of the second frozen copy: build, both statements as Lean prints them = the frozen prints, axioms.
# usage: twofac-check2.sh
set -u
SK=/home/agent3/lean/twofac-skeleton; SK2=/home/agent3/lean/twofac-skeleton2; P=/home/agent3/lean/twofac-P; ALL=/home/agent3/lean/twofac-all2; LOG=/home/agent3/lean/twofac-check2.log; W=~/lean/signs-briefs/lean1.sh
date -u +"second check started %H:%M:%S UTC %d %b %Y" > $LOG
echo "== 0. hashes of the two frozen files" >> $LOG; (cd /home/agent3/lean && sha256sum -c twofac-briefs/SHA256-as-fixed && sha256sum -c twofac-briefs/SHA256-second-statement-as-fixed) >> $LOG 2>&1
echo "== 1. the fixed blocks" >> $LOG
~/welch/.venv/bin/python - $SK/Pnq/TwoFactors.lean $SK2/Pnq/TwoFactors.lean $P/Pnq/TwoFactors.lean >> $LOG 2>&1 <<'PYEOF'
import sys, re
sk = open(sys.argv[1], encoding='utf-8').read(); sk2 = open(sys.argv[2], encoding='utf-8').read(); fin = open(sys.argv[3], encoding='utf-8').read()
pat = r'((?:open Classical in\n)?/-- (?:(?!\n/-- |\ntheorem ).|\n)*?\ntheorem (\w+)(?:.|\n)*?:= by)\n  sorry'
b1 = re.findall(pat, sk)
# the second frozen file: its one block with sorry is the last 'open Classical in' + doc comment + theorem, up to ':= by'
i2 = sk2.rindex('open Classical in\n/-- '); j2 = sk2.index(':= by\n  sorry', i2) + len(':= by')
name2 = re.search(r'\ntheorem (\w+)', sk2[i2:j2]).group(1)
b2 = [(sk2[i2:j2], name2)]
print('   the second frozen file has', sk2.count('sorry\n'), "line(s) ending in 'sorry' (the doc comments do not count)")
print(f"{len(b1)} fixed theorem(s) with sorry in the first frozen file, {len(b2)} in the second")
pos = []
for b, name in b1 + b2:
    print(f"   {name}: block of {len(b.splitlines())} lines found {fin.count(b)} time(s) in the finished file"); pos.append(fin.find(b))
print("   in their order:", pos == sorted(pos) and all(x >= 0 for x in pos))
second = b2[0][0]
print("   the text above the second block is the second frozen file's text above it:", fin[:fin.find(second)] == sk2[:sk2.find(second)])
print("   after the second block the frozen file has only '  sorry' and 'end Pnq':", sk2[sk2.find(second) + len(second):].strip() == 'sorry\n\nend Pnq')
print("   the finished file ends with 'end Pnq':", fin.rstrip().endswith('end Pnq'))
tail = fin[fin.find(second) + len(second):]
print("   lines after the second ':= by' in the finished file:", len(tail.strip().splitlines()), "; declarations among them:", len(re.findall(r'^\s*(theorem|lemma|def|instance|axiom|abbrev|noncomputable)\b', tail, flags=re.M)))
for n in ('card_badAt_le_choose_mul_choose', 'card_badAt_le_choose_mul_choose_of_odd'):
    print(f"   theorems named {n}:", len(re.findall(r'theorem ' + n + r'\b(?!_)', fin)))
PYEOF
echo "== 1b. escape hatches (must be none)" >> $LOG
grep -nHwE "sorry|admit|axiom|native_decide|unsafe|opaque|implemented_by" $P/Pnq/TwoFactors.lean >> $LOG 2>&1
echo "== 2. lines with instance, notation, macro, attribute, local, set_option, syntax, elab, open, namespace, end, variable (each to be looked at; 'open Classical in' stands before each fixed theorem)" >> $LOG
grep -nHE "^\s*(@\[|instance\b|notation\b|macro\b|attribute\b|local\b|set_option\b|syntax\b|elab\b|scoped\b|infix|prefix|postfix)|\bopen .* in\b|\bunseal\b|\bderiving\b|^\s*open\b|^\s*namespace\b|^\s*end\b|^\s*variable\b|^\s*section\b|^\s*universe\b" $P/Pnq/TwoFactors.lean >> $LOG 2>&1
echo "== 3. the prover's copy against the second frozen copy (source files only; only Pnq/TwoFactors.lean may differ)" >> $LOG
diff -rq --exclude .lake --exclude build.log $SK2 $P >> $LOG 2>&1
echo "-- the finished file against the second frozen file" >> $LOG; diff $SK2/Pnq/TwoFactors.lean $P/Pnq/TwoFactors.lean >> $LOG 2>&1
echo "== 4. in a fresh copy of the second frozen copy" >> $LOG
if [ -e $ALL ]; then [ "$(realpath -- $ALL)" = "$ALL" ] && [ ! -L $ALL ] || { echo "twofac-all2 resolves elsewhere or is a link: stopping" >> $LOG; cat $LOG; exit 1; }; rm -rf /home/agent3/lean/twofac-all2; fi
cp -a $SK2 $ALL
cp $P/Pnq/TwoFactors.lean $ALL/Pnq/
cd $ALL
wc -l Pnq/TwoFactors.lean >> $LOG
touch Pnq/TwoFactors.lean
bash $W lake build Pnq.TwoFactors 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/twofac-all2-build.log; echo "lake build Pnq.TwoFactors exit ${PIPESTATUS[0]}" >> $LOG
tail -1 /home/agent3/lean/twofac-all2-build.log >> $LOG
echo "lines with 'error' in the build log: $(grep -c 'error' /home/agent3/lean/twofac-all2-build.log); with 'sorry': $(grep -c 'sorry' /home/agent3/lean/twofac-all2-build.log)" >> $LOG
echo "warnings about Pnq/TwoFactors.lean in the build log:" >> $LOG; grep -n "warning: Pnq/TwoFactors.lean" /home/agent3/lean/twofac-all2-build.log | cut -c1-160 >> $LOG
bash $W lake env lean PrintTwoFactorsStatement.lean 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/twofac-all2-PrintStatement.out
echo "the first statement as Lean prints it, against the first frozen print: $(cmp -s /home/agent3/lean/twofac-all2-PrintStatement.out $SK/PrintTwoFactorsStatement.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
bash $W lake env lean PrintTwoFactorsStatement2.lean 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/twofac-all2-PrintStatement2.out
echo "the second statement as Lean prints it, against the second frozen print: $(cmp -s /home/agent3/lean/twofac-all2-PrintStatement2.out $SK2/PrintTwoFactorsStatement2.skeleton.out && echo identical || echo DIFFERENT)" >> $LOG
{ echo "import Pnq.TwoFactors"; echo "#print axioms Pnq.card_badAt_le_choose_mul_choose"; echo "#print axioms Pnq.card_badAt_le_choose_mul_choose_of_odd"; } > CheckTwoFactorsAxioms.lean
bash $W lake env lean CheckTwoFactorsAxioms.lean 2>&1 | grep -v "designed for use with the module system" > /home/agent3/lean/twofac-all2-axioms.out; cat /home/agent3/lean/twofac-all2-axioms.out >> $LOG
echo "theorems and lemmas in the file: $(grep -cE '^(theorem|lemma) ' Pnq/TwoFactors.lean); defs: $(grep -cE '^(noncomputable def|def|abbrev) ' Pnq/TwoFactors.lean)" >> $LOG
sha256sum Pnq/TwoFactors.lean >> $LOG
date -u +"second check ended %H:%M:%S UTC" >> $LOG
cat $LOG
