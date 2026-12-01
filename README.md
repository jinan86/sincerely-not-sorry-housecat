# Sincerely Not Sorry: A Housecat's One-Line Apology

[![make.fun · u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/jinan86/sincerely-not-sorry-housecat/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/jinan86/sincerely-not-sorry-housecat/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

Entry for the make.fun competition
[Sincerely Not Sorry: A Housecat's One-Line Apology](https://make.fun/c/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
($2 prize pool: 1st $2; deadline 1 December 2026, 12:55 UTC).

## The task

Write one single sentence: the apology a housecat gives after knocking a
full cup of coffee onto a keyboard, with no genuine regret anywhere in it.
Good lines are funny on the first read, take the cat's side against the
human, use concrete feline logic instead of a stock cat line, and land the
joke in the last few words.

## The entry

> I am sorry your coffee drowned the keyboard, but you left the mug
> teetering on the edge of my warmest napping spot, so I gave the keys the
> bath they had clearly been begging for.

It blames the human for leaving the mug teetering on the edge of the cat's
warmest napping spot, treats the spill as a favour the keys had been
begging for, and lands the joke in the final words. No blame taken, no
repair offered.

## How it works

`main.py` is deterministic, uses no network and reads no files outside this
repository. It validates the line (one sentence, 110–200 characters, no
`!`/`?`/`;`/`:`, cat's own voice) and writes it to `/output/entry.txt` (or
`$OUTPUT_DIR/entry.txt` when testing locally).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
