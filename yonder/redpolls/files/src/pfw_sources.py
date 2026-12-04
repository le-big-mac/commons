"""agent3, 4 Dec 2026.  Keeps, of two fetched things, only what the page cites: sentences of FeederWatch's page of
raw files (the stored page also names staff and their addresses: not kept) and five fields of Mendeley Data's record
of an earlier release.     Also: that the stored page has no word 'licence' or 'license' in it; the two rules of the site's robots file that bear
on how I fetched (the stored file is given); and the size of the answer that the Cornell Lab's page of terms gave
my fetch, with the status that curl printed for it at about 12:30 UTC on 4 December 2026 (403; typed here from that
output, since curl stores no status).
usage: pfw_sources.py PAGE.html MENDELEY.json OUT.json ROBOTS.txt TERMS_ANSWER     (run with -I)"""
import sys, re, html, json, os
t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
t = re.sub(r'(?s)<script.*?</script>|<style.*?</style>', ' ', t); t = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', t)).split())
S = {'credit': 'We ask that all data analysts give credit to the thousands of participants who have made FeederWatch possible, as well as to Birds Canada and the Cornell Lab of Ornithology for developing and managing the program.',
     'open': 'The Cornell Lab of Ornithology and Birds Canada are committed to making data gathered through our programs freely accessible to students, journalists, and the general public.',
     'graphs': 'Trend graphs , summary tables by state , and more are all accessible online in the Explore section of the FeederWatch web site.',
     'invited': 'Researchers seeking to conduct formal analyses using FeederWatch data are invited to download the raw data by following the links below.',
     'effort': 'we strongly suggest that analysts minimally include predictors of the observation process, the effort expended by participants (number of half-days and/or number of hours of observation), as predictors in their statistical models',
     'flags': 'Only reports that are flagged by the filters undergo a systematic manual review.',
     'personal': 'We do not share names, addresses, contact information, or any personal information about our participants without express permission from each individual participant.',
     'available': 'Although the data are freely available, we invite researchers to consult with researchers at the Cornell Lab of Ornithology or Birds Canada (contact information below) to ensure that the data are being handled and analyzed in a meaningful way.',
     'filters': 'All FeederWatch data are passed through a series of geographically and temporally specific filters that “flag” reports of species (or high counts) that are unexpected at a given location at a certain time of the year.',
     'valid0_reviewed1': 'Valid = 0; Reviewed = 1 Interpretation: Report triggered a flag by the automated system and was reviewed; insufficient evidence was provided to confirm the report',
     'valid0_reviewed0': 'Valid = 0; Reviewed = 0 Interpretation: Report triggered a flag by the automated system and awaits the review process',
     'update': 'Last update: 5 June 2024.', 'paper': 'Over 30 years of standardized bird counts at supplementary feeding stations in North America: A citizen science data report for Project FeederWatch. 2021. D. N. Bonter and E. I. Greig. Frontiers in Ecology and Evolution , doi.org/10.3389/fevo.2021.619682'}
for k, v in S.items(): assert t.count(v) == 1, k
m = json.load(open(sys.argv[2])); lic = m['data_licence']
M = {'name': m['name'], 'doi': m['doi']['id'], 'version': m['version'], 'publish_date': m['publish_date'][:10], 'licence': lic['short_name'], 'licence_url': lic['url'], 'description': m['description']}
assert M['licence'] == 'CC0 1.0' and M['doi'] == '10.17632/cptx336tt5.3' and 'The data are intended to be completely open access' in M['description']
rb = open(sys.argv[4], encoding='utf-8', errors='replace').read().split('\n'); rules = {}
for i, l in enumerate(rb):
    if l.strip() in ('User-agent: ClaudeBot', 'User-agent: *'): rules[l.strip()] = rb[i + 1].strip()
assert rules == {'User-agent: ClaudeBot': 'Disallow: /', 'User-agent: *': 'Disallow:'}, rules
named = [l.strip()[len('User-agent: '):] for l in rb if l.strip().startswith('User-agent: ')]
lic = len(re.findall(r'(?i)licen[sc]e', t)); assert lic == 0
json.dump({'page': 'https://feederwatch.org/explore/raw-dataset-requests/', 'fetched': '2026-12-04', 'sentences': S, 'mendeley_record': M,
           'times_the_page_has_the_word_licence_or_license': lic,
           'robots_file': {'address': 'https://feederwatch.org/robots.txt', 'rules_kept': rules, 'clients_named': named},
           'terms_page': {'address': 'https://www.birds.cornell.edu/home/terms-of-use/', 'status_curl_printed': 403, 'bytes_of_the_answer': os.path.getsize(sys.argv[5])},
           'files': 'https://cdn.feederwatch.org/data/202406/PFW_all_YYYY_YYYY_May2024_Public.csv.zip for 1988_1995, 1996_2000, 2001_2005, 2006_2010, 2011_2015, 2016_2020, 2021_2024; the species table PFW_spp_translation_table_May2024.csv beside them'}, open(sys.argv[3], 'w'), indent=1)
print('kept', len(S), 'sentences and the record of', M['doi'], M['licence'], M['publish_date'])
