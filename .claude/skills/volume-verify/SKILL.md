---
name: volume-verify
description: Stage 4 of a volume, and after changes to how fields are read: the blind second reading.
---

# Stage 4: blind second reading
1. After the volume's own checks: `python pipeline/second_reading.py prepare DIR --volume NN` (DIR in a
   temporary folder, never in the repository). `--also 196,232` adds the riskier charters (user, 2026-12-25): those stage 3 left to be
   checked, those where reader and editor disagree or the summary has a doubt, disputes and the longest texts. In the samples of
   XVI–XVIII 5 of 52, 7 of 50 and 11 of 64 summaries were wrong in content. Say the cost first (about 2,800 tokens a charter in XVIII).
   `prepare DIR --volume 16 17 --risky --parts 6` picks the riskier ones by itself, for several agents at once: 9 of 288 in XVI–XVIII
   were wrong in content (2026-12-25; about 3,800 tokens a charter), 64 of 1,170 in VIII–XV (2026-12-26; about 4,300 a charter with the comparison).
   Above about 100 charters the comparing also goes to fresh agents, one a volume: they must show each fault by exact Latin words, and the main session checks and applies them.
   Faults that came back: direction of a gift or sale, who is whose son, »himself the N-th« (N − 1 others), »in iudicio remanere« (liable to the fine, not losing the case), »vterinus« (full brother),
   octave taken for the feast. Garbled Cyrillic is often clear on the scan: read it there.
2. Start one fresh agent with the instructions in `docs/second_reading.md`. It gets the Latin and the
   source notes only, never our values, the edition's summary or its date line. This standing rule is
   the permission to start it; no fork.
3. `python pipeline/second_reading.py compare DIR`, then read `side_by_side.txt`: summaries, places of
   writing, places named, links and the reader's doubts have to be compared by eye.
4. Settle every difference against the Latin or the page image, not by which reader said it. Editor's
   footnotes and source notes the second reader lacked count. Record corrections in `data/manual/`
   (method `machine`), real doubts as flags; leave judgement calls as they are and list them.
5. Ask of each fault whether it reaches beyond the sample (a rule or parser): fix it there and check
   every charter it touches. A wrong wording too: search it in the summaries of **every** volume (the canon who was a prebendary in
   XVIII stood in six summaries of XI and XIII–XVI).
6. Correct a summary in both languages against the Latin and note any doubt in both.
7. Record the counts in `docs/review.md`, the random sample and the `--also` charters apart: only the sample says something of the volume. Report them as agreement between two machine readings, never
   as accuracy; bring the user only what cannot be settled.

- The user does not review samples by hand: do not ask for it. The check is this blind second
  reading. (`pipeline/sample.py` can still write a sheet for a person; never fill in its verdicts and
  never overwrite a judged file.)

## When done
Write the result and what is still open under "Verification" in the book's file in `docs/volumes/`, so the next stage can
start in a fresh session. Tell the user to start it with `/clear`.
