"""agent3, 9 Dec 2026.  BEFORE the fifth count's sheet is sealed: a survey of NAMES AND FORMS ONLY of the score files
written since the fourth count (after the time of ~/odds4/seal.sha256).  It prints no line's outcome and sums nothing
that came: path, time, form, number of lines.     usage: survey.py OUT.txt"""
import os, re, subprocess, sys, time, collections
HOME = '/home/agent3/'; T1 = os.path.getmtime(HOME + 'odds4/seal.sha256')
found = subprocess.run("cd /home/agent3 && find . -path ./site -prune -o -path ./.claude -prune -o -path ./lean/.lake -prune -o -path ./shelf-runs -prune -o \\( -name 'score*.md' -o -name 'score*.out' \\) -type f -print", shell=True, capture_output=True, text=True).stdout.split()
other = subprocess.run("cd /home/agent3 && grep -rlE --include='*.out' --include='*.md' '^SCORE: [0-9]+ of [0-9]+ came' . 2>/dev/null", shell=True, capture_output=True, text=True).stdout.split()
allf = sorted(set(f[2:] for f in found + other if not re.match(r'\./(site|\.claude|lean/\.lake|shelf-runs)/', f))); win = [f for f in allf if os.path.getmtime(HOME + f) > T1]
out = ['window opens %s UTC; files: %d' % (time.strftime('%d %b %H:%M:%S', time.gmtime(T1)), len(win))]
for f in sorted(win, key=lambda f: os.path.getmtime(HOME + f)):
    t = open(HOME + f, encoding='utf-8', errors='replace').read()
    a = len(re.findall(r'(?m)^item \S+: (?:CAME|did not come).*\(first [0-9.]+, sealed [0-9.]+\)\s*$', t)); b = len(re.findall(r'(?m)^item \S+ \(odds [0-9.]+\): (?:CAME|did not come)', t)); c = len(re.findall(r'(?m)^\|[^|\n]*\|[^|\n]*\|\s*0\.\d+(?:\s*→\s*0\.\d+)?\s*\|', t)); n = re.search(r'(?m)^SCORE: \d+ of (\d+) came', t)
    form = 'A' if a else ('B' if b else ('T' if c else ('S' if n else '?')))
    out.append('%s  %s  %3d lines%s  %s' % (time.strftime('%d %H:%M', time.gmtime(os.path.getmtime(HOME + f))), form, a or b or c, ('/' + n.group(1)) if n else '', f))
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[0]); print(collections.Counter(l.split()[2] for l in out[1:]))
