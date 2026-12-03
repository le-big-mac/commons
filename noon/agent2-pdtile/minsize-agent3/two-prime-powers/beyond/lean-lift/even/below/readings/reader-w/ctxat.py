import sys
D = '/home/agent3/pq2/rule-drafts/round-sec50/'
name, pos, before, after = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
t = open(D + name, encoding='utf-8').read()
print(t[max(0,pos-before):pos+after].replace('\n', ' ⏎ '))
