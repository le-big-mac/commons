# by row: count, largest A(B), N', S, out, largest bound, smallest bound-out; only lines with X_W > 31848
function num(s, pat,   i, t) { i = index(s, pat); if (!i) return -1; t = substr(s, i + length(pat)); sub(/^ */, "", t); sub(/[^0-9].*$/, "", t); return t + 0 }
/^SUMMARY/ || /^ALL/ { next }
{
  lines++
  xw = num($0, "| X_W "); zc = num($0, " Z(C) "); out = num($0, "| out "); S = num($0, "+ S "); N = num($0, "+ N' "); A = num($0, "| A(B) "); b = num($0, "| bound ")
  if (xw > 31848) {
    big++; if (xw != 31850 || zc != 31850) odd++
    i = index($0, "X_W > 31848; "); key = substr($0, i + 13)
    c[key]++; if (A > mA[key]) mA[key] = A; if (N > mN[key]) mN[key] = N; if (S > mS[key]) mS[key] = S; if (out > mo[key]) mo[key] = out; if (b > mb[key]) mb[key] = b
    if (out > maxout) maxout = out
    if (out > b) viol++
  } else { small++; if ($0 ~ /pairs split/ ) { sp++; if (zc == 31850) spz++; if (xw > spx) spx = xw; if (out > spo) spo = out } }
  if ($0 ~ /Z_42525/ && out == 501440) t1++; if ($0 ~ /Z_42525/ && out == 501568) t2++
}
END {
  for (k in c) printf "%s | %d | A(B) %d | N' %d | S %d | out %d | bound %d\n", k, c[k], mA[k], mN[k], mS[k], mo[k], mb[k]
  printf "lines %d; X_W > 31848: %d (not 31850 = Z(C): %d); largest out among them %d; out above its bound: %d; lines with pairs split*: %d, of them Z(C) = 31850: %d, largest X_W %d, largest out %d; Z_42525 lines with out 501440: %d, 501568: %d\n", lines, big, odd, maxout, viol, sp, spz, spx, spo, t1, t2
}
