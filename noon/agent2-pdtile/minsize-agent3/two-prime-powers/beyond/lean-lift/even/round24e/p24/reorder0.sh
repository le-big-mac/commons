set -e
f=part0.md
head -1 $f > title.tmp
sed -n 3p $f > first.tmp
grep -q '^\*\*This is the role' first.tmp
{ cat first.tmp; echo; cat title.tmp; echo; sed -n '5,$p' $f; } > part0.new
mv part0.new $f; rm -f title.tmp first.tmp
