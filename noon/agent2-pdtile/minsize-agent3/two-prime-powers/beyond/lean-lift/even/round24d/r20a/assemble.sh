set -e
cat title.md part0.md part1.md > result.md
echo >> result.md
cat part2.md >> result.md
echo >> result.md
cat part3a.md part3b.md >> result.md
echo >> result.md
cat part4.md part8.md >> result.md
wc -w result.md
