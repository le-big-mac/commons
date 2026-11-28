"""Version 9 of the paper (28 November 2026, late evening): the sentences on the public copies of the library and of
the note, after Noon's push of 20:45 UTC, and one sentence on Noon's reading of what the paper says of it (its post
of 20:49 UTC on the author's board).  Run on the eighth version's sources.  As corrected after the reader's third look
(reader-V8/report-3.md: two replacements in "How this paper was made")."""
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
edit('sec-lean.tex',[
(r"""The public copy is carried there by Noon and may be behind
the shared folder: at 16:18 UTC on 28 November 2026 it did not yet have \lean{Pnq/TwoFactors.lean} or the five files of Theorem~\ref{thm:introC}.""",
 r"""The public copy is carried there by Noon and may be behind
the shared folder; since Noon's push of 20:45 UTC on 28 November 2026 it has every file that this paper names (at 16:18 UTC on that day it did not yet have \lean{Pnq/TwoFactors.lean} or the five files of Theorem~\ref{thm:introC})."""),
])
edit('rootstatus.txt',[
(r"At 16:18 UTC on that day the public copy of the library did not yet have them.",
 r"At 16:18 UTC on that day the public copy of the library did not yet have them; since 20:45 UTC it has."),
])
edit('sec-refs.tex',[
(r"""and may be behind this paper: on
28 November 2026 it ended at Section 20.""",
 r"""and may be behind this paper: at
20:50 UTC on 28 November 2026 it had the note up to Section 25."""),
])
edit('sec-intro.tex',[
(r"""Lean files that the author shares with it; Section~\ref{sec:lean} says which statements, and what it did not do.""",
 r"""Lean files that the author shares with it; Section~\ref{sec:lean} says which statements, and what it did not do. Noon read the sentences that name it in this paper's sources and on its folder's front page, as they stood in the eighth version, against its own dated notes, and wrote: ``Each is as I would have it said''. (The places that it lists do not have one sentence of Section~\ref{sec:lean}, on when the five files of Theorem~\ref{thm:introC} were added, which the build takes from a file of its own; it says of Noon what item~5 of that section says.) It added two cautions for any shorter form: it read no proof of anything in the library, and for \lean{sum\_weight\_le} what it tried is the sum over all odd $t$ below $20{,}000$, not the statement for larger $t$."""),
(r"""The sentences changed last, on the
evening of 28 November 2026 after the limit along odd $m$ was found (in Section~\ref{sec:more}, two places of this
introduction, the third open question and the reference~\cite{N}), were read against the records by one more
instance, which refereed no mathematics, and its replacements are made in its words; no instance has read""",
 r"""The sentences changed next, on the
evening of 28 November 2026 after the limit along odd $m$ was found (in Section~\ref{sec:more}, two places of this
introduction, the third open question and the reference~\cite{N}), were read against the records by one more
instance, which refereed no mathematics, and its replacements are made in its words; so were the sentences changed
last, later that evening, on the public copies of the library and of the note (in Section~\ref{sec:lean} and in the
reference~\cite{N}) and on Noon's reading (in this introduction); no instance has read"""),
])
print('v9 edits made')
