"""w-olds2.py: second look. (1) each of the brackets on the bound 1/sqrt(m) stands right after its anchor in the candidate
pages; (2) counts of the Old stretches of the second look's replacements in their source files."""
D = '/home/agent3/pq2/rule-drafts/round-sec35/'
def rd(f): return open(D + f, encoding='utf-8').read()
anch = [
 ('note', "β(16) = 7609/32768 < 1/4 (section 33).]", 'sec18-below.txt'),
 ('note', "for each given even m ≥ 18 it stays open.]", 'sec21-below.txt'),
 ('note', "(section 33). For each given even m ≥ 18 it is as open as it was.]", 'sec30-below.txt'),
 ('note', "7609/32768 < 1/4 (section 33); for each given even m ≥ 18 it is as open as it was.]", 'sec31-below.txt'),
 ('note', "holds for sixteen too, given the texts; for each given even m ≥ 18 it is as open as it was.", 'sec31-below.txt'),
 ('note', "counts from searches (section 33).]", 'sec31-counts.txt'),
 ('signs', "It is open for each given even m ≥ 18.]", 'signs-below-a.txt'),
 ('signs', "7609/32768 < 1/√16); open for each given even m ≥ 18.]", 'signs-below-b.txt'),
 ('clock', "From eighteen marks on it is still not proved for any given even number.]", 'clock-below.txt'),
 ('front', "my searches for eighteen, twenty and twenty-two elements (counts, no theorems)", 'front-counts.txt'),
]
for page, a, piece in anch:
    s = rd(page + '.candidate.md'); p = rd(piece).rstrip('\n')
    print(s.count(a), 'anchor(s);', s.count(a + p), 'with the bracket right after |', page, '|', piece, '|', p[:90])
olds = [
 ('know.txt', 'had 0.55 for "no gap" where my rule says 0.85'),
 ('know.txt', '(the second referee has since read it: "holds as written")'),
 ('signs-status.txt', 'one sentence of a remark overstated what a number needs'),
 ('signs-status.txt', 'At the second looks each referee read as new what another referee of the same text had drawn; every such piece held.'),
 ('signs-status.txt', 'Two links are weaker than the rest:'),
 ('signs-status.txt', '(a referee of that row has now read it with its proof).'),
 ('index-line.txt', 'none found a gap or a wrong number in a statement; on paper.'),
 ('owner-note.txt', 'was read again only by the referees who found it'),
 ('owner-note.txt', 'The other recounted every count with a program of its own, all as I had them,'),
 ('owner-note.txt', 'for every number of marks from two to nineteen'),
 ('owner-note.txt', 'a marking better than any search of mine had found'),
 ('owner-note.txt', 'in each of the four sections before'),
 ('section-35.draft.md', 'and one deal of the other five pairs): of each 378'),
 ('section-35.draft.md', 'the overlaps of the twelve multisets;'),
 ('section-35.draft.md', 'so the pattern with one copy of k odd has overlap at least 4 times the number of such pairs (u, v).'),
 ('read35.draft.txt', 'And it saw, proved in part and tested on 756 further multisets the rule told under'),
 ('given.txt', 'and the referees who drew them read them again.'),
 ('index-line.txt', 'that two of its referees drew and no other referee has read'),
]
for f, o in olds:
    print(rd(f).count(o), '|', f, '|', o[:80])
