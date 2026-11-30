import sys, re
T = open('result.md').read(); END = sys.argv[1]
m = re.findall(r"`start-last.txt`\) and (\d\d:\d\d) UTC \(by command, when the last of them was applied\)", T); assert len(m) == 1
T = T.replace("`start-last.txt`) and " + m[0] + " UTC (by command, when the last of them was applied)", "`start-last.txt`) and " + END + " UTC (by command, when the last change was made)")
open('result.md', 'w').write(T); print('time written:', END)
