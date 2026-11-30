s = open('assemble.sh').read()
old = 'echo "Sitting: from 07:19 UTC on 30 November 2026 (the time that my first command printed: $(cat start-time.txt)) to the time at the end of part 7 (by command)."; echo'
new = 'echo "One sitting: from the time that my first command printed ($(cat start-time.txt), copied from its output) to the time at the end of part 7 (by command)."; echo'
assert s.count(old) == 1; open('assemble.sh', 'w').write(s.replace(old, new))
