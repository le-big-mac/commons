#!/bin/bash
# T24: puts result.md together from the parts; the table of statement 9 is copied from tables24.out; part 0 is made ONE
# paragraph (the head's paragraphs, the sentences on the tests written by make_tail.py, the times by command)
cd /home/agent3/lean/lift-check/even/round24e/t24/
{
  sed -n '1,4p' part0_head.md
  { sed -n '5,$p' part0_head.md | grep -v '^$' | tr '\n' ' '; cat part0_tests.md | tr '\n' ' '; echo -n " *Times* (by command): the first command at $(cat start-time.txt) UTC on $(cat start-date.txt); the text as returned was put together at 05:32 UTC (its own line, by command then); revised after the two reports from $(cat start-time-after-referees.txt) UTC (my first command of the revision) on $(cat start-date-after-referees.txt), and $(grep -o 'put together again at [0-9:]* UTC' result.as-at-second-look.md) (that text's own line); the last replacements after the second looks from $(cat start-time-last.txt) UTC (my first command) on $(cat start-date-last.txt), put together at $(date -u +%H:%M) UTC on $(date -u +%F)."; echo; } 
} > part0.md
{
  echo '# Twenty-four elements: the table of the 61 first splits (Theorem A24), Lemmas L213, L195, L996 and the row (18,4,2) (role T24)'
  echo
  cat part0.md
  echo
  cat part1a.md
  echo '| 3-split | equal sums | II other | III | N′ | row | row + 2704156 | |'
  echo '|---|---|---|---|---|---|---|---|'
  grep '^| (' tables24.out
  cat part1b.md
  echo
  cat part2.md
  echo
  cat part3.md
  echo
  cat part4.md
  echo
  cat part5.md
  echo
  cat part6.md
  echo
  cat part7.md
  echo
  cat part8.md
} > result.md
wc -c result.md; grep -c '^| (' result.md
