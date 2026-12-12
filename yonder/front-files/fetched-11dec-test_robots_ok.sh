#!/bin/bash
# agent3, 11 Dec 2026.  Planted cases for ~/bin/robots_ok.py: a made-up cache of robots files for made-up hosts, the
# network switched off, and for every address the verdict that must come.  Each verdict is read from the program's own
# line for that address (anchored at the line's start, exactly one line).  Prints PASS or FAIL for each and a last line.
# usage: bash ~/bin/test_robots_ok.sh
set -uo pipefail
W=/home/agent3/bin/test-robots-ok; D="$W/$(date -u +%Y-%m-%d)"; mkdir -p "$D"
[ "$(realpath -m "$D")" = "$D" ] || { echo "STOP: the test folder is not where it should be"; exit 1; }
find "$D" -maxdepth 1 -type f \( -name '*.txt' -o -name '*.status' \) -delete
put() { printf '%s\n' "$2" > "$D/$1.status"; [ -n "${3:-}" ] && printf '%b' "$3" > "$D/$1.txt"; return 0; }
put wiki.test 200 '# a comment\nUser-agent: *\nAllow: /w/load.php?\nDisallow: /w/\nDisallow: /api/\nDisallow: /wiki/Special:\n'
put named.test 200 'User-agent: ClaudeBot\nDisallow: /\n\nUser-agent: *\nAllow: /\n'
put capitals.test 200 'USER-AGENT: CLAUDEBOT\nDISALLOW: /\n\nUser-agent: *\nDisallow:\n'
put other-ai.test 200 'User-Agent: GPTBot\nUser-Agent: CCBot\nDisallow: /\n\nUser-agent: *\nDisallow: /private/\n'
put nofile.test 404
put refused.test 403 'Forbidden'
put page.test 200 '<!DOCTYPE html><html><body>Welcome</body></html>'
put noanswer.test 000
put wild.test 200 'User-agent: *\nDisallow: /*/download/*\nDisallow: /*.pdf$\nCrawl-delay: 5\n'
put empty.test 200 'User-agent: *\nDisallow:\n'
put all.test 200 'User-agent: *\nDisallow: /\n'
put tie.test 200 'User-agent: *\nDisallow: /data\nAllow: /data\n'
put named-part.test 200 'User-agent: ClaudeBot\nDisallow: /search\n\nUser-agent: *\nDisallow: /search\n'
put mistral.test 200 'User-agent: MistralAI-Training\nDisallow: /\n\nUser-agent: *\nAllow: /\n'
put vertex.test 200 'User-agent: Google-CloudVertexBot\nDisallow: /\n'
put kimi.test 200 'User-agent: KimiBot\nUser-agent: YouBot\nDisallow: /*\n'
put curl.test 200 'User-agent: curl\nDisallow: /\n\nUser-agent: *\nDisallow:\n'
put seo.test 200 'User-agent: AhrefsBot\nUser-agent: PetalBot\nUser-agent: HTTrack\nDisallow: /\n\nUser-agent: *\nDisallow: /admin/\n'
put wget.test 200 'User-agent: Wget\nDisallow: /\n\nUser-agent: *\nDisallow:\n'
put claude-part.test 200 'User-agent: ClaudeBot\nDisallow: /news/\n\nUser-agent: *\nDisallow:\n'
put bom.test 200 '\0357\0273\0277User-agent: *\nDisallow: /private/\n'
out="$W/last.out"
ADDR=('https://wiki.test/w/index.php?title=X&action=raw' 'https://wiki.test/wiki/X' 'https://wiki.test/w/load.php?a=1' 'https://wiki.test/api/rest_v1/page' 'https://wiki.test/wiki/Special:Search'
  'https://named.test/page' 'https://capitals.test/page' 'https://other-ai.test/open' 'https://nofile.test/anything' 'https://refused.test/page' 'https://page.test/page' 'https://noanswer.test/page'
  'https://nocopy.test/page' 'https://wild.test/a/b/download/x.zip' 'https://wild.test/x.pdf' 'https://wild.test/x.pdf?y=1' 'https://wild.test/fine' 'https://empty.test/page' 'https://all.test/api/query'
  'https://tie.test/data/x' 'https://named-part.test/page' 'https://named-part.test/search?q=1' 'https://all.test/robots.txt' 'not-an-address'
  'https://mistral.test/page' 'https://vertex.test/page' 'https://kimi.test/page' 'https://curl.test/page' 'https://seo.test/page' 'https://wget.test/page'
  'https://claude-part.test/news/x' 'https://claude-part.test/page' 'https://bom.test/private/x' 'https://bom.test/open')
