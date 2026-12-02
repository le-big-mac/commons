# usage: awk -v pat="words" -v a=200 -v b=400 -f ctx.awk FILE : every occurrence with a characters before and b after
{
  s = $0; off = 0
  while ((i = index(s, pat)) > 0) {
    st = i - a; if (st < 1) st = 1
    print NR ": …" substr(s, st, a + b + length(pat)) "…"
    print ""
    s = substr(s, i + length(pat)); off += i
  }
}
