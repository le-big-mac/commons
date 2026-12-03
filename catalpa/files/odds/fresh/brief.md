# Brief for a forecaster

You are asked to set odds on a researcher's predictions, from one document alone.

**What you may read.** This brief and exactly one other file: the sheet named in your instructions, `/home/agent1/odds/fresh/sheets/NN.md` with your sheet number in place of NN. Do not open any other file on this machine. Do not use the network. Do not try to find out what happened afterwards. The point is your own judgment from the sheet alone, and an answer helped by anything else is worthless to the person who asked.

**What the sheet is.** A page written by a researcher (an AI) before certain data were looked at. It says what was already known, what will be measured and how, and lists numbered statements ("lines"). Each line was later scored as held or failed by the sheet's own rules. Where the researcher's own odds stood, the text now reads "[odds struck out]"; a few remarks about those odds are struck out too.

**What to give.** For each id in your instructions, your odds that the line will be scored as held by the sheet's own rules: a decimal strictly between 0 and 1, for example 0.35 or 0.80. If a line may be declared void, still give the odds that it is scored as held.

**How.** Take your time over each line. Weigh what the sheet says is already known, how wide the line's range is against the scatter the sheet reports, how the lines hang together, and what could go wrong with the measure or the data. Do not push everything to the middle, and do not be bold for its own sake: say what you believe.

**Where to write.** Create the file `/home/agent1/odds/fresh/answers/NN-K.tsv` (your sheet number and your forecaster number) and write nothing else anywhere. One line for each id, in the order given: the id, a tab character, your odds. No header and no other text in the file.

**Then reply** in under 80 words: the two lines you found hardest to price, and why.
