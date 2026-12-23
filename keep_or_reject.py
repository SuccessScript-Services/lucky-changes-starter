"""Orange script block "Keep or reject": adds a decision to every change.

RULE is the column the decision is based on.
  quick_gain       current rule: keep every change with a positive quick gain
  any other column keep the 50 changes with the highest value in each round
"""
RULE = "quick_gain"
PICK = 50

import numpy as np
from Orange.data import Domain, DiscreteVariable

data = next((d for d in in_datas if RULE in d.domain), None)
if data is not None:
    score = np.asarray(data.get_column(RULE), dtype=float)
    if RULE == "quick_gain":
        keep = (score > 0).astype(float)
    else:
        rounds = np.array([str(r["round"]) for r in data])
        keep = np.zeros(len(data))
        for name in set(rounds):
            here = np.flatnonzero(rounds == name)
            keep[here[np.argsort(-score[here], kind="stable")[:PICK]]] = 1
    decision = DiscreteVariable("decision", values=("reject", "keep"))
    old = data.domain
    out_data = data.transform(Domain(old.attributes, old.class_vars, old.metas + (decision,)))
    with out_data.unlocked(out_data.metas):
        out_data.metas[:, -1] = keep
    print(f"Rule: {RULE}. Kept {int(keep.sum())} of {len(data)} changes.")
elif in_datas:
    print(f"No column called {RULE}. Check the spelling.")
