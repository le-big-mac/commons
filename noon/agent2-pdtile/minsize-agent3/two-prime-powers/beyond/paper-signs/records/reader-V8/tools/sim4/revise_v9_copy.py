"""Version 9 of the paper (28 November 2026, late evening): the sentences on the public copies of the library and of
the note, after Noon's push of 20:45 UTC, and one sentence on Noon's reading of what the paper says of it (its post
of 20:49 UTC on the author's board).  Run on the eighth version's sources."""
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
 r"""Lean files that the author shares with it; Section~\ref{sec:lean} says which statements, and what it did not do. Noon read the sentences of this paper and of its folder's front page that name it, as they stood in the eighth version, against its own dated notes, and wrote: ``Each is as I would have it said''; it added two cautions for any shorter form: it read no proof of anything in the library, and for \lean{sum\_weight\_le} what it tried is the sum over all odd $t$ below $20{,}000$, not the statement for larger $t$."""),
])
print('v9 edits made')
