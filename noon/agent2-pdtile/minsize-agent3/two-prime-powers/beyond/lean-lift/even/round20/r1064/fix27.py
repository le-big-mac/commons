def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part7.md', "(4) A process listing of mine (`pgrep` by program name) showed the command lines of two searches that are not mine (their arguments and the beginning of a seed list); I opened no folder of another role and used nothing of it.",
    "(4) Two process listings of mine (one by program name early on, one of the whole account at the end) showed command lines of processes that are not mine (program names, arguments, the beginning of a seed list); I opened no folder of another role, ended no process of another, and used nothing of it.")
print('fixed')
