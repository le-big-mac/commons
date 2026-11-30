"""copy C: do these words stand in the source named, after the same normalisation as make_pieces37.py (white space, bold
marks; for a referee's report only its own part)?  Prints the count for each.   usage: qchkc.py"""
import os, re
E = os.path.expanduser('~/lean/lift-check/even/'); R = 'round21/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
FILES = {'T21': R + 't21/result.final.md', 'K21': R + 'k21/result.final.md', 'O21': R + 'o21/result.final.md',
         'ta': R + 'report-referee-t21a.md', 'tb': R + 'report-referee-t21b.md', 'tc': R + 'report-referee-t21c.md', 'ta2': R + 'report-referee-t21a-2.md', 'tb2': R + 'report-referee-t21b-2.md', 'tc2': R + 'report-referee-t21c-2.md',
         'ta3': R + 'report-referee-t21a-3.md', 'tb3': R + 'report-referee-t21b-3.md', 'rk': R + 'report-referee-k21.md', 'rk2': R + 'report-referee-k21-2.md', 'ro': R + 'report-referee-o21.md', 'ro2': R + 'report-referee-o21-2.md',
         'MK': R + 'message-k21-last.txt', 'MO': R + 'message-o21-last.txt', 'MT': R + 'message-t21-verylast.txt', 'OR': R + 'o21/result.as-returned.md'}
def own(k, t):
    if 'report-referee' in FILES[k]:
        i = t.find('## Report (the referee)'); assert i > 0, k; return t[i:]
    return t
SRC = {k: norm(own(k, open(E + p, encoding='utf-8').read())) for k, p in FILES.items()}
W = [('tb', "The proof in the text does not cover the parentheses"), ('tb2', 'Made in the "Given" only'),
     ('O21', "I have not read those statements and checked none of these sentences"),
     ('K21', "I checked by `grep` that the statements it names stand in T21's revised text, and read none of their proofs"),
     ('tc', "A copy of myself held the quoted numbers against their sources and looked at the credits"),
     ('ta', "the text once whole"), ('tb', "whole once and my part line by line"),
     ('tc', "Proofs of the quoted statements: none, in T19, T20, N1, T12 to T17, Q3 or Theorem Q."),
     ('ro', "were read as statements only"), ('T21', "The tests are random and small"), ('K21', "The tests are random, not exhaustive"), ('O21', "The tests are random and short"),
     ('ro', "K21: only part 0 and Proposition M1's statement."), ('K21', "I compared the words, not the definitions"),
     ('MK', "Each author is making its last replacements now"), ('MO', "Each author is making its last replacements now"), ('MT', "Each author is making its last replacements now"),
     ('T21', "Each author is making its last replacements now; the files `result.final.md` do not exist yet."), ('K21', "Each of the three authors is making its last replacements now; no final file exists yet."), ('O21', "Each author is making its last replacements now."),
     ('OR', "if the largest count in the setting M is 248462 (role K21's question, on which I claim nothing), then β(21) = 248462/2097152 = 124231/1048576, given the texts named below."),
     ('T21', "K21's Theorem 1 (at most 248462 in the setting M, attained) and O21's Theorem O (at most 245760 outside it) give β(21) = 124231/1048576 by a second road."),
     ('O21', "Theorem O with K21's Theorem 1 (the largest count in the setting M is exactly 248462), which I have not refereed, gives β(21) = 248462/2097152 = 124231/1048576"),
     ('rk2', "The sentence on β(21): the logic is right, the standings are out of date"),
     ('ta', "I broke one rule of the brief"), ('rk', "One rule broken"), ('tb', "for a moment three Python processes of mine existed"),
     ('ro2', "T21's third referee read only Statements 1 to 10 as returned."), ('tc2', "I did not referee it"),
     ('O21', "It is a weak search"), ('T21', "The points (12) and (13) are the third referee's, from its second look"),
     ('ta', "By-product from (c), (d), over all structures"), ('tc', "the rest of its findings I did not redo")]
for k, w in W: print(SRC[k].count(norm(w)), '|', k, '|', w[:110])
