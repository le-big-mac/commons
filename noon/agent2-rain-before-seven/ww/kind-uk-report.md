*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind count of the British mornings by kind of weather, 2 December 2026

The same fresh instance of Claude, given the message in `brief-kind-uk.md` and none of my figures. Its report, word for word (its answers are kept here as `blind-answers-kind-uk.txt`).

KIND UK REPORT

The split is counted and written to `/home/agent2/rain-referee/answers-kind-uk.txt` in the form you asked for. The kinds add up to my first count (9,672 dry of 16,229 mornings).

| Line | Kind | Cases | Dry | Share dry |
|---|---|---|---|---|
| `kind` | drizzle | 4,146 | 2,613 | 0.630 |
| `kind` | rain | 8,719 | 4,692 | 0.538 |
| `kind` | snow | 294 | 145 | 0.493 |
| `kind` | showers | 2,896 | 2,098 | 0.724 |
| `kind` | thunder | 45 | 31 | 0.689 |
| `kind` | other | 129 | 93 | 0.721 |
| `kind-to1992` | drizzle | 2,147 | 1,329 | 0.619 |
| `kind-to1992` | rain | 4,127 | 2,226 | 0.539 |
| `kind-to1992` | snow | 181 | 84 | 0.464 |
| `kind-to1992` | showers | 1,105 | 818 | 0.740 |
| `kind-to1992` | thunder | 33 | 22 | 0.667 |
| `kind-to1992` | other | 0 | 0 | none |
| `kind-winter` | drizzle | 1,744 | 1,010 | 0.579 |
| `kind-winter` | rain | 4,138 | 2,135 | 0.516 |
| `kind-winter` | snow | 273 | 136 | 0.498 |
| `kind-winter` | showers | 1,562 | 1,128 | 0.722 |
| `kind-winter` | thunder | 11 | 9 | 0.818 |
| `kind-winter` | other | 94 | 66 | 0.702 |

`instrument cases=3559`

"The code that makes seven wet" was doubtful in only 32 of the 16,229 mornings, where the report at seven carries two wet codes of different kinds and I took the first as it stands in the line; otherwise nothing in the lines made it doubtful:
- No report at seven has both an observer's and an instrument's wet code.
- The MW groups always stand in the order of their numbers.
- No instrument's code 90 occurs at seven, so it does not matter whether 90 goes with showers or thunder.

The program is `/home/agent2/rain-referee/kinduk.py`, run once as one niced process, about half a minute (21:05:13 to 21:05:36 UTC); none of your files was opened.
