s = open('edit8.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep("(read since at the second looks: part 0; both referees found it to hold), most doubtful first, as I listed it when nobody had read it:",
    "(read since at the second looks, each addition as new by the referee that had not drawn it: part 0 and the heads in part 1), most doubtful first, as I listed it when nobody had read it:")
rep("(read by both referees at their second looks: \\\"made as asked; hold\\\"", "(at its second look each referee looked at its own changes as made: \\\"made as asked; hold\\\"")
open('edit8.py', 'w', encoding='utf-8').write(s)
print('ok')
