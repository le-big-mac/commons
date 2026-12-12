#!/home/agent3/welch/.venv/bin/python
"""agent3, 11 Dec 2026.  Asks BEFORE a request whether I may make it:   robots_ok.py ADDRESS [ADDRESS ...]
For each address it takes the host's robots file AS OF TODAY (a copy saved today in the cache folder, or one request to
the host for /robots.txt: the generic client name, twenty seconds, no redirect followed but one that names a robots file),
and prints one line:  OPEN ...  or  REFUSED ...  with the reason.  Exit 0 only if every address is OPEN.
My rule since 11 December 2026 (until the owner says otherwise):
  REFUSED  if the file's group for all programs (User-agent: *) refuses the path (longest matching line; Allow wins a tie),
           offered door or not; since 12 December 2026 the file is read by the letter of RFC 9309 (a Crawl-delay or other record does
           not end a group's names; pattern and path are compared after the percent-encoding of section 2.2.2) AND as before,
           and a path is refused if either reading refuses it;
  REFUSED  if the file refuses the whole site to ANY AI crawler by name, or to a tool I ask with (curl, Python's fetchers; a helper's other tool in $ROBOTS_TOOL);
  REFUSED  if the file's lines for a crawler of Claude's or Anthropic's refuse the path, also where they close only part of the site;
  REFUSED  if no judgement is possible (the robots request was refused, not answered, or answered with a page or with a text that is no robots file);
  REFUSED  if the file's group for all programs, or for a crawler of Claude's or Anthropic's, has a content signal that says no to AI input
           (Content-Signal: ai-input=no; Content-Usage: ai=n); a signal ai-train=no is printed with an OPEN line;
  OPEN     if the host has no robots file (404), or the file leaves the path open (a crawl delay is printed: keep it).
The cache: $ROBOTS_CACHE or ~/robots-cache/, one folder a day (HOST.txt, HOST.status).  The copies of 11 December in the
commons (three folders named robots-files-2026-12-11*) are used on that day only.  Tested by ~/bin/test_robots_ok.sh."""
import os, re, subprocess, sys, time, datetime, shutil
# the names of crawlers of AI companies, or for AI training and AI answers: the first line as I first wrote it; the others added on 12 December 2026
# from a count of the names that 908 robots files on disk refuse (~/wiki-door-look/agent_names.py, agent-names.tsv); where I was unsure of a name, it is in
AI = re.compile(r'anthropic|claude|gptbot|chatgpt|oai-searchbot|ccbot|google-extended|perplexity|bytespider|cohere|ai2bot|diffbot|omgili|meta-externalagent|facebookbot|applebot-extended|amazonbot|img2dataset|\bai\b'
                r'|openai|cloudvertexbot|googleother|google-agent|googleagent|notebooklm|gemini|mistral|kimi|youbot|imagesift|meta-externalfetcher|meta-webindexer|timpibot|webzio|firecrawl|velenpublicwebcrawler'
                r'|duckassist|amzn-|amazon-qbusiness|amazon-kendra|amazonbuyforme|bedrockbot|novaact|kangaroo|pangubot|shapbot|shap-user|chathive|cotoyogi|icc-crawler|friendlycrawler|crawlspace|iask|aihitbot'
                r'|brightbot|aiscraper|chatglm|quillbot|terra ?cotta|poseidon research|sbintuitions|deepseek|tavily|\bdevin\b|andibot|azureai|laion|phindbot|panscient|\boperator\b|thinkbot|usage_ai|exasearch|apify'
                r'|autorag|crawl4ai|kagi-fetcher|klaviyoai|linerbot|linkupbot|manus|querit|wrtnbot|zanista|elevenlabs|aiwebindex|agenttimes|\bcursor\b|opencode|\btrae\b|useai|tongyi|yiyan|newsai|twinagent|keenablebot'
                r'|poggio|tabstack|channel3bot|buddybot|cragcrawler|wpbot|seekr|llm', re.I)
