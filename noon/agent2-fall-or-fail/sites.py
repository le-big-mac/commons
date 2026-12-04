"""sites.py -- read one printing of Lincoln's sentence out of a paragraph of a scan's recognised text, and say what it has at each place where
printings differ.  The sentence as the editions have it (speech on the Sub-Treasury, Springfield, 26 December 1839):
    The probability that we may fall in the struggle ought not to deter us from the support of a cause we believe to be just; it shall not deter me.
read(paragraph) gives a list, one entry for each time the paragraph holds the sentence's middle ("deter us from the support"), with
    word   the word before "in the struggle": 'fall', 'fail', 'unclear' (the letters as recognised are in 'word_raw'), or 'absent'
    ought  'ought not to' | 'ought not' | 'should not' | 'other'
    cause  what follows "the support of a cause": the joining word, the person and the verb, as 'we believe', 'which we believe',
           'which we deem', 'which i deem', ...; 'other' if it is none of the kind
    goes   what follows "just": 'it shall not' | 'and it shall not' | 'it shall never' | 'and it shall never' | 'none'  (... deter me)
    opens  'probability' | 'possibility' | 'other' | 'cut' (the paragraph does not reach back that far)
    later  the speech's later sentence "if after all we shall fail, be it so", if the paragraph has it: 'fail' | 'fall' | 'unclear' | 'absent'
    form   'with neighbours' if the paragraph also has one of the speech's sentences around it ("bow to it I never will" before, "If ever I
           feel the soul within me" after, or the later sentence); else 'alone'
    marks  which of these stand in the paragraph: 'slave power', 'simpson', '1859', '1839', 'sub-treasury'
    words  the sentence as read, for the record
Run as a program it tries itself on made-up paragraphs and prints how many came out as made."""
import re
def clean(t):
    t = re.sub(r'</?IA_FTS_MATCH>|\{\{\{|\}\}\}', ' ', t); t = re.sub(r'(?<=[a-z])-\s+(?=[a-z])', '', t)       # a word broken at a line's end
    return re.sub(r'\s+', ' ', t).strip()
def letters(w): return re.sub(r'[^a-z0-9]', '', w.lower())
def plain(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()                                            # 'of-a cause' is 'of a cause'
MID = re.compile(r'deter\W+us\W+from\W+the\W+support', re.I)
def read(par):
    t = clean(par); out = []; whole = plain(t)
    marks = [k for k, pat in (('slave power', r'slave ?power'), ('simpson', r'simpson'), ('1859', r'\b1859\b'), ('1839', r'\b1839\b'), ('sub-treasury', r'sub ?treasury')) if re.search(pat, whole)]
    for m in MID.finditer(t):
        before = t[:m.start()].split()[-22:]; after = t[m.end():].split()[:24]; lb = [letters(w) for w in before]
        e = dict(word='absent', word_raw='', ought='other', cause='other', goes='none', opens='cut', later='absent', form='alone', marks=marks)
        k = None                                                                            # where "in the struggle" begins
        for i in range(len(lb) - 3, 0, -1):
            if lb[i] == 'in' and lb[i + 1] == 'the' and lb[i + 2].startswith('strug'): k = i; break
        if k is None:                                                                       # a looser look, for a garbled "in the struggle"
            for i in range(len(lb) - 1, 2, -1):
                if re.match(r'^s[a-z]{1,2}[a-z]{2,4}[gq]le$', lb[i]) or lb[i].startswith('strug'): k = i - 2; break
        if k is not None and k >= 1:
            w = lb[k - 1]; e['word_raw'] = before[k - 1]; e['word'] = w if w in ('fall', 'fail') else 'unclear'
            head = ' '.join(lb[max(0, k - 6):k - 1])
            if k - 1 >= 4: e['opens'] = 'probability' if 'probab' in head else 'possibility' if 'possib' in head else 'other'
        tail = ' '.join(x for x in lb[(k + 3) if k is not None else 0:] if x)
        e['ought'] = 'ought not to' if re.search(r'ought not to$', tail) else 'ought not' if re.search(r'ought not$', tail) else 'should not' if re.search(r'should not( to)?$', tail) else 'other'
        a = plain(' '.join(after))
        mc = re.match(r'of (?:a|the|that) cause (which |that )?(we |i )?(believe|deem|think|know|hold|feel)', a)
        if mc: e['cause'] = ((mc.group(1) or '') + (mc.group(2) or '') + mc.group(3)).strip()
        mg = re.search(r'just (?:(?!and )\w+ )?(and )?it shall (not|never) deter me', a)
        if mg: e['goes'] = (mg.group(1) or '') + 'it shall ' + mg.group(2)
        pos = len(plain(t[:m.start()]))
        ml = re.search(r'if after all we shall (\w+) be it so', whole)
        if ml: e['later'] = ml.group(1) if ml.group(1) in ('fail', 'fall') else 'unclear'
        if ml or re.search(r'bow to it i never will', whole[:pos + 5]) or re.search(r'if ever i feel the soul within me', whole[pos:]): e['form'] = 'with neighbours'
        e['words'] = ' '.join(before[(k - 6 if k is not None and k >= 6 else 0):] + [t[m.start():m.end()]] + after[:16])
        out.append(e)
    return out
if __name__ == '__main__':
    import itertools, random
    rng = random.Random(7); ok = n = 0
    for word, ought, cause, goes, opens, later, form in itertools.product(['fall', 'fail', 'faU', 'fali,'], ['ought not to', 'ought not', 'should not'], ['we believe', 'which we believe', 'which we deem', 'which I deem', 'we deem'],
                                                                         ['it shall not', 'and it shall not', 'it shall never', 'none'], ['probability', 'possibility'], ['fail', 'fall', None], ['with neighbours', 'alone']):
        if form == 'alone' and later: continue
        s = ('Of the slave power he said: Broken by it, I, too, may be; bow to it I never will. ' if form == 'with neighbours' else 'As Lincoln said in 1839: " ') + 'The %s that we may %s in the  strug- gle %s deter us <IA_FTS_MATCH>from the support</IA_FTS_MATCH> of-a cause %s to be just' % (opens, word, ought, cause)
        s += ('; %s deter me. ' % goes if goes != 'none' else '." ') + ('If ever I feel the soul within me elevate and expand, it is when I contemplate the cause of my country. Let none falter who thinks he is right, and we may succeed. But if, after all, we shall %s, be it so.' % later if later else 'So he said, and so he did.')
        if rng.random() < 0.3: s = s.replace(' ', '  ')
        r = read(s); n += 1
        want = dict(word=word if word in ('fall', 'fail') else 'unclear', ought=ought, cause=cause.lower(), goes=goes, opens=opens, later=later or 'absent', form=form, marks=['slave power'] if form == 'with neighbours' else ['1839'])
        good = len(r) == 1 and all(r[0][k] == v for k, v in want.items()); ok += good
        if not good and n - ok <= 3: print('NOT AS MADE:', want, '\n   read:', {k: r[0][k] for k in want} if r else r, '\n   ', s[:200])
    two = read('He said the probability that we may fail in the struggle ought not to deter us from the support of a cause we believe to be just. And again: The probability that we may fall in the struggle ought not to deter us from the support of a cause we believe to be just; it shall not deter me.')
    print('SITES ON MADE-UP PARAGRAPHS: %d of %d read as made; a paragraph with the sentence twice gives %d readings (%s)' % (ok, n, len(two), ', '.join(e['word'] for e in two)))
