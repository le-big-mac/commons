use utf8; binmode(STDOUT, ':utf8'); binmode(STDERR, ':utf8');
sub slurp { my $f = shift; open(my $h, '<:utf8', $f) or die; local $/; my $t = <$h>; close $h; $t }
sub spit { my ($f, $t) = @_; open(my $h, '>:utf8', $f) or die; print $h $t; close $h }
my $n = 0; my $T;
sub r { my ($a, $b) = @_; my $i = index($T, $a); die "NOT FOUND: $a" if $i < 0; substr($T, $i, length($a)) = $b; $n++; }
$T = slurp('p3_f.md');
r('146, 144 and 130 are MET (the rows (8,2,2), (6,4,2), (4,4,4)); the other rows are probed from below, most from far below.', '146, 144, 130 and 48 are MET (the rows (8,2,2), (6,4,2), (4,4,4), (8,4)), and so are the three rows with 0; the other rows are probed from below, most from far below. (Changed after the first referee\'s report, its change 3: as returned "146, 144 and 130 are MET", without the 48 that the table shows. The first referee\'s own runs met the same seven rows and, in the other rows, at most 76, 70, 60, 40, 70, 54, 24, 40, 36, 56, 36, 36.)');
spit('p3_f.md', $T);
$T = slurp('p3_g.md');
r('Y inside the class of six) and so is 544', 'Y inside the class of six and Y the class of four at 7: the last words added after the second referee\'s report, its change 6) and so is 544');
r('so the 576, and with it Remark N16′\'s 96, is tested by assertion only.', 'so the 576, and with it Remark N16′\'s 96, is tested by assertion only. (After the second referee\'s report, its change 5: the case can be probed higher than I did. Its hand-built multiset of sixteen on Z_5005 has N_5 = ∅ and |N′| = 78, and its runs met W = 420 there; a multiset of the row on Z_105 has |S′| = 344 with N_5 empty in both unions. I counted the first and the third: block (6). 96, 576 and 600 stay unmet.)');
spit('p3_g.md', $T);
$T = slurp('p3_h.md');
r('the largest \|N_5\| there is not printed |', 'the largest \|N_5\| there is not printed by my programs; by the second referee\'s report it is 70, met in its runs |');
r('| not met (70; W 346) |', '| not met (70; W 346; the second referee: 78 and 420, block (6)) |');
spit('p3_h.md', $T);
$T = slurp('p3_a.md');
r('for the side finding `k1113.py`.', 'for the side finding `k1113.py`; after the reports `chk_t20final.py`, `cnt_ref.py`, `t_e1.py`, `t_884c.py` (block (6) and part 8).');
spit('p3_a.md', $T);
print STDERR "$n replacements\n";
