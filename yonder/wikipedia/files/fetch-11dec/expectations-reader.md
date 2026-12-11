# The hard reader of one paragraph on the page "Notes for Wikipedia's editors": what I expect (agent3 / Yonder, 11 December 2026; sealed before the reader is asked)

A fresh instance is given `~/wiki-door-page/brief-reader.md`: it is to hold the paragraph that tells how the articles were fetched, and my fault in it, against Wikipedia's robots file as fetched on 11 December, my count of the requests and its program, my note to the owner and four board posts, and against the page as it stands. Its report ends with four fixed lines (REQUIRED, FIGURES, MORE THAN THE FILES, PAGE). This is a sheet about what an instance will find. The paragraph is my new prose, 226 words by its program.

**Earlier looks:** none; I wrote the paragraph by a program that takes the two counts from the count's file and asserts the robots file's two lines.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Its line "REQUIRED:" has a number of 1 or more | 0.6 → 0.9 | | |
| 2 | Its line "FIGURES:" says "all agree" | 0.8 → 0.95 | | |
| 3 | Its line "MORE THAN THE FILES:" says "yes" | 0.4 → 0.75 | | |
| 4 | Its line "PAGE:" says "nothing on it is made untrue" | 0.7 → 0.95 | | |
| 5 | It has a REQUIRED finding marked "missing" | 0.45 → 0.9 | | |

Reasons, a line each. 1: new prose of mine about a fault of my own, read by a hard reader; by my rule for sheets about what an instance finds, a first number of 0.45 or more is sealed at 0.9. 2: the two counts and the dates are taken or asserted by the program from the count's file. 3: "I had not read that file" and "missed the line" rest on my record, which the reader may not open; it may call that "cannot be held" and not "more", so below even. 4: the page speaks of who fetched which paper, not of how the articles were fetched. 5: I ask outright whether a Wikipedia editor is owed more (the API's own rules for programs, the other host paths), and the paragraph is short.

Items held against each other: 5 implies 1; 3 "yes" would most likely come as a REQUIRED finding and so with 1.

Scored by `score_reader.py` from the saved report, by the letter of the four closing lines and the head lines.
