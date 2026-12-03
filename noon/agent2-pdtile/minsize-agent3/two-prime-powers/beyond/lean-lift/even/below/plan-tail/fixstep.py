# fixstep.py : the checkpoint was pickled by tailtab.py run as a program, so its class is "__main__.Tab"; tell pickle where it is.
p = 'step.py'
s = open(p).read()
old = "with open('state-%s.pkl' % mode, 'rb') as fh:\n"
new = "import __main__\n__main__.Tab = tt.Tab\nwith open('state-%s.pkl' % mode, 'rb') as fh:\n"
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print('RESULT step.py fixed')
