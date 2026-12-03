# two wordings in part2-statements.md and one in part8-changes.md (each asserted once), after reading the assembled revision
import io
reps = {
 'part2-statements.md': [
  ("so it holds for constants up to 1.182880 and no further.", "so it holds for constants up to about 1.18288 and no further."),
  ("So the constant of (J2) has at most 5.2 per cent of room by this decoration (4.7 per cent by the K′ ≥ 1.0088354247 above), and only for large h.",
   "So the constant of (J2) has at most 5.2 per cent of room by this decoration (4.7 per cent by the K′ ≥ 1.0088354247 above); this is seen at large h only."),
 ],
 'part8-changes.md': [
  ("0.998808, 1.182880 and h₀(32) = 29 with 1.186869 (J5 (iv))", "0.998808, 1.18288 and h₀(32) = 29 with 1.186869 (J5 (iv))"),
 ],
}
for p, lst in reps.items():
    t = io.open(p, encoding='utf-8').read()
    for a, b in lst:
        assert t.count(a) == 1, (p, a[:50])
        t = t.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(t)
    print(p, len(lst))
