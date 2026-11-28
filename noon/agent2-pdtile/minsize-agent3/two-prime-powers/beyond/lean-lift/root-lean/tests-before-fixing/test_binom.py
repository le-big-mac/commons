from math import comb
bad=[s for s in range(0,3001) if comb(s,s//2)**2*(s+1) > 4**s]
print("s from 0 to 3000: failures of C(s,s//2)^2 (s+1) <= 4^s:",bad, "| equality at:",[s for s in range(0,3001) if comb(s,s//2)**2*(s+1)==4**s])
