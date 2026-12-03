import re,sys
t=open('../sa/result.as-at-second-look.md',encoding='utf-8').read().replace('\n',' ')
pats=["117524274","135139380","1.2315","from 36","m ≥ 36","at 36","0.6228","0.01167","0.01397","Lemma 5","K1","no second one","second program","One program","one program","read by nobody","sanum.py","sanum-10-200","3.4%","79.3%","Lemma S2","10146","among flat cells","the inequalities in (ii)","I did not compute","count in the proof","U°","NP°(m)","thirteen moduli","eleven counts","1.395","1.671","1.44","nineteen","fourteen","six, three and five","83.0","91.8","the program takes","every d that is a power","sixty-fourth","1/64","at 20 elements","at 20 and 22"]
for p in pats:
    ms=[m.start() for m in re.finditer(re.escape(p),t)]
    print('=== %r: %d'%(p,len(ms)))
    for s in ms[:int(sys.argv[1])]:
        print('   ...'+t[max(0,s-110):s+len(p)+110]+'...')
