# applies a file of exact replacements: blocks "@@FILE name / @@OLD / text / @@NEW / text / @@END"; each OLD must stand
# exactly once in its file (else the script stops and says which)
use strict; use warnings;
local $/; open(my $fh, '<:raw', $ARGV[0]) or die; my $all = <$fh>; close $fh;
my $n = 0;
while ($all =~ /\@\@FILE ([^\n]+)\n\@\@OLD\n(.*?)\n\@\@NEW\n(.*?)\n\@\@END\n/sg) {
  my ($f, $o, $w) = ($1, $2, $3);
  open(my $in, '<:raw', $f) or die "no file $f"; my $t = <$in>; close $in;
  my $c = () = $t =~ /\Q$o\E/g;
  die "COUNT $c in $f for: " . substr($o, 0, 90) . "\n" unless $c == 1;
  $t =~ s/\Q$o\E/$w/;
  open(my $out, '>:raw', $f) or die; print $out $t; close $out; $n++;
}
print "$n replacements made\n";
