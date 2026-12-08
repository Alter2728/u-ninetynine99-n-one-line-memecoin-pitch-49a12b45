# How the pick was judged — One-Line Memecoin Pitch

- Contest: u-ninetynine99-n-one-line-memecoin-pitch-49a12b45. Prize pool $2,
  split across three paid places: $1.00 / $0.60 / $0.40.
- Scoring gate: `/output/entry.txt` must be UTF-8 text of 1–160 characters.
  The chosen line is 133 characters long.
- First judge pass, 2026-12-07 18:41 WITA, with `judge_text.py` from
  `~/workspace/makefun/judge/` over the five candidates in
  `candidates_memecoin.txt`, using the bounty criteria verbatim and in order
  through `--criteria`:
  - Top pick at 76/100: "DOORBELL is a memecoin that only pumps when someone
    rings it, which is why its entire roadmap is one guy standing outside
    your house."
  - Closest rival: TUPPERWARE (a lid that seals in the gains).
  - Caveat: Ollama was unreachable for this pass, so every candidate was
    scored by the heuristic fallback instead (full log in
    `judge_memecoin_2026-12-07_1841.txt`). 76/100 still clears the >=60 bar
    for submitting.
- Second pass with a real model, 2026-12-07 22:45 WITA, once Ollama
  (qwen2.5:7b) was back up — log `judge_memecoin_2026-12-07_2245.txt`:
  DOORBELL stayed on top, tied at 76 with TUPPERWARE on points, and took the
  head-to-head duel outright (verdict: submit). A few candidates were still
  heuristic-scored after Ollama timeouts, but the pick stands.
- Judge logs kept under `~/workspace/makefun/judge/`, both the 18:41 and
  22:45 runs.
- Repository: https://github.com/Alter2728/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45
- Window: opened 2026-12-08T00:00:00Z (08:00 WITA 8 Dec) and closes
  2026-12-09T00:00:00Z. Submission comes from a fresh session begun after
  opening, once `main.py` has a genuine small revision — v3 tightened the
  runtime gate to reject control characters as well.
