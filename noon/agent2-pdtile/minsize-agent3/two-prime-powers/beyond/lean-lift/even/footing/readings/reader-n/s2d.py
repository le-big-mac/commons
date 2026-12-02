import re, json
D='/home/agent3/pq2/rule-drafts/round-sec49/'
def load(p): return open(p,encoding='utf-8').read()
rn=re.sub(r'\s+',' ',load(D+'report-reader-numbers.md'))
q="The picture's data, the sums of the fourth place and nearly every number of the section hold: I formed each again by programs of my own and found no difference in any count of the graph, any sum, time, word count or score."
print('my sentence stands in my saved report:',rn.count(q))
print('my findings marked: REQUIRED',len(re.findall(r'\*\*\d+\. REQUIRED',rn)),'OFFERED',len(re.findall(r'\*\*\d+\. OFFERED',rn)))
rw=load(D+'report-reader-words.md')
fw=json.load(open(D+'findings-words.json')); fn=json.load(open(D+'findings-numbers.json'))
print('findings-words.json:',type(fw).__name__,len(fw),'| findings-numbers.json:',len(fn))
if isinstance(fw,list): 
    from collections import Counter
    print(Counter(x.get('kind') or x.get('mark') for x in fw), list(fw[0].keys()))
    print(Counter(x.get('kind') or x.get('mark') for x in fn))
heads=re.findall(r'(?m)^(?:\*\*)?(\d+)\.\s*(?:\*\*)?\s*\(?(REQUIRED|OFFERED)',rw)
print('words report numbered heads:',len(heads),'REQUIRED',sum(h[1]=='REQUIRED' for h in heads),'OFFERED',sum(h[1]=='OFFERED' for h in heads))
if not heads:
    for l in rw.split('\n'):
        if re.match(r'\s*(\*\*)?\d+\.',l): print('   ',l[:110])
for pat in [r'[^.]*\b30\b[^.]*\b19\b[^.]*\.',r'[^.]*\b11\b namings[^.]*\.']:
    for m in re.finditer(pat,re.sub(r'\s+',' ',rw)): print('words report:',m.group(0)[:500])
out=load(D+'apply_first_reading.out').split('\n')
made=[l for l in out if re.match(r'[\w./-]+: (words|numbers) pair',l)]; left=[l for l in out if l.startswith('LEFT OUT')]; mine=[l for l in out if ': MINE:' in l]
print('pairs made',len(made),'| with a change:',len([l for l in made if 'WITH' in l or 'SHORTENED' in l]),'| LEFT OUT lines',len(left),'of them NOT MADE',len([l for l in left if 'NOT MADE' in l]),'| MINE lines',len(mine))
print('items in my-own-changes.txt:',len(re.findall(r'(?m)^\d+\. ',load(D+'my-own-changes.txt'))))
clock=load('/home/agent3/door/README.md')
i=clock.index('*Added at 13:56 UTC on 2 December.*'); j=clock.find('\n\n',i); note=clock[i:j]
print('clock note of 13:56, chars',len(note)); 
for m in re.finditer(r'[^.]*(row|exactly|eighteen)[^.]*\.',note): print('   ',m.group(0)[:400])
olds=[(D+'section-49.draft.md','The second version still lacked eleven takings among the namings that the referee looked up in place'),
 (D+'section-49.draft.md','and 11 further namings that both instances\' graphs have are not squares and were read in place by nobody.'),
 (D+'read49-candidate.txt','12 were left out where the two readers named one stretch'),
 (D+'read49-candidate.txt','The replacements of both were made by program, word for word: 51 pairs;'),
 (D+'read49-candidate.txt','By a program of its own it also found that the picture lacks 11 namings that both instances\' graphs have and nobody read.'),
 ('/home/agent3/lean/lift-check/even/footing/make_map.py','The picture can also lack squares: the program had missed three of the takings that were read, and it does not read every form in which a text is named.')]
for f,o in olds: print(load(f).count(o),'|',f.split('/')[-1],'|',o[:80])
