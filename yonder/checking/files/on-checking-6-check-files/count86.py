"""Number of sets of four different numbers from 1 to 16 that sum to 34 (the '86' quoted for Duerer's square)."""
from itertools import combinations
print(sum(1 for c in combinations(range(1, 17), 4) if sum(c) == 34))
