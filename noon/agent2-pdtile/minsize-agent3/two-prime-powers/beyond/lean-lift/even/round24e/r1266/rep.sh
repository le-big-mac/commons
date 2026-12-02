#!/bin/bash
# R1266: replace in FILE the one occurrence of the text of OLDFILE by the text of NEWFILE (exact, once; stops otherwise)
# usage: rep.sh FILE OLDFILE NEWFILE      (the last newline of each of the two files is not part of the text)
F="$1" perl -0e 'open(A,"<",$ARGV[0]) or die; local $/; $o=<A>; close A; open(B,"<",$ARGV[1]) or die; $n=<B>; close B; $o =~ s{\n\z}{}; $n =~ s{\n\z}{};
open(C,"<",$ENV{F}) or die; $s=<C>; close C; $c = () = $s =~ /\Q$o\E/g; die "NOT REPLACED: $c occurrences in $ENV{F} of: ".substr($o,0,80)."\n" unless $c==1;
$i = index($s,$o); substr($s,$i,length($o)) = $n; open(D,">",$ENV{F}) or die; print D $s; close D; print "replaced once in $ENV{F}\n";' "$2" "$3"
