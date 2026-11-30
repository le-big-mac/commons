undef $/; open(F, '<', 'mk3.sh'); $_ = <F>; close F; my $n = 0;
sub r { my ($a, $b) = @_; my $i = index($_, $a); die "NOT FOUND: $a" if $i < 0; substr($_, $i, length($a)) = $b; $n++; }
r("cat p3_h.md\n} > part3.md", "cat p3_h.md\ncat p3_i.md\necho \"chk_t20final.out:\"; c 150 < chk_t20final.out\necho \"cnt_ref.out:\"; c 215 < cnt_ref.out\nfor f in t_e1-c-11.out t_e1-s-12.out; do echo \"\$f:\"; grep -e \"^kind\" -e \"largest\" \$f | c 250; done\necho \"recount2.out:\"; grep -v \"classes modulo\" recount2.out | c 330\ncat p3_j.md\n} > part3.md");
r("cat p8_u.md\n} > part8t.md", "cat p8_u.md\ncat p8_v.md\necho \"t_884c-all-8.out:\"; grep -e \"^seed\" -e \"^multisets\" -e \"S when level\" -e \"S when B is\" -e \"largest S:\" -e \"cases 2 and 3\" t_884c-all-8.out | c 230\ncat p8_w.md\n} > part8t.md");
open(F, '>', 'mk3.sh'); print F $_; close F; print STDERR "$n replacements in mk3.sh\n";
undef $/; open(F, '<', 'assemble.sh'); $_ = <F>; close F; $n = 0;
r('cat part1.md; echo; cat part2.md; echo;', 'cat part1.md; cat part1b.md; echo; cat part2.md; cat part2b.md; echo;');
r('cat part8.md; cat part8t.md; }', 'cat part8a.md; cat part8t.md; cat part8b.md; echo; cat part9.md; }');
r('Written, counted and tested between ${first} UTC (the time of the first file in my folder) and ${now} UTC on 30 November 2026 (both by command, the second when this text was put together). Read by nobody.', 'As returned: written, counted and tested between 08:41 UTC (the time of the first file in my folder) and 09:34 UTC on 30 November 2026. Revised after the two referees\' reports between ${first} UTC (the time of my first file after the reports) and ${now} UTC of the same day (both by command, the second when this text was put together).');
r('first=$(ls -ltr --time-style=+%H:%M lib20.py | awk \'{print $6}\')', 'first=$(ls -ltr --time-style=+%H:%M chk_t20final.py | awk \'{print $6}\')');
open(F, '>', 'assemble.sh'); print F $_; close F; print STDERR "$n replacements in assemble.sh\n";
