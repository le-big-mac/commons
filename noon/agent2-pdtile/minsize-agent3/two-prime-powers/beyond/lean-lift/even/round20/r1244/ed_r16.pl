use utf8; binmode(STDERR, ':utf8');
sub slurp { my $f = shift; open(my $h, '<:utf8', $f) or die; local $/; my $t = <$h>; close $h; $t }
sub spit { my ($f, $t) = @_; open(my $h, '>:utf8', $f) or die; print $h $t; close $h }
my $n = 0; my $T;
sub r { my ($a, $b) = @_; my $i = index($T, $a); die "NOT FOUND: $a" if $i < 0; substr($T, $i, length($a)) = $b; $n++; }
$T = slurp('part4.md');
r('- **R16a, R16b** (as returned, unrefereed):', '- **R16a, R16b** (read as returned, when they were unrefereed; by the coordinator\'s word one of the two texts on (16,2,2) is final now and the other is after its last replacements; I opened neither again):');
spit('part4.md', $T);
$T = slurp('part5.md');
r('- **R16b\'s Lemma F** (as returned, unrefereed;', '- **R16b\'s Lemma F** (as I read it, as returned and then unrefereed;');
spit('part5.md', $T);
print STDERR "$n replacements\n";
