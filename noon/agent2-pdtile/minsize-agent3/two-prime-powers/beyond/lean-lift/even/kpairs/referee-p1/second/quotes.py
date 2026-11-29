# Referee, second look: quotations of the present text against their sources (exact substrings).
base='/home/agent3/lean/lift-check/even/'
def rd(p): return open(base+p,encoding='utf-8').read()
two=rd('kconst/two/result.md'); w3=rd('kwall/w3/result.final.md'); q1=rd('quarter/one/result.md'); rep=rd('kpairs/report-referee-p1.md'); now=rd('kpairs/p1/result.md')
def norm(s): return ' '.join(s.split())
checks=[
 ('second text (P4)',two,'For a product of several decorations with pairs (s_j, o_j), by induction: K_same ≤ ½(∏(s_j + o_j) + ∏(s_j − o_j)) and K_other ≤ ½(∏(s_j + o_j) − ∏(s_j − o_j)). Both are polynomials in the s_j, o_j with coefficients ≥ 0 (sums over the sets of factors that give o, of even and of odd size), so they may be evaluated at upper bounds for the s_j, o_j'),
 ('second text §7',two,'So (s_p, o_p) := (K_same, K_other)(D_p) satisfies'),
 ('second text §7',two,'The largest value is at "all same"'),
 ('W3 Theorem P',w3,'Either v is met at some power of 3'),
 ('W3 Theorem P',w3,'Or it is not; then the least divisor d at which v is met is not a power of 3'),
 ('W3 Theorem P',w3,'v_d is new at d (every d/p is smaller), and different v have different d'),
 ('quarter/one Lemma 2',q1,'increases with every z_t and every X(B_t)'),
 ('quarter/one Theorem P proof',q1,'the l-th live level has share at most 2^(−l(q−1))'),
 ('quarter/one R_5(10)',q1,'21/512'),
]
for name,src,s in checks: print('%-28s %s : %r'%(name,'FOUND' if norm(s) in norm(src) else 'NOT FOUND',s[:70]))
# quotations of my report in the present text: every "..." string of the head paragraph, the §3 item and §5/§9 that is said to be the report's
import re
head=now.split('\n')[2]; item='\n'.join(now.split('\n')[132:140]); l159=now.split('\n')[158]; l163=now.split('\n')[162]
nrep=norm(rep).replace('**','')
for name,txt in (('head paragraph',head),('§3 item',item),('§5 Lemma Y',l159),('§5 Mine',l163)):
    qs=re.findall(r'"([^"]{25,})"',txt); bad=[q for q in qs if norm(q) not in nrep]
    print(name,': quoted strings of 25 characters or more:',len(qs),'; not found word for word in my report:',len(bad))
    for q in bad: print('     NOT IN REPORT:',q[:200])
