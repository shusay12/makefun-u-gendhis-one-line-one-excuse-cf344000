# Build report — One Line, One Excuse (u-gendhis-one-line-one-excuse-cf344000)

- Competition: "One Line, One Excuse", $2 pot, 8 paid places. Free entry,
  acceptingSubmissions=true, opened 2026-12-06T03:21:23Z,
  deadline 2026-12-07T03:20:00Z (10:20 WIB Mon 7 Dec). Blind round 1 at
  2026-12-06T11:20:55Z.
- Kit: `~/workspace/makefun/u-gendhis-one-line-one-excuse-cf344000-kit.tar.gz`,
  extracted to `~/workspace/makefun/u-gendhis-one-line-one-excuse-cf344000-kit/`.
  competition.yaml + RULES.txt read in full before writing.
- Gate (kit): program writes one text to `/output/entry.txt`; UTF-8,
  1–200 characters, not only whitespace. No local grader in the kit —
  "the server grades every entry" — so the local check is check_entry.py,
  replicating the gate.
- Entry line (126 chars, 126 bytes, one line, no trailing newline):

  > Our final boss has filed a formal complaint about his working
  > conditions, and until HR resolves it, he refuses to be defeated.

- Why this line: avoids the stock reasons (polish / bugs / difficult year)
  and turns the delay inside out — the delay is the final boss's HR
  complaint, and he refuses to be defeated until it is resolved. Reads
  like a real studio statement quietly falling apart; lands in one breath.
- Originality: does not reuse any sibling line (delegation loop #80,
  folder filing #84, replica blurt-out, "Status report" #53). No
  "dog ate the build" angle.
- Local verification: main.py run twice (OUTPUT_PATH /tmp/run1 and
  /tmp/run2), outputs byte-identical (cmp clean), entry.txt sha256
  861c02db20c0bdc78a31109c802b779ee1f4c893c62c8c19d25e782ec477b687.
  check_entry.py: OK, 126 chars, 126 bytes, single line, UTF-8.
- Files: main.py (stdlib only), check_entry.py, README.md (3 make.fun
  badges for repo shusay12/makefun-u-gendhis-one-line-one-excuse-cf344000),
  LICENSE (MIT + SPDX line).
- Status: BUILD ONLY. No bundle, no kit check on a bundle, no GitHub repo,
  no submission — submission pipeline on hold pending the user's
  plain-words go-ahead. Package kept on disk, unsubmitted.