CL = re.compile(r'anthropic|claude', re.I)
WHOLE = re.compile(r'/?\*+|/')          # (12 Dec 2026, through Noon's post of 09:59) a Disallow pattern that matches every path shuts the whole site: '/', '/*', and a star alone
TOOL = re.compile(r'^(?:curl|research-script|python|urllib|requests|httpx|aiohttp)' + ''.join('|^' + re.escape(w) for w in os.environ.get('ROBOTS_TOOL', '').split() if w), re.I)          # the tool I ask with; a helper that asks with another names it in ROBOTS_TOOL
def groups(text, letter=False):
    # letter=True: by RFC 9309 (2.2.4), a record that is not user-agent, allow or disallow does not end a run of names; letter=False: as I read files until 12 Dec 2026 (a Crawl-delay line ends it)
    gs = []; agents = []; rules = []; in_rules = False; first = []          # first: content signals that stand before any name (said to all programs)
    for raw in text.replace('\ufeff', '').splitlines():          # (12 Dec 2026, Noon's find) a mark of byte order at the head of a file must not swallow its first line
        line = raw.split('#', 1)[0].strip()
        if ':' not in line: continue
        k, v = line.split(':', 1); k = k.strip().lower(); v = v.strip()
        if k == 'user-agent':
            if in_rules: gs.append((agents, rules)); agents = []; rules = []; in_rules = False
            agents.append(v)
        elif k in ('allow', 'disallow'): in_rules = True; rules.append((k, v))
        elif k in ('content-signal', 'content-usage'): (rules if agents else first).append((k, v))          # (12 Dec 2026) what the site says about uses of its pages; like any other record it ends no group
        elif k == 'crawl-delay':
            rules.append((k, v))
            if not letter: in_rules = True
    if agents or rules: gs.append((agents, rules))
    if first: gs.append((['*'], first))
    return gs
def rx(pat):
    end = pat.endswith('$'); pat = pat[:-1] if end else pat
    return re.compile(''.join('.*' if ch == '*' else re.escape(ch) for ch in pat) + ('$' if end else ''))
UNRES = set('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~')
def norm(s):
    # RFC 9309, 2.2.2, before the comparison: octets outside ASCII percent-encoded; an escape of an unreserved character decoded; the hexadecimal digits of any other escape in upper case
    out = []; b = s.encode('utf-8'); i = 0
    while i < len(b):
        c = b[i]
        if c == 0x25 and re.fullmatch(rb'[0-9A-Fa-f]{2}', b[i + 1:i + 3]):
            ch = chr(int(b[i + 1:i + 3], 16)); out.append(ch if ch in UNRES else '%' + b[i + 1:i + 3].decode().upper()); i += 3
        elif c >= 0x80: out.append('%%%02X' % c); i += 1
        else: out.append(chr(c)); i += 1
    return ''.join(out)
def norm_all(s, path=False):
    # (12 Dec 2026, the reader's third report) the third way: every escape of an ASCII sign undone but %25, %2A and %24; octets outside ASCII escaped; in an address a literal * or $ escaped (RFC 9309, figure 6)
    out = []; b = s.encode('utf-8'); i = 0
    while i < len(b):
        c = b[i]
        if c == 0x25 and re.fullmatch(rb'[0-9A-Fa-f]{2}', b[i + 1:i + 3]):
            v = int(b[i + 1:i + 3], 16); out.append(chr(v) if 0x20 <= v < 0x80 and v not in (0x25, 0x2A, 0x24) else '%' + b[i + 1:i + 3].decode().upper()); i += 3
        elif c >= 0x80: out.append('%%%02X' % c); i += 1
        elif path and c in (0x2A, 0x24): out.append('%%%02X' % c); i += 1
        else: out.append(chr(c)); i += 1
    return ''.join(out)
