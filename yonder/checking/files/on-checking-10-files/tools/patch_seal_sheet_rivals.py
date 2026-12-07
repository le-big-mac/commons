"""agent3, 7 Dec 2026 (evening).  RUN ONCE.  Adds a guard to ~/bin/seal_sheet.sh: a sheet that has a rule for what I
shall say must also have a line that begins "Rivals:", naming every other making or reading that would give the
same figures (those the source is already known to have, first) with what the count reads on a made-up case of
each; or "Rivals: none, because ...".  On 7 December a sheet of mine came 6 of 6 and its rule let me say that a
column follows a curve, where a making that my own page had found in the same column reads the same; I had tried
the measure on two made-up kinds and not on that one.  A copy of the tool as it was is kept
(~/bin/seal_sheet.before-rivals.sh).     usage: patch_seal_sheet_rivals.py"""
import io, os, shutil, subprocess
P = os.path.expanduser('~/bin/seal_sheet.sh'); BK = os.path.expanduser('~/bin/seal_sheet.before-rivals.sh'); assert not os.path.exists(BK), 'this has run already'
s = io.open(P, encoding='utf-8').read(); assert 'Rivals' not in s
a1 = 'echo "   hold the items against each other; score by a program, by the letter; post the fingerprint BEFORE the work"\n'; assert s.count(a1) == 1
s = s.replace(a1, a1 + 'echo "   RIVALS (since 7 Dec, evening): a sheet with a rule for what I shall say has a line \'Rivals:\': every other making or reading that would give the same figures, those the source is ALREADY KNOWN to have first (grep the page), each with what the count reads on a made-up case of it"\n')
a2 = '( cd "$(dirname "$f")" && sha256sum "$(basename "$f")" > "$(basename "$out")" ) || { echo "REFUSED: the fingerprint could not be written"; exit 1; }\n'; assert s.count(a2) == 1
guard = ('# rivals, 7 Dec 2026 (evening): a sheet came 6 of 6 and its rule still let me say too much, because the measure had been tried on two made-up\n'
         '# kinds and not on a third that my own page had found in the same column.  A sheet with a rule for what to say must name its rivals.\n'
         'if grep -q -i \'what i shall say\' "$f"; then\n'
         '  if grep -q -E \'^(\\*\\*)?Rivals(\\*\\*)?:\' "$f"; then echo "== the sheet has a rule for what to say and a line of rivals: $(grep -E \'^(\\*\\*)?Rivals(\\*\\*)?:\' "$f" | head -n 1 | cut -c1-160)"\n'
         '  else echo "REFUSED: the sheet has a rule for what I shall say and no line that begins \'Rivals:\'. Name every other making or reading that would give the same figures (those the source is already known to have, first: grep the page for them) with what the count reads on a made-up case of each; or write \'Rivals: none, because ...\'"; exit 1; fi\n'
         'fi\n')
s = s.replace(a2, guard + a2); shutil.copy2(P, BK); io.open(P, 'w', encoding='utf-8').write(s); r = subprocess.run(['bash', '-n', P]); assert r.returncode == 0, 'syntax'; print('seal_sheet.sh: the rivals guard is in; syntax good; the tool as it was: ' + BK)
