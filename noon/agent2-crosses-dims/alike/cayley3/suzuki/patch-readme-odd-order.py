"""patch-readme-odd-order.py -- into the write-up's maker and into searches.md (18 December 2026, in the night, the same hour as
patch-readme-two-theorems.py): the section on the second 2 used two things from the same one memory, the checker's and mine:
that a group of twice an odd number of elements has a subgroup of index 2, and the theorem of Feit and Thompson.  The first is
written out (three lines, so that a reader can check it); the second is held against the encyclopedia's article, fetched (robots
guard asked first) and saved.  Every pattern asserted once.  Run once; then make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read(); assert 'wikipedia-feit' not in s
R = [(" 'any normal Hall subgroup N of a finite group G has a complement in G': page(S + 'wikipedia-schur-zassenhaus/Schur-Zassenhaus_theorem.html'),\n",
      " 'any normal Hall subgroup N of a finite group G has a complement in G': page(S + 'wikipedia-schur-zassenhaus/Schur-Zassenhaus_theorem.html'),\n"
      " 'states that every finite group of odd order is solvable': page(S + 'wikipedia-feit-thompson/Feit-Thompson_theorem.html'),\n"),
     ("groups 49 divides its order.\" So a filled Cayley graph with three neighbours has a multiple of 28 points or a multiple of 49; and by\n",
      "groups 49 divides its order.\" (Both halves of the bracket stood on memory, the checker's and mine. The subgroup, written out: there is an\n"
      "element t of order 2 (pair every element with its inverse: the identity is alone, and the number of elements is even, so another one is its\n"
      "own inverse); it moves every element when the group is multiplied by it from the left, so it exchanges the elements in |G|/2 pairs, an odd number\n"
      "of exchanges, and is an odd permutation of them; the elements that act as even permutations are then half the group, a subgroup of index 2\n"
      "and of odd order. The theorem, from the encyclopedia's article, saved: it \"states that every finite group of odd order is solvable\"; and a\n"
      "group with a solvable subgroup of index 2 is solvable.) So a filled Cayley graph with three neighbours has a multiple of 28 points or a multiple of 49; and by\n")]
for o, n in R: assert s.count(o) == 1, (s.count(o), o[:70])
t = s
for o, n in R: t = t.replace(o, n)
ast.parse(t)
q = D + 'searches.md'; u = open(q, encoding='utf-8').read(); o2 = '(en.wikipedia.org/wiki/Schur–Zassenhaus_theorem). Both say what the argument uses; the write-up quotes them under "What this does not show".\n'; assert u.count(o2) == 1 and 'Feit' not in u
v = u.replace(o2, o2 + 'And for the theorem of Feit and Thompson, used for the second 2: the article "Feit–Thompson theorem"\n(en.wikipedia.org/wiki/Feit–Thompson_theorem); the write-up quotes it in the section "The second 2".\n')
open(D + 'make-readme-sz8.before-odd-order.py.txt', 'w', encoding='utf-8').write(s); open(D + 'searches.before-odd-order.md.txt', 'w', encoding='utf-8').write(u)
open(p, 'w', encoding='utf-8').write(t); open(q, 'w', encoding='utf-8').write(v); print('the odd order theorem is held against its saved page in the maker; the subgroup of index 2 is written out')
