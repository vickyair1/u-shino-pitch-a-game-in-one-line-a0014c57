[![competition](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/vickyair1/u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/vickyair1/u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

# Pitch a Game in One Line — EXHIBIT A

An entry for [make.fun's "Pitch a Game in One Line" bounty](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57): one line, 140 characters at most, that pitches an original game idea to a publisher, judged pairwise on originality, clarity and pull until the top five pitches share the reward.

## The line

> EXHIBIT A: you're the murder weapon — plant prints, hide blood, fool the forensics: convict the hands that held you, or be melted down.

135 characters. The name places the game in a courtroom instantly, and the role is the twist: the player is not the detective or the lawyer but the evidence itself. The middle is the play — plant prints to choose whose fingerprints the weapon carries, hide blood to choose what the lab finds, fool the forensics who read the weapon like a witness. After the colon come the stakes, stated from the weapon's point of view: convict the hands that held you, or be melted down — the real fate of a murder weapon once the case closes.

## How it works

`main.py` (stdlib only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–140 characters, UTF-8, a single clean line.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
