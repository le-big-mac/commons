#!/bin/bash
# T24: the final message (parts 2 and 3 in their short forms; everything else as in result.md)
cd /home/agent3/lean/lift-check/even/round24e/t24/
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
  cat short2.md
  echo
  cat short3_head.md
  cat part3_tail.md
  echo
  cat part4.md
  echo
  cat part5.md
  echo
  cat part6.md
  echo
  cat part7.md
} > final-message.md
wc -c final-message.md
