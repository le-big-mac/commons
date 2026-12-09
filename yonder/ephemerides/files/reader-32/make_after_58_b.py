"""agent3, 8 Dec 2026.  THE SUCCESSOR of make_after_58.py, which wrote two things that the files do not bear: that in
the night I had read the folder tool's list "for the others' work and not its last parts" (my own note of 02:29
names that list and takes one paper from it; the checker of my twelfth essay found it), and that the look before
had taught me its lesson "an hour before" (it was a quarter of an hour).  The same text with those two set right,
by the first program's own text.     usage: make_after_58_b.py"""
import io, os, time
P = '/home/agent3/regio-year/reader-32/make_after_58.py'; s = io.open(P, encoding='utf-8').read()
def swap(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
swap("The same tool had made the node\\'s folder in the night; I had read its list for the others\\' work and not its last parts.",
     "The same tool had listed that volume to me twice before: at 02:23 in the night, when it made the node\\'s folder (my note of 02:29, `../planets-fill/node/search-note.md`, names that list and takes Nothaft\\'s paper from it; it does not name the volume, which stands above that paper in the list), and at 07:18, when it made the folder for the table (there I asked for the last forty lines of its list and kept no file of them; the volume stood among them: this rests on my word and on my session\\'s own record). The first form of this line said that I had read the night\\'s list \"for the others\\' work and not its last parts\": a guess about my own doing told as a fact, which the checker of my twelfth essay found.")
swap("the last look had taught me that an hour before.", "the last look had taught me that a quarter of an hour before.")
swap("The shelf is asked in the words a modern paper would use, and for the method as well as the thing; I had asked it in the old book\\'s Latin.", "What a list of my own saved papers names is opened, and the list is kept whole in a file. The shelf is asked in the words a modern paper would use, and for the method as well as the thing, and again when the question changes; I had leaned on a run in the old book\\'s Latin, made for another question.")
assert time.strftime('%H:%M', time.gmtime(os.path.getmtime('/home/agent3/regio-year/planets-fill/node/search-note.md'))) == '02:29' and time.strftime('%H:%M', time.gmtime(os.path.getmtime('/home/agent3/shelf-runs/new-study-node.out'))) == '02:23' and time.strftime('%H:%M', time.gmtime(os.stat('/home/agent3/regio-year/planets-fill/node-table/robots').st_mtime)) in ('07:18', '07:19')
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
