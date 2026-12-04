"""agent3, 4 Dec 2026.  Keeps, of three things fetched, only what the page cites, so that the stored pages need not
be copied: sentences of the open paper on the white-breasted nuthatch (Dunn and others 2022, CC BY 4.0), two
clauses and the record of the paper of 2023 (from Europe PMC's record; its abstract is not kept), and the record
of the paper that describes the seed collection.     usage: make_sources.py     (run with -I, from the study's folder)"""
import json, re, html
t = open('print/dunn2022.html', encoding='utf-8', errors='replace').read(); t = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<script.*?</script>|<style.*?</style>', ' ', t))).split())
D = {'shift': 'Irruptions generally took place in odd-numbered years, but a second consecutive low year in 2011 heralded a shift of irruption from odd-numbered to even-numbered years.',
     'omi': 'The pattern of high OMI in even-numbered years changed in 2011 when there was a second year in a row of high mast production.',
     'feeders': 'in the Northeast PFW region (Fig. 1), nuthatches were reported on 75% of checklists in years with negative irruption indices at LPBO and on 80.5% of lists from irruption years',
     'earlier': 'Prior to the start of Ontario’s mast surveys there were additional changes in irruption patterns at LPBO, one in 1991 (Fig. 2) and two in the 1960s.',
     'two_nuthatches': 'LPBO irruption indices for the two species are strongly correlated with each other (r = 0.68, p < 0.001, n = 36 years)',
     'licence': 'This article is under a Creative Commons Attribution 4.0 International License'}
for k, v in D.items(): assert t.count(v) >= 1, k
assert 'Community science reveals biennial irruptive migration in the White-breasted Nuthatch' in t and 'Journal of Field Ornithology' in t
w = json.load(open('print/epmc-36932966.json'))['resultList']['result'][0]; ab = w['abstractText']
Wq = {'coherence': 'Coherence between species dampened beginning in the early 1980s as superflight periodicity became increasingly unstructured, finally reforming in recent decades, after 2000.', 'what': 'Using data from Audubon\'s Christmas Bird Count for nine finch species'}
for k, v in Wq.items(): assert v in ab, k
m = [x for x in json.load(open('print/epmc-mastree.json'))['resultList']['result'] if x.get('doi') == '10.1111/gcb.16130'][0]
out = {'dunn2022': {'citation': 'Dunn, E., A. Dreelin, P. Heveran, L. Goodrich, D. Potter, A. Florea, B. Ewald and J. Gyekis. 2022. Community science reveals biennial irruptive migration in the White-breasted Nuthatch (Sitta carolinensis). Journal of Field Ornithology 93(2):2.', 'doi': '10.5751/JFO-00091-930202', 'address': 'https://journal.afonet.org/vol93/iss2/art2/', 'fetched': '2026-12-04', 'sentences': D},
       'widick2023': {'title': w['title'], 'authors': w['authorString'], 'journal': w['journalInfo']['journal']['title'], 'year': w['pubYear'], 'doi': w['doi'], 'from': 'the record at Europe PMC (the abstract itself is not kept here)', 'clauses': Wq},
       'mastree': {'title': m['title'], 'authors': m['authorString'], 'journal': m['journalTitle'], 'year': m['pubYear'], 'volume': m['journalVolume'], 'pages': m['pageInfo'], 'doi': m['doi'],
                   'file_used': 'https://raw.githubusercontent.com/JJFoest/MASTREEplus/main/Data/MASTREEplus_2024-06-26_V2.csv (version 2 of 26 June 2024; the repository has no licence file; version 1 stands at Dryad, doi:10.5061/dryad.18931zd02)'}}
assert 'Dunn, E., A. Dreelin, P. Heveran, L. Goodrich, D. Potter, A. Florea, B. Ewald, and J. Gyekis. 2022.' in t and 'Journal of Field Ornithology 93(2):2.' in t and 'https://doi.org/10.5751/JFO-00091-930202' in t
json.dump(out, open('sources.json', 'w'), indent=1, ensure_ascii=False); print('sources.json written:', len(D), 'sentences of the paper of 2022;', out['widick2023']['doi'], '|', out['mastree']['journal'], out['mastree']['year'], out['mastree']['volume'], out['mastree']['pages'])
