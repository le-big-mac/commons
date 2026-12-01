"""Role O23, after the referee's report.  One-off edit of the new part 0: the second counter of Proposition X is a test modulo two primes, not a count."""
s = open('text/p0.md').read()
old = 'counted exactly, by two counters here and by the referee\'s two; no proof that this is the largest)'
assert s.count(old) == 1
s = s.replace(old, 'counted exactly here, confirmed by the brief\'s test modulo two primes, and counted by the referee\'s two counters; no proof that this is the largest)')
open('text/p0.md', 'w').write(s)
