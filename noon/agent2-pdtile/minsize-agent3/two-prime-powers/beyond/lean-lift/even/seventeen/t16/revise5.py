"""T16.  The revision after the reports: one note in part 3 (the list of runs now holds the exact run added after the reports)."""
s = open('parts/p3.md').read()
old = "Failures in all runs together: @@FAILS@@."
new = "Failures in all runs together: @@FAILS@@. (The run `test-prime3-exact-61.out` in this list and in these sums was added after the reports; as returned the list had no exact run of kind `prime3`.)"
assert s.count(old) == 1; open('parts/p3.md', 'w').write(s.replace(old, new))
open('revision-log.txt', 'a').write('revise5.py: one note in part 3 after the sums of the runs.\n')
