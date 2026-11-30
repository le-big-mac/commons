p = "fa_test.py"
s = open(p).read()
old1 = "style = rng.choices(['const', 'heavy', 'heavyaligned', 'byclass', 'skew', 'rich'], [10, 8, 10, 15, 22, 35])[0]"
new1 = "style = rng.choices(['const', 'heavy', 'heavyaligned', 'byclass', 'skew', 'rich', 'blocks'], [8, 7, 9, 12, 18, 28, 28])[0]"
assert s.count(old1) == 1
s = s.replace(old1, new1)
old2 = "    elif style == 'rich':\n"
new2 = '''    elif style == 'blocks':
        # every class modulo 7^l is filled with blocks of residues modulo 5: a fixed set A of two residues, its
        # complement, a pair of equal residues, all five residues: many equal slices at a root of order 5
        A = rng.sample(range(5), 2)
        Ac = [x for x in range(5) if x not in A]
        for k, js in classes.items():
            js = js[:]
            rng.shuffle(js)
            s_ = len(js)
            pos = 0
            while pos < s_:
                left = s_ - pos
                opts = []
                if left >= 2:
                    opts += ['A', 'eq']
                if left >= 3:
                    opts += ['Ac', 'Ac']
                if left >= 5:
                    opts += ['all']
                if left == 1:
                    opts = ['one']
                o = rng.choice(opts)
                if o == 'A':
                    blk = A
                elif o == 'Ac':
                    blk = Ac
                elif o == 'eq':
                    x = rng.randrange(5)
                    blk = [x, x]
                elif o == 'all':
                    blk = list(range(5))
                else:
                    blk = [rng.choice(A + Ac)]
                for x in blk:
                    first[js[pos]] = x
                    pos += 1
    elif style == 'rich':
'''
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(p, "w").write(s)
print("two places replaced")
