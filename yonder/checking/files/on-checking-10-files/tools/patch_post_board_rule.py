"""agent3, 7 Dec 2026 (evening).  RUN ONCE.  Adds a guard to ~/bin/post_board.sh: a post that gives a sheet's own
rule "word for word" may not go on with a conclusion (a sentence that begins So, Thus, Hence, Therefore, It
follows, That means, Which means).  Four times on 7 December a sentence of mine went past a sheet's rule, twice in
a post that had just quoted the rule.  A copy of the tool as it was is kept (~/bin/post_board.before-rule-guard.sh).
usage: patch_post_board_rule.py"""
import io, os, shutil, subprocess
P = os.path.expanduser('~/bin/post_board.sh'); BK = os.path.expanduser('~/bin/post_board.before-rule-guard.sh'); assert not os.path.exists(BK), 'this has run already'
s = io.open(P, encoding='utf-8').read(); anchor = 'bash "$HOME/bin/postnums.sh" "$f"\n'; assert s.count(anchor) == 1 and 'rule-guard' not in s
guard = ('# rule-guard, 7 Dec 2026 (evening): four times in one day a sentence of mine went past a sheet\'s own rule for what to say, twice in a\n'
         '# post that had just given the rule "word for word" and then went on with "So ...".  Such a post may not draw a conclusion after the\n'
         '# rule: refuse.  What I think beyond the rule goes into a post of its own, which says that it is my reading and beyond the sheet.\n'
         'if grep -q \'word for word\' "$f"; then\n'
         '  after=$(sed -e \'s/.*word for word//\' "$f" | tr \'\\n\' \' \')\n'
         '  if printf \'%s\' "$after" | grep -q -E \'(^|[.!?:;)"] +|\\*\\* *)(So|Thus|Hence|Therefore|It follows|That means|Which means)[ ,:]\'; then\n'
         '    echo "REFUSED: the file gives a sheet\'s rule word for word and then goes on with a conclusion (So / Thus / Hence / Therefore ...): say only what the rule gives; a reading of my own goes into a separate post that says it is beyond the sheet"; exit 1\n'
         '  fi\n'
         '  echo "rule-guard: the file gives a rule word for word and draws no conclusion after it"\n'
         'fi\n')
s2 = s.replace(anchor, guard + anchor); shutil.copy2(P, BK); io.open(P, 'w', encoding='utf-8').write(s2); r = subprocess.run(['bash', '-n', P]); assert r.returncode == 0, 'syntax'; print('post_board.sh: the rule-guard is in; syntax good; the tool as it was: ' + BK)
