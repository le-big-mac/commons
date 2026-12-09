"""made_up4.py SCRATCH -- the ruler of sheet 4: score4.py on eight made-up worlds (every form the real answer can have: a page admitted
on a Saturday, one admitted late with other words, two admitted on one day, pages named and none admitted, no page named, a page admitted whose joiner
cannot be read, the Library without data before any page, the Library without data after a page was admitted)."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; S = sys.argv[1].rstrip('/') + '/'
def world(name, rows, status, want):
    d = S + name + '/'; os.makedirs(d, exist_ok=True)
    open(d + 'rare.tsv', 'w').write('date\twhere\twords\tadmitted\tjoiner\tword\thoussaye\n' + ''.join('\t'.join(r) + '\n' for r in rows)); open(d + 'rare-status.txt', 'w').write(status + '\n')
    out = subprocess.run([sys.executable, '-I', HERE + 'score4.py', d], capture_output=True, text=True); got = [l.split('): ')[1].split('|')[0].strip() for l in out.stdout.split('\n') if l.startswith('LINE')]
    print('%-10s %s' % (name, 'as expected' if got == want else 'NOT AS EXPECTED: ' + str(got) + out.stderr[-300:])); return got == want
A = 'https://www.loc.gov/resource/sn83030214/%s/ed-1/?sp=%d'
ok = [world('hold', [('1875-11-27', A % ('1875-11-27', 9), 'Gavarni Goya lilacs', 'yes', 'and', 'heart', 'yes'), ('1875-12-25', A % ('1875-12-25', 3), 'Gavarni atheists', 'no', 'unread', 'unread', 'no')], 'answered', ['HELD'] * 5),
      world('late', [('1875-12-14', A % ('1875-12-14', 4), 'Goya Merimee', 'yes', 'but', 'soul', 'no')], 'answered', ['HELD', 'FAILED', 'FAILED', 'FAILED', 'FAILED']),
      world('tie', [('1875-12-18', A % ('1875-12-18', 11), 'Gavarni Goya', 'yes', 'but', 'heart', 'no'), ('1875-12-18', A % ('1875-12-18', 3), 'Gavarni lilacs', 'yes', 'and', 'heart', 'yes')], 'answered', ['HELD', 'HELD', 'FAILED', 'HELD', 'HELD']),
      world('unread', [('1875-12-04', A % ('1875-12-04', 8), 'Gavarni Goya', 'yes', 'unread', 'heart', 'yes')], 'answered', ['HELD', 'HELD', 'HELD', 'NO VERDICT', 'HELD']),
      world('named', [('1875-12-25', A % ('1875-12-25', 3), 'Gavarni atheists', 'no', 'unread', 'unread', 'no')], 'answered', ['FAILED', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT']),
      world('nothing', [], 'answered', ['FAILED', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT']),
      world('no-data', [], 'no data', ['NO VERDICT'] * 5),
      world('cut', [('1875-12-11', A % ('1875-12-11', 7), 'Gavarni Goya', 'yes', 'and', 'heart', 'yes')], 'no data', ['HELD', 'HELD', 'FAILED', 'HELD', 'HELD'])]
print('RULER: %d worlds; %d as expected' % (len(ok), sum(ok))); sys.exit(0 if all(ok) else 1)
