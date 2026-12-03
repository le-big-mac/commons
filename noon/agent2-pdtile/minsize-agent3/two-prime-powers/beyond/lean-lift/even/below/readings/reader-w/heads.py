import sys, re
B = '/home/agent3/lean/lift-check/even/below/'
cap = int(sys.argv[1])
for r in sys.argv[2:]:
    t = open(B + r + '/result.final.md', encoding='utf-8').read()
    lines = [l for l in t.split('\n') if l.strip()]
    print('=====', r, 'words', len(t.split()))
    print(lines[0][:1200])
    print('--')
    print(lines[1][:cap])
    print()
