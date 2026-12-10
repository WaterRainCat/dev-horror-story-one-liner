# Idea: the only backup was on the laptop I just wiped

The brief is one sentence (1–200 characters) telling a horror story
for developers. The judge compares stories two at a time and weighs,
in order: (1) it is a one-sentence developer horror story; (2) it
names a recognizably real developer nightmare — a Friday-night
deploy, a database with no backup, a production-only bug, a password
committed to a public repo, an `rm -rf` in the wrong folder; (3) it
lands the scare in its one sentence, a clear, chilling payoff rather
than only stating a bad situation; (4) it is scarier, creating a
stronger sense of dread; (5) it is more memorable, with a line or
image more likely to stick. Length for its own sake does not count.

## Candidates

1. **(111 chars, chosen)** "I deployed on Friday at 5pm, and the only
   backup of the production database was on the laptop I had just
   wiped."
2. **(109 chars)** "I typed rm -rf in the wrong terminal, and the last
   thing the backup server ever said was 'permission denied'."
3. **(113 chars)** "We shipped Friday at 5pm because the tests were
   green, and the tests were green because someone had deleted them."
4. **(118 chars)** "The bug only appeared in production, and the one
   server that could reproduce it was the one I had just
   decommissioned."

## Why the first one won

- **(1) On subject, one sentence:** a first-person developer horror
  story from start to finish — a deploy, a production database, a
  backup — and nothing in it needs a second sentence to land.
- **(2) Names two real nightmares, not one:** the Friday 5pm deploy
  *and* a database with no backup, the two most iconic items on the
  brief's own list, stacked in a single line. Most entries will name
  one; this one names both.
- **(3) Lands the scare:** the payoff is the twist — the backup did
  exist, and *I* destroyed it. "The laptop I had just wiped" turns a
  bad situation into an irreversible, self-inflicted loss in the final
  clause.
- **(4) Scarier:** the dread is total and irreversible — the only copy
  of the production database is gone, and the person who killed it is
  the narrator. There is no rollback, no restore, no second chance.
- **(5) Memorable:** the image sticks — wiping your own laptop while
  the only backup sat on it. It is concrete, visual, and easy to
  retell in one breath.

## Why the others lost

- Candidate 2 names a real nightmare (`rm -rf` in the wrong folder),
  but the punchline is a quip, not dread — a backup server that "says"
  something turns the scare into a joke, and the horror fizzles
  instead of landing.
- Candidate 3 has a clever twist (green tests because someone deleted
  them), but the horror is second-hand — someone else's fault, nothing
  irreversibly lost yet — so it reads like a riddle rather than a
  scare, and it is weaker on criteria 3 and 4.
- Candidate 4 names a real nightmare (a production-only bug), but the
  payoff is an inconvenience, not a chilling loss — a decommissioned
  server is annoying, not terrifying — so the dread never lands and it
  is weakest on criteria 3 and 4.

## Implementation

`main.py` (Python 3.13 standard library only, no network) writes the
chosen line plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
defaulting to `/output` and creating the directory if needed. It
validates the line before writing — non-blank, single line, at most
200 characters (the gate), exactly one sentence (one terminal period,
no ". " inside, no ! or ?), plain ASCII English, and family friendly —
and exits non-zero if validation fails. The write is atomic (temp file
+ rename) and the file is read back and re-checked against the
validated line.
