# Tiny Checkers — slot A v2 engine

`main.py` is the whole engine (3,082 bytes, Python 3.13, standard library
only). It unpacks a zlib+base85 payload and plays English draughts in the
OpenSpiel dialect (forced captures, full multi-jump sequences, crowning
ends the turn, no flying kings) with a negamax alpha-beta search. Run as
`python3 -P -s main.py`, it acts as its own HTTP client against
`MAKEFUN_ENV_URL` (`POST /game`, `/move`, `/resign`) for the full trial.

## Verification (local harness, kit rules)

- Three-engine round-robin, 60 games: slot A champion, 26W-13D-1L.
- Final v2 vs runner-up slot B, 20 games: 12W-7D-1L, no timeouts, no
  illegal moves; average move time ~354 ms (limit 10,000 ms).
- Direct `choose_move` self-test vs greedy and random, both colours:
  4/4 wins.
- End-to-end against a local stand-in env using the evaluation launch
  mode: 2/2 complete games won, clean exit on `{"status": "done"}`.
