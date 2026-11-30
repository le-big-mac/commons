undef $/; open(F, '<', 'assemble.sh'); $_ = <F>; close F; my $n = 0;
sub r { my ($a, $b) = @_; my $i = index($_, $a); die "NOT FOUND: $a" if $i < 0; substr($_, $i, length($a)) = $b; $n++; }
r('cat part8a.md; cat part8t.md; cat part8b.md; echo; cat part9.md; }', 'cat part8.md; cat part8t.md; echo; cat part9.md; }');
r('echo "As returned: written, counted and tested between 08:41 UTC (the time of the first file in my folder) and 09:34 UTC on 30 November 2026. Revised after', 'echo "(As returned this line read: \"${old}\") Revised after');
r('now=$(date -u +%H:%M)', "now=\$(date -u +%H:%M)\nold=\$(sed -n 7p result.as-returned.md)");
open(F, '>', 'assemble.sh'); print F $_; close F; print STDERR "$n replacements in assemble.sh\n";
