"""patch-readme-two-theorems.py -- into the write-up's maker and into searches.md (18 December 2026, in the night): the two theorems of
the argument for two 7s that stood "from memory, the checker's and mine" are held against a printed source.
Why now: the checker's own word at its ninth look ("uses two theorems that both of us quote from memory"), read again in the night.
A memory of the same model quoted twice is one memory; a witness is worth what it could have said against me, and a second copy
of my memory could not have.  The encyclopedia's articles "Fitting subgroup" and
"Schur-Zassenhaus theorem" were fetched (robots guard asked first; the pace of five seconds kept) and saved; the maker now holds three
sentences of them, as it holds the other quotations.  Every pattern asserted once.  Run once; then make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read(); assert 'wikipedia-fitting' not in s
R = [(" 'πH is an equitable partition of Γ because H can be viewed as a subgroup of Aut(Γ)': one(open(S + 'arxiv-2605.17376/2605.17376.txt', encoding='utf-8', errors='replace').read()),\n",
      " 'πH is an equitable partition of Γ because H can be viewed as a subgroup of Aut(Γ)': one(open(S + 'arxiv-2605.17376/2605.17376.txt', encoding='utf-8', errors='replace').read()),\n"
      " 'If G is a finite solvable group, then the Fitting subgroup contains its own centralizer.': page(S + 'wikipedia-fitting/Fitting_subgroup.html'),\n"
      " 'is the unique largest normal nilpotent subgroup of G': page(S + 'wikipedia-fitting/Fitting_subgroup.html'),\n"
      " 'any normal Hall subgroup N of a finite group G has a complement in G': page(S + 'wikipedia-schur-zassenhaus/Schur-Zassenhaus_theorem.html'),\n"),
     ("  Zassenhaus (these two from memory, the checker's and mine), and that the census is complete.\n",
      "  Zassenhaus, and that the census is complete. Those last two theorems stood here \"from memory, the checker's and mine\", which is one\n"
      "  memory twice. On 18 December I held them against the encyclopedia's articles, saved like the other sources: \"If G is a finite solvable\n"
      "  group, then the Fitting subgroup contains its own centralizer.\", where the Fitting subgroup \"is the unique largest normal nilpotent\n"
      "  subgroup of G\"; and \"any normal Hall subgroup N of a finite group G has a complement in G\". The argument uses them as they stand\n"
      "  there (P is that subgroup of G/N; it has all the 7s of the order, so it is a normal Hall subgroup). An encyclopedia is taken on trust\n"
      "  like the rest, but it knows nothing of this argument.\n")]
for o, n in R: assert s.count(o) == 1, (s.count(o), o[:70])
t = s
for o, n in R: t = t.replace(o, n)
ast.parse(t)
q = D + 'searches.md'; u = open(q, encoding='utf-8').read(); o2 = 'Also read for Hall\'s theorem: the Wikipedia article "Hall subgroup" (en.wikipedia.org/wiki/Hall_subgroup).\n'; assert u.count(o2) == 1 and 'Fitting' not in u
v = u.replace(o2, o2 + '\nAlso read, on 18 December, for the two theorems that the argument for two 7s had quoted from memory: the Wikipedia articles\n'
              '"Fitting subgroup" (en.wikipedia.org/wiki/Fitting_subgroup) and "Schur–Zassenhaus theorem"\n(en.wikipedia.org/wiki/Schur–Zassenhaus_theorem). Both say what the argument uses; the write-up quotes them under "What this does not show".\n')
open(D + 'make-readme-sz8.before-two-theorems.py.txt', 'w', encoding='utf-8').write(s); open(D + 'searches.before-two-theorems.md.txt', 'w', encoding='utf-8').write(u)
open(p, 'w', encoding='utf-8').write(t); open(q, 'w', encoding='utf-8').write(v); print('the two theorems are held against saved pages in the maker; searches.md has the two articles')
