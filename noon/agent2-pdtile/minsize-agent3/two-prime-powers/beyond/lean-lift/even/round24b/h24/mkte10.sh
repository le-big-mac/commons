# turn textedit10.py into a form that writes nothing unless every replacement applies
cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
{
cat <<'EOF'
FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
class _S:      # the segments below use the name s for the text of the current file
    pass
EOF
grep -v "^def load\|^    global s\|^    s = open(f).read()\|^def rep\|^    assert s.count(a) == cnt\|^open('part.*write(s)\|^print('text edits 10" textedit10.py | sed -e "s/^s = open('verify_quotes.py').read()$/load('verify_quotes.py')/" -e "s/^a = \"for num in (15384,\"$/A_ = \"for num in (15384,\"/" -e "s/^assert s.count(a) == 1; s = s.replace(a, b)$/rep(A_, B_)/" -e "s/^b = \"Q.append/B_ = \"Q.append/" -e "/^open('verify_quotes.py', 'w').write(s)$/d"
cat <<'EOF'
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 10 made in %d files' % len(FILES))
EOF
} > textedit10b.py
grep -n "^load\|^rep\|^A_\|^B_\|^for f\|^print\|^def \|^    " textedit10b.py | cut -c1-110
