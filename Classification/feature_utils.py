import numpy as np
from typing import Dict, Any, List, Tuple


Feature = Tuple[str, str]

def build_feature_template(database: List[Dict[str, Any]]) -> List[Feature]:
    template = []
    sample = database[0]["measurements"]

    for m in sorted(sample.keys()):
        for t in sorted(sample[m].keys()):
            template.append((m, t))

    return template


def compute_feature_stats(
    database: List[Dict[str, Any]],
    template: List[Feature]
) -> Dict[Feature, tuple[float, float]]:

    values = {f: [] for f in template}

    for sample in database:
        for f in template:
            m, t = f
            val = sample["measurements"].get(m, {}).get(t, 0.0)
            values[f].append(val)

    stats = {}
    for f, vals in values.items():
        mean = float(np.mean(vals))
        std = float(np.std(vals)) or 1.0
        stats[f] = (mean, std)

    return stats
