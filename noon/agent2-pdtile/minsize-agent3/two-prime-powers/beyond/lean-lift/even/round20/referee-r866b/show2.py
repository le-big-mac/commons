import repl2
for lab, kind, old, new in repl2.R:
    if lab in ('1', '2'):
        print(lab, kind); print('NEW:', new); print()