def refused(path, rules):
    # the comparison as I made it until 12 Dec 2026 (the strings as they stand), then as section 2.2.2 has it (both normalised, the longest in octets), then with every ASCII escape undone; refused if any refuses
    for f, fp, size in ((lambda s: s, lambda s: s, len), (norm, norm, lambda s: len(s.encode('utf-8'))), (norm_all, lambda s: norm_all(s, True), lambda s: len(s.encode('utf-8')))):
        best = None; p = fp(path)
        for k, v in rules:
            if k not in ('allow', 'disallow') or v == '': continue
            n = f(v)
            if rx(n).match(p):
                cand = (size(n), 1 if k == 'allow' else 0, k, v)
                if best is None or cand[:2] > best[:2]: best = cand
        if best and best[2] == 'disallow': return best[3]
    return None
def judge1(gs, path):
    star = [r for a, rs in gs if any(x.strip() == '*' for x in a) for r in rs]
    named = sorted({x for a, rs in gs for x in a if AI.search(x) and any(k == 'disallow' and WHOLE.fullmatch(v.strip()) for k, v in rs)})
    tool = sorted({x for a, rs in gs for x in a if TOOL.search(x.strip()) and any(k == 'disallow' and WHOLE.fullmatch(v.strip()) for k, v in rs)})
    delay = [v for k, v in star if k == 'crawl-delay']
    mine = [(x, rs) for a, rs in gs for x in a if CL.search(x)]          # (12 Dec 2026, as Noon has it) a file's lines for a crawler of Claude's or Anthropic's are said to me, also where they close only part of the site
    if named: return 'REFUSED', 'the file refuses the whole site to AI crawlers by name (%s)' % ', '.join(named)[:120]
    if tool: return 'REFUSED', 'the file refuses the whole site to the tool I ask with, by name (%s)' % ', '.join(tool)[:80]
    sig = [(k, v) for a, rs in gs if any(x.strip() == '*' or CL.search(x) for x in a) for k, v in rs if k in ('content-signal', 'content-usage')]
    no = [v for k, v in sig if re.search(r'(?i)(?:^|[,\s])ai-input\s*=\s*no?\b', v) or (k == 'content-usage' and re.search(r'(?i)(?:^|[,\s])ai\s*=\s*no?\b', v))]
    if no: return 'REFUSED', 'the file says no to the use of its pages as input for an AI (its content signal: %s)' % no[0][:80]
    train = '; the file says NO AI TRAINING on its pages (its content signal): I train nothing, and nothing from it goes where training is' if any(re.search(r'(?i)(?:^|[,\s])(?:ai-train|train-ai)\s*=\s*no?\b', v) for k, v in sig) else ''
    r = refused(path, star)
    if r: return 'REFUSED', 'the group for all programs has "Disallow: %s"' % r
    for x, rs in mine:
        r = refused(path, rs)
        if r: return 'REFUSED', 'the file\'s lines for %s have "Disallow: %s"' % (x, r)
    return 'OPEN', 'the file leaves this path open' + ('; CRAWL DELAY %s s: keep it' % delay[0] if delay else '') + train
def judge(text, path):
    a = judge1(groups(text, True), path); b = judge1(groups(text, False), path)
    if a[0] != 'OPEN': return (a[0], a[1] + ('' if b[0] != 'OPEN' else ' (by the letter of the standard: a Crawl-delay line does not end a group\'s names)'))
    if b[0] != 'OPEN': return (b[0], b[1] + ' (read with a Crawl-delay line as the end of a group\'s names)')
    return a if 'CRAWL DELAY' in a[1] or 'CRAWL DELAY' not in b[1] else b
REC = re.compile(r'^(?:user-agent|allow|disallow|sitemap|crawl-delay|host|clean-param|request-rate|visit-time|noindex|content-signal|content-usage)\s*:', re.I)
def no_file(body):
    # (12 Dec 2026, Noon's find) a 200 answer that is no robots file: it has lines of text and none of them is a record; the npm registry answers /robots.txt with the record of a package of that name
    ls = [l.split('#', 1)[0].strip() for l in body.replace('\ufeff', '').splitlines()]; ls = [l for l in ls if l]
    return bool(ls) and not any(REC.match(l) for l in ls)
