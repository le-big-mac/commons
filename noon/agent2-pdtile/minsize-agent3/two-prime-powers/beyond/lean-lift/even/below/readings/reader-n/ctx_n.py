import io, re, sys
f, key, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
t = re.sub(r'\s+', ' ', io.open(f, encoding='utf-8').read())
ps = [m.start() for m in re.finditer(re.escape(key), t)]
print('places:', len(ps))
for p in ps[:int(sys.argv[5]) if len(sys.argv) > 5 else 1]: print('…' + t[max(0, p - a):p + len(key) + b] + '…\n')
