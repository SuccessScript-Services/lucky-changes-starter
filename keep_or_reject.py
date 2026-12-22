"""Orange script block "Keep or reject".

Adds a decision to every change. If the data has a column called expected_gain,
the 50 highest in each round are kept. Otherwise the current rule is used:
keep every change with a positive quick gain.
"""
import numpy as np
from Orange.data import Domain, DiscreteVariable

PICK = 50
data = next((d for d in in_datas if "expected_gain" in d.domain), in_datas[0] if in_datas else None)
if data is not None:
    rounds = np.array([str(r["round"]) for r in data])
    if "expected_gain" in data.domain:
        score = np.asarray(data.get_column("expected_gain"), dtype=float)
        keep = np.zeros(len(data))
        for name in set(rounds):
            here = np.flatnonzero(rounds == name)
            keep[here[np.argsort(-score[here], kind="stable")[:PICK]]] = 1
    else:
        keep = (np.asarray(data.get_column("quick_gain"), dtype=float) > 0).astype(float)
    decision = DiscreteVariable("decision", values=("reject", "keep"))
    old = data.domain
    out_data = data.transform(Domain(old.attributes, old.class_vars, old.metas + (decision,)))
    with out_data.unlocked(out_data.metas):
        out_data.metas[:, -1] = keep
