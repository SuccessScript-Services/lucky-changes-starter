# Keep-or-reject workflow for a self-improving coding agent (Orange)

A coding agent improves itself in rounds. In each round it tries 500 changes to its own code,
gives each one a quick test, and keeps every change that scores higher than before.
All changes were later tested again on 2,000 tasks. The kept changes gained much less there
than the quick tests promised.

## Contents

- `Self-changes.ows`: the Orange workflow (File > Open in Orange 3.41).
  - `Change log`: loads `data/changes.csv`.
  - `Kept changes`: the current rule, quick gain greater than 0.
  - `Promised by round` > `Promised table`: average quick gain of the kept changes.
  - `Round 5`, `Round 6`: the two newest rounds on their own, for comparing rules in the report.
  - `Top 50 report` > `Report`: takes the 50 changes with the highest score in each round and shows
    the score (promised) next to the re-test gain (retested). Every numeric column that reaches the
    block counts as a rule, except `tasks`, `retest_gain` and columns starting with `try_`.
  - `Keep or reject` > `Save decisions`: adds the decision and writes `final output 2.csv`. The line
    `RULE = "quick_gain"` at the top of the script sets the column the decision is based on.
    `quick_gain` is the current rule. With any other column the 50 highest in each round are kept.
  - Ties at the 50th place: `Top 50 report` averages over the tied changes, `Keep or reject` keeps
    the ones with the lowest change number. The averages of the two can differ a little.
  - `Saved CSV` > `Saved CSV rows`: reads that file back. It shows "File not found" until the
    file has been saved once.
- `data/changes.csv`: 3,000 changes, 500 in each of 6 rounds.
- `top50_report.py`, `keep_or_reject.py`: the code inside the two script blocks as handed over, for reading.
- `scripts/make_deliverables.sh`: packs the starting files, the finished workflow and the CSV.

## Columns

| Column | Meaning |
|---|---|
| `change_id`, `round` | change number and the round it was tried in |
| `quick_gain` | tasks solved after the change minus before, in percentage points, in the quick test |
| `tasks` | number of tasks in that quick test (10, 20, 50, 100 or 400) |
| `retest_gain` | the same gain measured again on 2,000 tasks |

The data is synthetic, made for this project with a seeded generator.

## License

CC0 1.0, see `LICENSE`.
