import sys
P = {'note': '/home/agent3/pq2/rule/beyond-up-sets.md', 'signs': '/home/agent3/pq2/rule/signs-where-it-stands.md',
     'clock': '/home/agent3/door/README.md', 'front': '/home/agent3/pq2/even-front.md'}
R = '/home/agent3/pq2/rule-drafts/round-sec35/'
tests = [
 ('clock', "From eighteen marks on it is still not proved for any given even number.]"),
 ('clock', "and 1 divided by √16 is 8,192 in 32,768. From eighteen marks on it is still not proved for any given even number.]"),
 ('signs', "It is open for each given even m ≥ 18.]"),
 ('signs', "7609/32768 < 1/√16); open for each given even m ≥ 18.]"),
 ('note', "β(16) = 7609/32768 < 1/4 (section 33).]"),
 ('note', "for each given even m ≥ 18 it stays open.]"),
 ('note', "(section 33). For each given even m ≥ 18 it is as open as it was.]"),
 ('note', "7609/32768 < 1/4 (section 33); for each given even m ≥ 18 it is as open as it was.]"),
 ('note', "holds for sixteen too, given the texts; for each given even m ≥ 18 it is as open as it was."),
 ('note', "both are passed since: 57604 of 262144 and 219190 of 1048576, counts from searches (section 33).]"),
 ('front', "my searches for eighteen, twenty and twenty-two elements (counts, no theorems)"),
 ('note', "No better ceiling for eighteen to twenty-one elements comes from the accounting of section 17's third text with the values up to seventeen put in (`seventeen/mine/third_text_bookkeeping_up_to_17.py`)."),
]
for page, t in tests:
    s = open(P[page], encoding='utf-8').read()
    print(s.count(t), page, '|', t[:110])
