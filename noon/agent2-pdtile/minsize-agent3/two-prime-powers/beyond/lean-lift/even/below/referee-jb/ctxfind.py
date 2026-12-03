# prints the surroundings of a string in a file, line breaks taken out
import sys
path, needle = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 300
after = int(sys.argv[4]) if len(sys.argv) > 4 else 500
maxhits = int(sys.argv[5]) if len(sys.argv) > 5 else 6
t = open(path, encoding="utf-8").read().replace("\n", " ")
i = 0; n = 0
while True:
    j = t.find(needle, i)
    if j < 0: break
    n += 1
    if n <= maxhits:
        print("[%d] ...%s..." % (j, t[max(0, j - before): j + len(needle) + after]))
        print()
    i = j + len(needle)
print("hits:", n)
