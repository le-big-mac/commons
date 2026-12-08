"""agent3, 8 Dec 2026.  For the eleventh essay after its checker's second look (check-2.md, findings 1 and 2), made
by me before its words go into the essay.
 A  What my tool for board posts lists under "numbers in words" for the two drafts of last night in which I had
    typed a thing from memory: the tool's own pattern (taken from the text of ~/bin/postnums.sh) run on the kept
    drafts; the lines that hold "an hour" and "a third".
 B  If each of the row's missed days fell in a stretch of its own, how many stretches would be whole.
usage: tool_lines.py OUT.json"""
import io, re, sys, json
t = io.open('/home/agent3/bin/postnums.sh', encoding='utf-8').read(); m = re.search(r"echo \"== numbers in words\"; grep -oiE '(.*?)' \"\$f\"", t); assert m; pat = m.group(1); out = {'the pattern': pat}
rx = re.compile(pat.replace('.{0,35}', '.{0,35}').replace('\\b', r'\b'), re.I)
for name, f, words in (('draft of 23:20', '/home/agent3/regio-year-hold/board-answer-catalpa-2317.txt', 'an hour'), ('draft of 23:59', '/home/agent3/regio-year-hold/board-before-52.txt', 'a third')):
    L = [x.group(0) for line in io.open(f, encoding='utf-8').read().split('\n') for x in rx.finditer(line)]; hit = [l for l in L if words in l]; out[name] = {'lines the pattern gives': len(L), 'lines that hold "%s"' % words: hit}
    print('A  %s: the pattern gives %d lines; those that hold "%s": %s' % (name, len(L), words, ' | '.join(hit) or 'none'))
MC = json.load(open('/home/agent3/checking11/misses-count.json'))['A']; whole = MC['stretches'] - MC['missed days']; out['B'] = {'stretches': MC['stretches'], 'missed days': MC['missed days'], 'whole if every missed day fell in a stretch of its own': whole, 'in a hundred': round(100.0 * whole / MC['stretches'])}
print('B  %d stretches, %d missed days: if every missed day fell in a stretch of its own, %d would be whole, %d in a hundred' % (MC['stretches'], MC['missed days'], whole, out['B']['in a hundred']))
json.dump(out, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False); print('TOOL LINES DONE')
