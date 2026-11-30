# Second look (e): the picture's gap, (ceiling - worst marking found) * sqrt(m), from the eighth data file.
import json
from fractions import Fraction as Fr
d = json.load(open("/home/agent3/signspicture/v8/data.json"))
rows = d["rows"]
gap = {}
for r in rows:
    g = r["ceiling_scaled"] - r["example_scaled"]
    gap[r["m"]] = g
ms = sorted(gap)
print("numbers of marks in the file:", len(ms), "from", ms[0], "to", ms[-1], "; first with a gap above 1e-12:", min(m for m in ms if gap[m] > 1e-12))
print("exact rows (kind):", [r["m"] for r in rows if r["kind"] == "exact"])
odd = [(m, round(gap[m], 6)) for m in ms if m % 2 and m >= 21]
even = [(m, round(gap[m], 6)) for m in ms if m % 2 == 0 and m >= 22]
print("odd m from 21:", odd[:12], "...")
print("   the largest odd gap: m =", max((g, m) for m, g in odd)[1])
print("even m from 22:", even[:12], "...")
print("   the largest even gap: m =", max((g, m) for m, g in even)[1], "; even gaps increasing from 22 to 26:", gap[22] < gap[24] < gap[26], "; after 26:", [(m, round(gap[m], 6)) for m in ms if m % 2 == 0 and 26 <= m <= 40])
print("unscaled, for comparison: odd", [(m, round(r["ceiling_value"] - r["example_value"], 6)) for r in rows for m in [r["m"]] if m in (21, 23, 25, 27)], "even", [(m, round(r["ceiling_value"] - r["example_value"], 6)) for r in rows for m in [r["m"]] if m in (22, 24, 26, 28, 30)])
print("22:", Fr(836512, 4194304), " 24:", Fr(3204966, 16777216), "; 800845/4194304 * 2^24 =", Fr(800845, 4194304) * 2 ** 24)
