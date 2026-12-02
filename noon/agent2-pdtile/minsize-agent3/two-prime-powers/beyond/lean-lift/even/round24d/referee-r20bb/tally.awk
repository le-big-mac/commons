function num(s, pat,   i, t) { i = index(s, pat); if (!i) return -1; t = substr(s, i + length(pat)); sub(/^ */, "", t); sub(/[^0-9].*$/, "", t); return t + 0 }
/^SUMMARY/ || /^DONE/ { next }
{
  n++; built[$1]++
  xw = num($0, "| X_W "); out = num($0, "outside sum 0: "); S = num($0, "+ S "); N = num($0, "+ N' "); A = num($0, "| A(B) ")
  if ($0 ~ /VIOLATION/) v++
  if (xw > 31848) {
    big++; i = index($0, "| row "); key = (i ? substr($0, i + 6, 3) : "none"); sub(/:.*/, "", key)
    c[key]++; if (out > mo[key]) mo[key] = out; if (S > mS[key]) mS[key] = S; if (N > mN[key]) mN[key] = N; if (A > mA[key]) mA[key] = A
    if (out > top) top = out
  } else { if ($1 ~ /split/) { sp++; if (xw > spx) spx = xw; if (out > spo) spo = out } else { oth++; if (out > otho) otho = out } }
  if ($0 ~ /9\+\(a\)/) a9++
  if ($0 ~ /S above 7202/) s7++
}
END {
  printf "multisets %d; with VIOLATION %d; X_W > 31848: %d, largest count among them %d; built with a pair over two classes modulo 7^l: %d (largest X_W %d, largest count %d); other with X_W <= 31848: %d (largest count %d); lines with the check of 9+ (a): %d; rows 1-3 with S above 7202: %d\n", n, v, big, top, sp, spx, spo, oth, otho, a9, s7
  for (k in c) printf "  row %s with X_W > 31848: %d multisets; largest count %d, S %d, N' %d, A(B) %d\n", k, c[k], mo[k], mS[k], mN[k], mA[k]
  s = "  built by mode:"; for (k in built) s = s " " k " " built[k]; print s
}
