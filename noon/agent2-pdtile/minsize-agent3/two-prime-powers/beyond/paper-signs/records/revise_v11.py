"""Version 11 of the paper (29 November 2026): one sentence of the second caution of Section 6 made exact (what was
refereed once, and what was not refereed again, under the number of Section 27 that holds the upper end for K_even),
and one sentence on this in "How this paper was made".  Run on the tenth version's sources.  As corrected after the
reader's report (round N: its offered findings 6, 7, 8, 10 and 13; the program as the reader saw it is kept beside it)."""
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
edit('sec-more.tex',[
(r"""The upper end is held by one number of Section 27 of which the last round read only the statement and the line that derives it, and which uses a paragraph and refined entries of the table of a text of Section 17 that the referee of its text did not referee (\cite{N}, Section 29, says what the weaker entry for one of them would give).""",
 r"""The upper end is held by one number of Section 27 of which the last round read only the statement and the line that derives it. That number uses a paragraph and refined entries of the table of a text of Section 17. These were refereed once, with that text (by its referee's report the paragraph holds and the table is as the referee's own program gives it; the value that the paragraph proves is also in another text of Section 17, which had a referee of its own), and not again: the author of the text of Section 27 took the numbers from the table without reading the text (the paragraph it read later, after its referee's report), its referee read the paragraph, searched for multisets above the entries without finding one, and wrote ``I did not referee them'', and the last round, by its accounts, read neither (\cite{N}, Section 29, says what the weaker entry for one of them would give)."""),
])
edit('sec-intro.tex',[
(r"""against the records by a further instance, which refereed no mathematics, and its replacements are made in its
words; no instance has read
this last version whole.""",
 r"""against the records by a further instance, which refereed no mathematics, and its replacements are made in its
words. One sentence of Section~\ref{sec:more}, in its second caution, on what was refereed once and what was not
refereed again under the number that holds the upper end, was made exact later that day (it had said only that a
referee did not referee them), and that sentence and this one were read against the records by one more instance, which refereed no mathematics, and its replacements are made in its words; no instance has read
this last version whole."""),
])
print('v11 edits made')
