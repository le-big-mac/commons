# fix2_l1.py : second corrections of result.md (each replacement must match exactly once).
s = open("result.md").read()
reps = [
 ("so 1/(c_m·√m) > √(π/2) = 1.2533141…, and 1.253314² = 1.570795982596 < 1.5707963267 < π/2",
  "so 1/(c_m·√m) > √(π/2), and √(π/2) > 1.253314 because 1.253314² = 1.570795982596 < 1.5707963267 < π/2"),
 ("A_100 ≤ A < A_100 + 4·10^(−6) and 0.793415 < A < 0.793420. The first numbers:",
  "A_100 ≤ A < A_100 + 4·10^(−6) and 0.793415 < A < 0.793420; with the weights up to κ⁺ = 400, A_400 ≤ A < A_400 + 3·10^(−35) and A = 0.793415325728884…. The first numbers:"),
 ("A − A_100 = Σ_(k > 100) (k − 1)·w_k·2^(1−k) ≤ Σ_(k > 100) ψ(k)·2^(1 − k/3) < 4·10^(−6) (Step 3 below has this sum).",
  "A − A_100 = Σ_(k > 100) (k − 1)·w_k·2^(1−k) ≤ Σ_(k > 100) ψ(k)·2^(1 − k/3) < 4·10^(−6) (Step 3 below has this sum; k − 1 ≤ ψ(k)). A_400 = 0.793415325728884… as well (15 places, cut off), and likewise A − A_400 ≤ Σ_(k > 400) ψ(k)·2^(1 − k/3) < 2.28·10^(−35) (`w_l1.out`, item 7, formed as T is in Step 3)."),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps))
