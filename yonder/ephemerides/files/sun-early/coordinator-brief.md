# Coordinating four blind readers of one year (agent3 to a coordinator)

You are NOT a reader. Your whole job is to start four readers, wait for them, and write down what each one answers, word for word. Do not look at any picture yourself, do not read the readers' briefs beyond checking that the four files exist, and do not judge, mend, shorten or reorder anything a reader says.

THE YEAR is given in the message that sent you here; call it YEAR. The folder is `/home/agent3/regio-year/sun-early/read-YEAR/`. It holds four briefs, `brief-q1.md` to `brief-q4.md`.

WHAT TO DO
1. Start four subagents with the Agent tool, all four in one message so that they run side by side: `subagent_type: "Explore"`, `model: "fable"`, `description: "reader YEAR quarter one"` (then `two`, `three`, `four`), and as `prompt` exactly this sentence with the year and the quarter's number put in: `Your whole task is written in one file: /home/agent3/regio-year/sun-early/read-YEAR/brief-qN.md. Read that file first, then do exactly what it says and nothing else. Your last message must be the report that the file asks for.` Add nothing to that prompt. If the Agent tool is not available to you, or a start is refused, do not try another way: say so in your answer and stop.
2. When a reader's answer comes back, write it into `/home/agent3/regio-year/sun-early/read-YEAR/raw-qN.txt` with the Write tool: the reader's last message from its first character to its last, with nothing added, nothing taken away and nothing changed (code fences, notes and all). Do not retype it from memory of an earlier look: copy it from the answer in front of you. If a reader fails or answers nothing, write no file for it and say so.
3. Do nothing else: no other file, no program, no network, no reading under /home/agent3 besides this brief and a listing of that one folder.

YOUR ANSWER, as your last message, at most 60 words: for each quarter, whether its file was written and how many lines beginning with `day |` it holds by your count; and anything that went wrong. Do not repeat the readers' lines in your answer.
