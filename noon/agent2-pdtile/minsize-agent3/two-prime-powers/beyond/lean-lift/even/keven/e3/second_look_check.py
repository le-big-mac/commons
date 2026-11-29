"""The referee's second example (second look): the chain of 3 of the hybrid must be at 0 modulo the FULL power in L
of every prime of P.  Z_225, n = 1, P = {5}, one layer of each chain; my own evaluator, all signings."""
from kev import show
for name, bs in (("pairs at 1, 101, 27, 153, 54, 75, 150, 180, 135, 90, 45", (1, 101, 27, 153, 54, 75, 150, 180, 135, 90, 45)),
                 ("the same with 30, 60 for 75, 150", (1, 101, 27, 153, 54, 30, 60, 180, 135, 90, 45))):
    show("Z_225, " + name + "; residues modulo (9, 25): " + ", ".join(f"{b}:({b % 9},{b % 25})" for b in bs), 225, [(b, 2) for b in bs])
