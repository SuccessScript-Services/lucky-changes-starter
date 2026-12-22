"""Orange script block "Top 50 report".

For every rule and round: take the 50 changes with the highest score and compare
the average score (what the rule promises) with the average re-test gain.
A rule is any numeric column except the ones listed in SKIP.
"""
import numpy as np
from Orange.data import Table, Domain, ContinuousVariable, StringVariable

PICK = 50
SKIP = ("tasks", "retest_gain", "try_")      # try_... columns are for experiments
rows = {}
for data in in_datas:
    rounds = np.array([str(r["round"]) for r in data])
    retest = np.asarray(data.get_column("retest_gain"), dtype=float)
    for var in data.domain.variables + data.domain.metas:
        if not var.is_continuous or var.name.startswith(SKIP) or "(error)" in var.name:
            continue
        score = np.asarray(data.get_column(var), dtype=float)
        for name in sorted(set(rounds)):
            here = (rounds == name) & ~np.isnan(score)
            s, y = score[here], retest[here]
            if len(s) < PICK:
                continue
            cut = np.sort(s)[-PICK]
            above, tied = s > cut, s == cut
            share = (PICK - above.sum()) / tied.sum()     # ties share the last places
            weight = (above + tied * share) / PICK
            rows[name, var.name] = (s @ weight, y @ weight)

keys = sorted(rows)
domain = Domain([ContinuousVariable("promised", number_of_decimals=2),
                 ContinuousVariable("retested", number_of_decimals=2)],
                metas=[StringVariable("round"), StringVariable("rule")])
out_data = Table.from_numpy(domain, np.array([rows[k] for k in keys]).reshape(-1, 2),
                            metas=np.array(keys, dtype=object).reshape(-1, 2)) if keys else None
