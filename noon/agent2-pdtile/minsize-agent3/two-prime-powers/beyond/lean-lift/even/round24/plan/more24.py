"""Further task: twenty-four elements, variants of the multiset of part 3.3 (3206110), counted over all 2^24 signings
(full24.py, exactn).  Expectations written before the runs:
 v125 : a third level of 5: the two elements that share a class modulo 25 in each class of six get different classes
        modulo 125 (modulus 3^5*5^3*7*11).  The shapes say: nothing changes, 3206110.
 psplit : the two elements of the pair P get different classes modulo 25 (inside their class modulo 5).  The shapes
        say: P must cancel in one class modulo 25 for the 288, so they go: 3205822 or less.
usage: more24.py v125|psplit"""
import sys
import full24
REC = {(31809, 0): 0, (31809, 1): 5, (36183, 0): 10, (36183, 1): 15, (60195, 0): 2, (60195, 1): 7, (41358, 0): 12, (41358, 1): 17,
       (45270, 0): 20, (45270, 1): 22, (66912, 0): 20, (66912, 1): 22, (55557, 0): 3, (55557, 1): 3, (42759, 0): 3, (42759, 1): 3,
       (17205, 0): 4, (17205, 1): 4, (79602, 0): 4, (79602, 1): 4, (45826, 0): 1, (45826, 1): 1, (65846, 0): 1, (65846, 1): 1}
which = sys.argv[1]
if which == 'v125':
    r = dict(REC); r[(66912, 0)] = 20 + 25; r[(66912, 1)] = 22 + 25          # modulo 125: the partners of 45270's elements move to another class modulo 125
    n = 243 * 125 * 7 * 11
    B = [full24.crt([p % 243, x, p % 7, p % 11], [243, 125, 7, 11]) for (p, k), x in sorted(r.items())]
else:
    r = dict(REC); r[(45826, 1)] = 6
    n = 243 * 25 * 7 * 11
    B = [full24.crt([p % 243, x, p % 7, p % 11], [243, 25, 7, 11]) for (p, k), x in sorted(r.items())]
full24.analyse(n, B, which + ': ')
