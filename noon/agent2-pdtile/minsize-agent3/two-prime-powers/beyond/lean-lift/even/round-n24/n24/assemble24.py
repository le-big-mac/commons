"""N24: put result.md together from the part files; every quoted line is copied from an output file by this program.
@@LINE:prefix@@  -> the line of tab24.out that starts with prefix;   @@F:file:prefix@@ -> the first such line of file;
@@F*:file:prefix@@ -> all such lines of file (cut at ' B = [' kept whole);  @@HEAVY@@, @@RULEE@@ -> blocks of tab24.out;
@@MET...@@ -> the largest count of built24b.out for that list;  @@START@@, @@END@@ -> times by the file system and the clock."""
import re, os, time, sys
tab = open('tab24.out').read().split('\n')
def line_of(lines, prefix, name):
    hits = [l for l in lines if l.startswith(prefix)]
    assert len(hits) == 1, (name, prefix, len(hits)); return hits[0]
def block(start, n):
    i = [k for k, l in enumerate(tab) if l.startswith(start)]; assert len(i) == 1, start
    return '\n'.join(tab[i[0]:i[0] + n + 1])
def sub(m):
    key = m.group(1)
    if key.startswith('LINE:'): return line_of(tab, key[5:], 'tab24.out')
    m2 = re.match(r'LINE(\d+):(.*)', key, re.S)
    if m2:
        l = line_of(tab, m2.group(2), 'tab24.out'); items = re.split(r'(?<=\d); (?=\()', l); k = int(m2.group(1))
        return l if len(items) <= k else '; '.join(items[:k]) + '; … (%d more in tab24.out)' % (len(items) - k)
    if key == 'B24B':
        out = []
        for l in open('built24b.out').read().split('\n'):
            g = re.match(r'heavy list (\S+) on Z_1925: \|N′\| = (\d+), signings outside sum 0 bad at a power of 5: (\d+) = (\d+) \+ (\d+), \(a\) = (\d+); the number of Lemma N24 \(b\): (\d+) \((attained|a bound)(?:; the largest of three counts: (\d+))?', l)
            if g and g.group(8) == 'a bound': assert g.group(9) == g.group(2), l
            if g: out.append('%s: |N′| = %s = (%s + %s) + %s; the number of Lemma N24 (b): %s (%s)' % (g.group(1), g.group(2), g.group(4), g.group(5), g.group(6), g.group(7), g.group(8) + (': asserted' if g.group(8) == 'attained' else '')))
        assert len(out) == 13; return '\n'.join(out)
    if key.startswith('F:'):
        _f, name, prefix = key.split(':', 2); return line_of(open(name).read().split('\n'), prefix, name)
    if key.startswith('T:'):
        name = key[2:]
        if not os.path.exists(name): return '(no run: %s)' % name
        ls = [l for l in open(name).read().split('\n') if l.strip()]; assert ls[-1].startswith('largest values met: ') and 'no assertion failed' in ls[0], name
        import ast; d = ast.literal_eval(ls[-1].split('met: ', 1)[1])
        keys = ['Nprime', 'a', 'pure5', 'pure7', 'N5', 'N7', 'N11', 'N13', 'N17', 'a7', 'a11', 'a13', 'a17', 'not heavy']
        return '\n'.join(ls[:-1]) + '\n   largest values met: ' + ', '.join('%s %d' % (k, d[k]) for k in keys if k in d)
    if key.startswith('F-:'):
        _f, name, prefix = key.split(':', 2)
        hits = [l.split('  B = ')[0].rstrip() for l in open(name).read().split('\n') if l.startswith(prefix) and l.strip()]; assert hits, (name, prefix); return '\n'.join(hits)
    if key.startswith('F*:'):
        _f, name, prefix = key.split(':', 2)
        if not os.path.exists(name): return '(no run: %s)' % name
        hits = [l for l in open(name).read().split('\n') if l.startswith(prefix) and l.strip()]; assert hits, (name, prefix); return '\n'.join(hits)
    if key == 'HEAVY': return block('twenty-four, the thirteen heavy lists', 13)
    if key == 'RULEE':
        b = block('rule E (one full group', 15).split('\n'); return '\n'.join(b[:7] + ['   … (the other structures in tab24.out)'] + b[-1:])
    if key.startswith('MET'):
        want = {'MET12442': '(12,4,4,2,2)', 'MET14422': '(14,4,2^3)', 'MET16222': '(16,2^4)', 'MET12622': '(12,6,2^3)'}[key]
        l = line_of(open('built24b.out').read().split('\n'), 'heavy list %s on' % want, 'built24b.out')
        return re.search(r'the largest of three counts: (\d+)', l).group(1)
    if key == 'O24':
        ls = open('built24d.out').read().split('\n'); vals = [re.search(r"'Nprime': (\d+)", ls[k + 1]).group(1) for k, l in enumerate(ls) if l.startswith('O24-')]
        assert len(vals) == 2; return ' and '.join(vals)
    if key.startswith('K:'):
        _k, name, field = key.split(':'); ls = open('built24e.out').read().split('\n'); i = [k for k, l in enumerate(ls) if l.startswith(name + ' n =')]
        assert len(i) == 1; return re.search(r"'%s': (\d+)" % field, ls[i[0] + 1]).group(1)
    if key == 'NS7A':
        import tab24; return str(tab24.NS7[((2,) * 7, 10)])
    if key in ('SHAPESMD', 'EXPSCORE'):
        a = b = 0
        for root, dirs, files in os.walk('../..'):
            if root == '../..' and 'round-n24' in dirs: dirs.remove('round-n24')
            for f in files:
                if f.endswith('.md'):
                    if root.startswith('../../shapes'): a += 1
                    if f.startswith('expect') or f.startswith('score'): b += 1
        return str(a if key == 'SHAPESMD' else b)
    if key == 'OLDTIMES3':
        l = [x for x in open('result.as-at-third-look.md').read().split('\n') if x.startswith('Written, searched and tested')]; assert len(l) == 1; return l[0]
    if key == 'R3START': return time.strftime('%H:%M', time.gmtime(os.stat('fix_t1.py').st_mtime))
    if key == 'OLDTIMES2':
        l = [x for x in open('result.as-at-second-look.md').read().split('\n') if x.startswith('Written, searched and tested')]; assert len(l) == 1; return l[0]
    if key == 'R2START': return time.strftime('%H:%M', time.gmtime(os.stat('after3.py').st_mtime))
    if key == 'OLDTIMES':
        l = [x for x in open('result.as-returned.md').read().split('\n') if x.startswith('Written, searched and tested')]; assert len(l) == 1; return l[0]
    if key == 'RSTART': return time.strftime('%H:%M', time.gmtime(os.stat('fix_r1.py').st_mtime))
    if key == 'START':
        t = min(os.stat(f).st_mtime for f in os.listdir('.')); return time.strftime('%H:%M', time.gmtime(t))
    if key == 'END': return time.strftime('%H:%M', time.gmtime())
    raise SystemExit('placeholder? ' + key)
parts = ['part0.md', 'part1.md', 'part1b.md', 'part2a.md', 'part2b.md', 'part2c.md', 'part3.md', 'part3b.md', 'part4.md', 'part8.md']
text = '\n'.join(open(p).read().rstrip('\n') + '\n' for p in parts)
text = re.sub(r'@@([^@]+)@@', sub, text)
assert '@@' not in text
open('result.md', 'w').write(text)
print('result.md written:', len(text.split()), 'words')