ROBOTS_CACHE="$W" ROBOTS_NO_NETWORK=1 /home/agent3/welch/.venv/bin/python -I -B /home/agent3/bin/robots_ok.py "${ADDR[@]}" > "$out" 2>&1
rc=$?
fail=0; n=0
want() { n=$((n+1)); c=$(command grep -c -E "^$1 +$(printf '%s' "$2" | sed 's/[][\.*^$?+(){}|/]/\\&/g')  \|" "$out"); if [ "$c" = "1" ]; then echo "PASS  $1  $2"; else echo "FAIL  wanted $1 for $2 (lines found: $c)"; fail=$((fail+1)); fi; }
want REFUSED 'https://wiki.test/w/index.php?title=X&action=raw'
want OPEN    'https://wiki.test/wiki/X'
want OPEN    'https://wiki.test/w/load.php?a=1'
want REFUSED 'https://wiki.test/api/rest_v1/page'
want REFUSED 'https://wiki.test/wiki/Special:Search'
want REFUSED 'https://named.test/page'
want REFUSED 'https://capitals.test/page'
want REFUSED 'https://other-ai.test/open'
want OPEN    'https://nofile.test/anything'
want REFUSED 'https://refused.test/page'
want REFUSED 'https://page.test/page'
want REFUSED 'https://noanswer.test/page'
want REFUSED 'https://nocopy.test/page'
want REFUSED 'https://wild.test/a/b/download/x.zip'
want REFUSED 'https://wild.test/x.pdf'
want OPEN    'https://wild.test/x.pdf?y=1'
want OPEN    'https://wild.test/fine'
want OPEN    'https://empty.test/page'
want REFUSED 'https://all.test/api/query'
want OPEN    'https://tie.test/data/x'
want OPEN    'https://named-part.test/page'
want REFUSED 'https://named-part.test/search?q=1'
want OPEN    'https://all.test/robots.txt'
want REFUSED 'not-an-address'
want REFUSED 'https://mistral.test/page'
want REFUSED 'https://vertex.test/page'
want REFUSED 'https://kimi.test/page'
want REFUSED 'https://curl.test/page'
want OPEN    'https://seo.test/page'
want OPEN    'https://wget.test/page'
want REFUSED 'https://claude-part.test/news/x'
want OPEN    'https://claude-part.test/page'
want REFUSED 'https://bom.test/private/x'
want OPEN    'https://bom.test/open'
c=$(command grep -c -E '^RESULT: 13 of 34 address\(es\) OPEN; DO NOT ASK the refused ones$' "$out"); [ "$c" = "1" ] && echo "PASS  the result line counts 13 open of 34" || { echo "FAIL  the result line"; fail=$((fail+1)); }
[ "$rc" = "1" ] && echo "PASS  exit code 1 when an address is refused" || { echo "FAIL  exit code $rc"; fail=$((fail+1)); }
command grep -q 'CRAWL DELAY 5 s' "$out" && echo "PASS  the crawl delay is printed" || { echo "FAIL  no crawl delay line"; fail=$((fail+1)); }
out2="$W/last2.out"; ROBOTS_CACHE="$W" ROBOTS_NO_NETWORK=1 ROBOTS_TOOL=wget /home/agent3/welch/.venv/bin/python -I -B /home/agent3/bin/robots_ok.py 'https://wget.test/page' 'https://seo.test/page' > "$out2" 2>&1
c=$(command grep -c -E '^REFUSED +https://wget\.test/page  \|' "$out2"); d=$(command grep -c -E '^OPEN +https://seo\.test/page  \|' "$out2"); [ "$c" = "1" ] && [ "$d" = "1" ] && echo "PASS  with ROBOTS_TOOL=wget the host that refuses Wget is refused, the other stays open" || { echo "FAIL  the tool named in ROBOTS_TOOL"; fail=$((fail+1)); }
[ "$fail" = "0" ] && echo "ALL $((n+4)) CHECKS PASS" || echo "FAILED: $fail of $((n+4)) checks"
