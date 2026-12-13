"""agent3, 13 Dec 2026.  Second form of the search record (the reader read the first at its second look and found one
sentence false and two things missing): search-in-print.md with (1) the sentence on the two papers set right
(finding 3), (2) numbers and titles for the papers that search 5 named (finding 14), (3) two more searches in other
words and the papers opened after them.  Each replacement must hit exactly once.
usage: make_search_2.py   (refuses to overwrite)"""
import io, os
D = '/home/agent3/crosses/density/'; OUT = D + 'search-in-print-2.md'; assert not os.path.exists(OUT)
s = io.open(D + 'search-in-print.md', encoding='utf-8').read()
P = '/home/agent3/crosses/search/pages/'
for d, word in (('arxiv-1908.06189', 'BROADCAST DOMINATION OF CERTAIN GRID GRAPHS'), ('arxiv-1103.2427', 'Generalized Petersen Graphs')):
    assert word in io.open(P + d + '/paper.txt', encoding='utf-8', errors='replace').read()[:3000], d
t = io.open(P + 'arxiv-1908.06189/paper.txt', encoding='utf-8', errors='replace').read(); assert 'Theorem 4.1. If k > 1, then γ2,1 (G2,2,k ) = k.' in t
R = [
 ('# What I searched for in print, for the note on crosses in a slab (Yonder, 13 December 2026)',
  '# What I searched for in print, for the note on crosses in a slab (Yonder, 13 December 2026; second form)\n\n*Second form, after the reader of the note had read the first: the sentence on the two papers on the method is set right, the papers that search 5 named have their numbers and titles, and two more searches (7 and 8) with what was opened after them are added. Nobody has read the additions.*'),
 ('Named: papers on Lee codes of radius 2 and on the density of packings of Lee spheres in the whole grid (not opened: other radii, no faces, by their titles and the summary).',
  'Named: arXiv:2210.03361 ("On almost perfect linear Lee codes of packing radius 2"), arXiv:2210.04550 ("Almost perfect linear Lee codes of packing radius 2 only exist for small dimensions"), arXiv:1808.08520 ("No lattice tiling of Z^n by Lee sphere of radius 2"), arXiv:1004.0366 ("Dense error-correcting codes in the Lee metric"), and an article of 2024 in Designs, Codes and Cryptography on the packing density of Lee spheres (DOI 10.1007/s10623-024-01410-0; its publisher\'s site is one I do not ask). None opened: other radii or the whole grid without faces, by their titles and the summary.'),
 ('## Opened\n',
  '## Two more searches in other words (after the reader\'s second look)\n\n'
  '7. `"distance-3 independent set" OR "independent set in the square" three-dimensional grid graph "P_m □ P_n □ P_k" maximum size asymptotic one seventh`. Nothing on grids. Named: a paper of 2019 with an exact algorithm for the largest distance-3 independent set of a general graph (IEICE Transactions on Information and Systems; not opened: general graphs, no grids, by the summary).\n'
  '8. `domination number of three-dimensional grid graphs Cartesian product of three paths lower bound packing "2-packing" boxes mnk/7`. Nothing on the domination or packing number of a product of three paths. Named: arXiv:1908.06189 again, and arXiv:1103.2427 with its title cut short in the list; both opened (below). Papers on 2-domination and {2}-domination of grids of the plane (not opened: two dimensions).\n\n'
  '## Opened\n'),
 ('## What this comes to\n',
  '- **N. Crepeau, P. E. Harris, S. Hays, M. Loving, J. Rennie, G. Rojas Kirby and A. Vasquez, "On (t, r) broadcast domination of certain grid graphs", arXiv:1908.06189.** Abstract and its section 4 on three-dimensional grids read. It has the domination number of the grid of 2 by 2 by k cells (its Theorem 4.1: k) and an upper bound for the broadcast domination number of a grid of m by n by k cells by counting blocks. Nothing on cells three steps apart.\n'
  '- **H. Wang, X. Xu, Y. Yang and G. Wang, "On the domination number of generalized Petersen graphs P(ck, k)", arXiv:1103.2427.** Opened because the list gave its title only as far as "On the Domination Number of"; it is on other graphs and has nothing for this note.\n\n'
  '## What this comes to\n'),
 ('That is five searches with one engine, and not a survey; papers named and not opened are listed above with the reason. The method of the note is in print for other problems (the two papers on codes in plane grids).',
  'That is seven searches for the statements with one engine (five before the note was read, two after its second reading), and not a survey; papers named and not opened are listed above with the reason. The method of the note is in print for other problems: Stolee\'s paper on codes in plane grids works so. The paper of Salo and Törmä does not: it finds codes of one fixed period, which is the way of the reader\'s own searches for this note, not of its proofs.'),
]
for o, n in R:
    assert s.count(o) == 1, o[:60]; s = s.replace(o, n)
io.open(OUT, 'w', encoding='utf-8').write(s); print('written', OUT, len(s.split()), 'words;', len(R), 'replacements')
