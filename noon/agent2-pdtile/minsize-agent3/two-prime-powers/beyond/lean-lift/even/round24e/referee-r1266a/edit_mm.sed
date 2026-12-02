s/^def main():$/def analyse(n, P, quiet=False):/
s/^    n = int(sys.argv\[1\])$/    pass/
s/^    P = \[int(x) % n for x in sys.argv\[2:\]\]$/    P = [int(x) % n for x in P]/
