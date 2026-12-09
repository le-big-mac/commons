"""made_up2.py SCRATCH -- the ruler of sheet 2: the admitting rule tried on true and false friends, and score2.py on four made-up worlds."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE); import gather2 as G
S = sys.argv[1].rstrip('/') + '/'; good = 0; n = 0
for text, want in (('powers begin to fail? Winter is on my head and eternal spring is in my heart.', True), ('Winter is on my\nhead, and eter nal spring', True), ('WINTER IS ON MY HEAD', True), ('the immortal sym-\nphonies of the worlds', False), ('the immortal symphonies of the worlds which invite me', True),
                   ('Snows of winter are on my head I travel my weary way', False), ('the winter of my head', False), ('winter is not on my head', False), ('In winter my head is cold', False)):
    got = bool(G.admitted(text)); n += 1; good += got == want; print('%-70s admitted: %-5s %s' % (text.replace('\n', ' / ')[:70], got, 'as expected' if got == want else 'NOT AS EXPECTED'))
def world(name, rows, status, want):
    d = S + name + '/'; os.makedirs(d, exist_ok=True)
    open(d + 'tribune.tsv', 'w').write('date\twhere\tadmitted\tjoiner\tword\thoussaye\n' + ''.join('\t'.join(r) + '\n' for r in rows)); open(d + 'tribune-status.txt', 'w').write(status + '\n')
    out = subprocess.run([sys.executable, '-I', HERE + 'score2.py', d], capture_output=True, text=True).stdout; got = [l.split('): ')[1].split('|')[0].strip() for l in out.split('\n') if l.startswith('LINE')]
    print('%-10s %s %s' % (name, 'as expected' if got == want else 'NOT AS EXPECTED: ' + str(got), out.split('\n')[-3][:60])); return got == want
ok = [world('hold', [('1875-11-20', 'a', 'no', 'unread', 'unread', 'no'), ('1875-11-27', 'b', 'yes', 'and', 'heart', 'yes'), ('1875-12-05', 'c', 'yes', 'but', 'soul', 'no')], 'answered', ['HELD'] * 4),
      world('fail', [('1875-12-04', 'b', 'yes', 'but', 'heart', 'no')], 'answered', ['HELD', 'FAILED', 'FAILED', 'FAILED']),
      world('none', [('1875-11-20', 'a', 'no', 'unread', 'unread', 'no')], 'answered', ['FAILED', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT']),
      world('nodata', [], 'no data', ['NO VERDICT'] * 4)]
print('RULER: %d friends and %d worlds; %d as expected' % (n, len(ok), good + sum(ok))); sys.exit(0 if good + sum(ok) == n + len(ok) else 1)
