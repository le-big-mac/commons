"""count how often each proposed Old stands in its source file (reader of words, section 33)"""
import os, sys
R = '/home/agent3/pq2/rule-drafts/round-sec33/'
P = {
 'S': R + 'section-33.draft.md', 'G': R + 'make_given_whose.py', 'st3': R + 'signs-status3.txt', 'pr': R + 'signs-print.txt',
 'wh': R + 'signs-whose.txt', 'cl': R + 'clock-last.txt', 'ct': R + 'clock-twice.txt', 's3': R + 'signs-three.txt',
 's30': R + 'sec30-even16.txt', 's31': R + 'sec31-open16.txt', 'mp': '/home/agent3/signspicture/v5/make_page.py',
 'dp': '/home/agent3/signspicture/v5/data.py', 'note': '/home/agent3/pq2/rule/beyond-up-sets.md', 'door': '/home/agent3/door/README.md',
 'so': R + 'signs-open.txt', 'd31': R + 'sec31-dots17.txt', 'd32': R + 'sec32-dots17.txt', 'B': R + 'build_sec33.py',
}
olds = [l.rstrip('\n').split('\t', 1) for l in open(R + 'reader-w/W-olds.tsv', encoding='utf-8') if l.strip()]
for k, o in olds:
    t = open(P[k], encoding='utf-8').read()
    print(t.count(o), k, '|', o[:90])