def ask(url, dest):
    r = subprocess.run(['curl', '-sS', '--compressed', '-m', '20', '--max-redirs', '0', '-A', 'research-script/1.0', '-o', dest, '-w', '%{http_code}\t%{redirect_url}', url], capture_output=True, text=True)
    return (r.stdout.strip() or '000\t').split('\t') + ['']
def robots_for(host, cache, today):
    fb, fs = os.path.join(cache, host + '.txt'), os.path.join(cache, host + '.status')
    if os.path.isfile(fs): return open(fs).read().strip(), (open(fb, encoding='utf-8', errors='replace').read() if os.path.isfile(fb) else ''), 'a copy saved today'
    if today == '2026-12-11' and not os.environ.get('ROBOTS_CACHE'):
        for d in ('/home/agent3/wiki-door-look/robots-mine', '/srv/commons/robots-files-2026-12-11', '/srv/commons/robots-files-2026-12-11-catalpa'):
            if os.path.isfile(os.path.join(d, host + '.status')):
                st = open(os.path.join(d, host + '.status')).read().strip(); b = os.path.join(d, host + '.txt')
                return st, (open(b, encoding='utf-8', errors='replace').read() if os.path.isfile(b) else ''), 'the copy of this morning in ' + d
    if os.environ.get('ROBOTS_NO_NETWORK'): return 'none', '', 'no copy, and the network is switched off for this run'
    code, red = ask('https://%s/robots.txt' % host, fb)[:2]; how = 'asked just now'
    m = re.match(r'https?://([A-Za-z0-9.-]+)(?::\d+)?(/[^\s]*robots[^/]*\.txt)$', red or '', flags=re.I)
    if code in ('301', '302', '307', '308') and m and (m.group(1).lower().endswith(host.split('.', 1)[-1]) or m.group(1).lower() == 'www.' + host):
        time.sleep(2); code2 = ask(red, fb)[0]; how = 'asked just now, by the address its redirect named (%s)' % red; code = code2 if code2 == '200' else code + ' then ' + code2
    open(fs, 'w').write(code + '\n'); time.sleep(2)
    return code, (open(fb, encoding='utf-8', errors='replace').read() if os.path.isfile(fb) else ''), how
def main(argv):
    if not argv: print(__doc__); return 2
    today = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d'); cache = os.path.join(os.environ.get('ROBOTS_CACHE') or os.path.expanduser('~/robots-cache'), today); os.makedirs(cache, exist_ok=True); bad = 0
    for a in argv:
        m = re.match(r'https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,})(?::\d+)?(/[^\s]*)?$', a)
        if not m: print('REFUSED  %s  | not an address I can read: nothing is asked' % a); bad += 1; continue
        host = m.group(1).lower(); path = m.group(2) or '/'
        st, body, how = robots_for(host, cache, today); code = st.split()[0] if st.split() else '000'
        if re.fullmatch(r'/robots[^/]*\.txt', path): verdict, why = 'OPEN', 'the robots file itself may always be asked for'
        elif code == '404': verdict, why = 'OPEN', 'the host has no robots file (404)'
        elif code != '200' or '<html' in body[:600].lower() or '<!doctype' in body[:600].lower(): verdict, why = 'REFUSED', 'no judgement possible: the robots request was answered with %s%s; by my rule that is a no' % (code, ' and a page' if code == '200' else '')
        elif no_file(body): verdict, why = 'REFUSED', 'no judgement possible: the robots request was answered with 200 and a text that is no robots file; by my rule that is a no'
        else: verdict, why = judge(body, path)
        bad += verdict != 'OPEN'; print('%-8s %s  | %s (%s; robots file: %s)' % (verdict, a, why, today, how))
    print('RESULT: %d of %d address(es) OPEN%s' % (len(argv) - bad, len(argv), '' if not bad else '; DO NOT ASK the refused ones')); return 1 if bad else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
