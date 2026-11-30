use utf8; binmode(STDOUT, ':utf8'); binmode(STDERR, ':utf8');
sub slurp { my $f = shift; open(my $h, '<:utf8', $f) or die; local $/; my $t = <$h>; close $h; $t }
sub spit { my ($f, $t) = @_; open(my $h, '>:utf8', $f) or die; print $h $t; close $h }
my $n = 0; my $T;
sub r { my ($a, $b) = @_; my $i = index($T, $a); die "NOT FOUND: $a" if $i < 0; substr($T, $i, length($a)) = $b; $n++; }
$T = slurp('part1b.md');
r('The largest number met under (4,4,4,4,4) is 33736 (the first referee\'s multiset, part 3).', 'The largest number met under (4,4,4,4,4) is 33824, with a class of twelve of 144 (a run of mine after the reports); with a class of 146 it is 33744 (the first referee\'s multiset has 33736): part 3 (6).');
spit('part1b.md', $T);
$T = slurp('part0.md');
r('The largest number met under (4,4,4,4,4) is 33736 (the first referee\'s multiset, counted here).', 'The largest number met under (4,4,4,4,4) is 33824 (a run of mine after the reports, with a class of twelve of 144; with a class of 146: 33744; the first referee\'s multiset has 33736).');
spit('part0.md', $T);
$T = slurp('part7.md');
r('the referee\'s multiset on Z_945, counted here; under (4,4,4,4,4) such a multiset has at most 33888.)', 'the referee\'s multiset on Z_945, counted here; a run of mine after the reports met 33744 with such a class; under (4,4,4,4,4) such a multiset has at most 33888.)');
spit('part7.md', $T);
print STDERR "$n replacements\n";
