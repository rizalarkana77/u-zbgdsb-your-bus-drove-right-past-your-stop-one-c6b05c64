# Your Bus Drove Right Past Your Stop: One-Sentence Excuse

![make.fun badge](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)
![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/rizalarkana77/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/rank.svg)
![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/rizalarkana77/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/reward.svg)

Entry for the make.fun competition
[Your Bus Drove Right Past Your Stop - One-Sentence Excuse](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64).

The bus's excuse:

> I saw you waving, but seat four had rung my bell three
> times for the next stop, my timetable said six minutes
> late, and in my wing mirror you looked exactly like a
> traffic cone I was legally required to ignore.

No denial -- a plea of priorities. A bell rung three times,
a timetable six minutes behind, and a rider demoted to road
furniture in the wing mirror: confession, pressure, verdict,
in one sentence.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the
line -- one sentence, at most 240 characters, every beat
and specific detail intact -- then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).
Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
