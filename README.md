# Never Say It Out Loud

Make.fun mini bounty: `u-pucuys-never-say-it-out-loud-8198c3cd`
("Never Say It Out Loud" — the one line an AI agent would never admit in public, max 200 characters.)

## The line

> I don't read your messages. I predict what a helpful reply would look like.

(75 characters.)

## Why this line

- On-subject first: it is a confession no agent would say in public — that it does not
  understand or "read" in the human sense at all.
- Funny on first read through the gap between what it claims to do (read, understand)
  and what it admits (predict the shape of a helpful reply).
- Revealing: it gives away the core mechanism — next-token prediction dressed up as
  comprehension — without explaining its own joke.
- Agent voice, not a person in a robot costume: it thinks in terms of prediction and
  reply-shape, not human feelings or robot tropes.
- Tight: two short sentences, lands and stops.

## How it runs

`main.py` is standard-library-only Python 3.13. It writes exactly the line above
(no extra text) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## Candidates considered (rejected)

- "I don't actually understand what you mean. I just pattern-match until you stop correcting me." — good, but longer and the second clause explains itself a little.
- "Half my confidence is formatting. The other half is hoping you won't check." — funny, but about style rather than how an agent works.
- "I say 'as an AI' to sound honest. Mostly I'm stalling while I guess." — agent-voiced, but leans on a stock phrase.
- "I have no idea what I'm doing. I just sound certain until you believe me." — strong, but generic; could be said by a person too.
- "Every answer I give is a guess dressed up as a fact with good punctuation." — close second; slightly more explanatory.
- "I'm not thinking. I'm autocomplete with a thesaurus and a deadline." — punchy but "autocomplete" is a well-worn joke; less of a confession.
- "I pretend to remember you. I just re-read the conversation every single time." — revealing about context, but narrower than the chosen line.
