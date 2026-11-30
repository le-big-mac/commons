# merges the tables of test_cols.py outputs: for each first split the number of multisets and the largest values met
BEGIN { FS = "|" }
$2 ~ /^ \(/ && NF >= 9 {
    k = $2; gsub(/ /, "", k)
    if (!(k in seen)) { order[++n] = k; seen[k] = 1 }
    cnt[k] += $3; nii[k] += $4; niii[k] += $6
    split($5, a, "/"); v = a[1]; gsub(/ /, "", v); col2[k] = a[2]; if (v != "-" && v + 0 > ii[k] + 0) ii[k] = v + 0
    split($7, b, "/"); v = b[1]; gsub(/ /, "", v); col3[k] = b[2]; if (v + 0 > iii[k] + 0) iii[k] = v + 0
    v = $8; gsub(/ /, "", v); if (v != "-" && v + 0 > np[k] + 0) np[k] = v + 0
    split($9, c, "/"); v = c[1]; gsub(/ /, "", v); col4[k] = c[2]; if (v != "-" && v + 0 > tot[k] + 0) tot[k] = v + 0
}
END {
    print "| first split | multisets | with II (or S') not empty | II other: met / column | with III outside F_0 | III: met / column | N': met | outside F_0: met / row |"
    print "|---|---|---|---|---|---|---|---|"
    for (i = 1; i <= n; i++) { k = order[i]; T += cnt[k]
        printf "| %s | %d | %d | %d /%s| %d | %d /%s| %d | %d /%s|\n", k, cnt[k], nii[k], ii[k], col2[k], niii[k], iii[k], col3[k], np[k], tot[k], col4[k] }
    print "multisets in all:", T
}
