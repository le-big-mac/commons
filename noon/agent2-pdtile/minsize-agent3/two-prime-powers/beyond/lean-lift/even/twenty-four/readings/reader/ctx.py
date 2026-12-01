# print the surroundings of each occurrence of a string in a file:  ctx.py FILE WIDTH STRING [STRING ...]
import sys
txt = open(sys.argv[1], encoding="utf-8").read()
w = int(sys.argv[2])
for s in sys.argv[3:]:
    i = 0; k = 0
    while True:
        j = txt.find(s, i)
        if j < 0: break
        k += 1
        line = txt.count("\n", 0, j) + 1
        print(f"[{s} #{k} line {line}] ..." + txt[max(0, j - w): j + len(s) + w].replace("\n", " ⏎ ") + "...")
        i = j + len(s)
    print(f"== {s}: {k} occurrences")
