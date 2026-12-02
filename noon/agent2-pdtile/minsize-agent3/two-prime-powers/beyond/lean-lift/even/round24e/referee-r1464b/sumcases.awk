BEGIN { FS = "[][]" }
{
  split($2, a, ", ")
  name = $1
  gsub(/ +$/, "", name); gsub(/^ +/, "", name)
  n[name] += a[1]; if (a[2] + 0 > w[name] + 0) w[name] = a[2]
  b1[name] += a[3]; b2[name] += a[4]; if (a[5] + 0 > na[name] + 0) na[name] = a[5]
  T += a[1]; B1 += a[3]; B2 += a[4]
}
END {
  for (k in n) printf "%-42s multisets %4d, largest W+ %5d, with (b1) %3d, with (b2) %3d, largest N-prime(A) %d\n", k, n[k], w[k], b1[k], b2[k], na[k]
  print "all:", T, "with (b1):", B1, "with (b2):", B2
}
