#!/bin/bash
# prints the summary lines of my outputs (no computing)
cd /home/agent3/lean/lift-check/even/round22/referee-r18a2/ || exit 1
for f in t20-named.out t20-perturb.out t20-vbuild.out t20-deal.out t22-smoke.out t22-named.out t22-deal.out climb22.out t18-record.out t18-smoke.out t18-named.out t18-named2.out t18-deal.out enum1.out; do
  echo "=== $f  (error file: $(wc -c < ${f%.out}.err 2>/dev/null) bytes; VIOLATION lines: $(grep -c '^VIOLATION' $f); NOTE/RECORD lines: $(grep -c -E '^NOTE|^RECORD' $f); done line: $(grep -c '^done' $f))"
  grep -E "^mode|^climb|^   (n|maxN|maxExc|maxE|excsets|excpairs|byH|byV|kinds|maxN_not44444|maxN_other|u20a_cases|e20_cases|constExc|v_ki|v_ki_maxN|v_ki_maxE|heavy|notheavy|maxN_notheavy|maxN5_notheavy|maxA|above3600|maxN_above3600|twolevels_notheavy|maxN5_twolevels|maxNq|maxN_heavy|above3552|maxS|maxS_notboth|maxS_6442|with_doubles|max_doubles|maxSminusNA|max_out0|equalityI22a|S_eq_NA_plus_Exc_with_Exc|maxExcA|both44444|maxS_both44444|largest) |^violations" $f | cut -c1-330
done
