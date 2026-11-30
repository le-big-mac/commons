use utf8; binmode(STDERR, ':utf8');
sub slurp { my $f = shift; open(my $h, '<:utf8', $f) or die; local $/; my $t = <$h>; close $h; $t }
sub spit { my ($f, $t) = @_; open(my $h, '>:utf8', $f) or die; print $h $t; close $h }
my $n = 0; my $T;
sub r { my ($a, $b) = @_; my $i = index($T, $a); die "NOT FOUND: $a" if $i < 0; substr($T, $i, length($a)) = $b; $n++; }
$T = slurp('p8_u.md');
r('The best multiset known of this row (33418) passes', 'The brief\'s multiset of this row (33418; as returned "the best multiset known of this row", which the other text\'s multiset with 33456 overtakes: below) passes');
spit('p8_u.md', $T);
$T = slurp('part8.md');
r('the largest |S′| met is 32 (the tests below).', 'the largest |S′| met is 32 (the tests below; after the second referee\'s report: all 32 are of case 1, and a multiset with 120 signings of case 2 there is counted below).');
spit('part8.md', $T);
print STDERR "$n replacements\n";
