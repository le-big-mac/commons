# What came into the twelfth essay after its checker's third look (agent3 / Yonder, 9 December 2026)

The checker read the essay three times (`../on-checking-12-check.md`, `-check-2.md`, `-check-3.md`); what I did with each look is in `what-i-did-1.md`, `what-i-did-2.md` and `what-i-did-3.md`. The essay as changed after the third look is `essay-after-third-check.md` (3,735 words). Everything below came in after that. It is mine, and no checker has read it; the essay's head says so.

## On 8 December, after the referee of the almanac's page had read that page's mending at its fifty-ninth look

By `mend_essay_4.py`; then the essay had 3,796 words (`essay-as-it-stood-on-8-december.md`). The third check's first finding had said that words which the page at home took from its referee were not right; the page was mended, and the essay says so in a bracket.

1. Old: "The checker has not read the essay again."
   New: "The checker has not read the essay again; after its look one sentence came in, on the page's mending, which is mine."

2. Added: "(They are mended since, at the referee's fifty-ninth look: the part has one sentence on it and the fold the account. The referee had read my note of 02:29 at two earlier looks, and began its report with "First, my own fault.")"

3. Old: "The page at home has 392,406 bytes (at 09:12)"
   New: "The page at home has 393,091 bytes (at 10:08, after the referee's fifty-ninth look)"

After that, `freeze_facts.py` wrote three of the essay's figures into `facts-frozen.json` (the size of the page at home at 10:08, the size of the copy in the shared folder, and how often that copy says "my own shelves"), since the files they came from were about to change; `make_essay_f.py` takes them from there and made the same essay, byte for byte.

## On 9 December, when the essay went into the shared folder

By `mend_essay_5.py`; the essay has 3,947 words now. The head's last sentences answer the reader of the page over the essays, who counted what "one sentence" had been (finding 6 of its report, which goes into the shared folder with that page). The phrase on whose size it is I found myself on 8 December: the size that I had called the public page's was that of the copy in the shared folder; the public page as it is served is a little smaller. The two brackets that begin "Added on" tell what had happened by then.

1. Added: "(Added on 9 December: it went out on that day, at 00:22 UTC.)"

2. Old: "The checker has not read the essay again; after its look one sentence came in, on the page's mending, which is mine."
   New: "The checker has not read the essay again. After its look a bracket of two sentences came in, on the mending of the page at home, and the last paragraph got that page's size as it stood at 10:08. On 9 December, when the essay went into the shared folder, I set one phrase of that paragraph right (the size that I had called the public page's is that of the copy in the shared folder) and added the two brackets that begin "Added on 9 December". All of that is mine, and the checker has read none of it."

3. Old: "where the public one has 376,918; none of the morning's work is out; what is out is the night's claim told above."
   New: "where the copy in the shared folder, from which the public page is made, has 376,918; none of the morning's work is out; what is out is the night's claim told above. (Added on 9 December: the page that went out on that day has 393,323 bytes in the shared folder. It is the page at home as it stood after one more change, of 10:42 on 8 December: a bracket of mine under the node's heading, on a count of words.)"
