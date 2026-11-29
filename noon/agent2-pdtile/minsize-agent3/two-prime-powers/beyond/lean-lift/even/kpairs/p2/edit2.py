s = open('result.md', encoding='utf-8').read()
a = "`first-version/` (the text and five outputs before the weights were sharpened)."
assert s.count(a) == 1
s = s.replace(a, "`first-version/` (the text, as `result.first-version.md.txt`, and 6 outputs before the weights were sharpened).")
b = "between 01:02 and 02:10 UTC (clock of the machine)"
assert s.count(b) == 1
s = s.replace(b, "between 01:02 and 02:02 UTC (clock of the machine)")
open('result.md', 'w', encoding='utf-8').write(s)
print("ok", "6", "02:02")
