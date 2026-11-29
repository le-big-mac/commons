set -e
rep(){ f="$1"; old="$2"; new="$3"; grep -qF -- "$old" "$f" || { echo "NOT FOUND in $f: $old" | cut -c1-120; exit 1; }
  OLD="$old" NEW="$new" perl -0pi -e 'my $o=$ENV{OLD}; my $n=$ENV{NEW}; my $c=()=/\Q$o\E/g; die "count $c\n" unless $c==1; s/\Q$o\E/$n/' "$f"; }
rep partD.md '`need.py` (`need-U1s.out`, `need-U02.out`)' '`need.py` (`need-U1s.out`, `need-U1s-240.out`, `need-U02.out`)'
rep partD.md '`hill_x.py` (`hill-*.out`)' '`hill_x.py` (`hill-*.out`), `check_hill.py` (`check_hill.out`), `edit_partD.sh`, `edit_final.sh` (two scripts of exact replacements in the pieces of this text)'
rep partD.md '`start_epoch.txt` (written when the folder was first used, about five minutes after the start)' '`start_epoch.txt` (written when the folder was first used, at 22:09 by its file time; the start is the 22:03:39 of the head)'
rep partD.md 'I read this in its §1 and §6, not in its definitions section of the earlier texts.' 'I read this in its §1 and §6; the definition itself is in earlier texts that I did not open.'
rep partA.md ' **K_same(D) − 1 ≤ Φ(n_1, n_2) + u_A(D) + u_B(D) ≤ P := Φ(n_1, n_2) + U + U_2**,' ' **K_same(D) − 1 ≤ Φ(n_1, n_2) + u_A(D) + u_B(D) ≤ P := Φ(n_1, n_2) + U + U_2** (U a bound for u_A, as in statement 1),'
echo ok
