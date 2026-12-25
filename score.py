from datetime import datetime
from pathlib import Path
import json


def score(drill):
    point, outage, restored = [datetime.fromisoformat(drill[k]) for k in
                               ("last_recovered_write", "outage", "service_verified")]
    if any(t.utcoffset() is None for t in (point, outage, restored)):
        raise ValueError("Use timezone-aware timestamps")
    if not point <= outage <= restored:
        raise ValueError("Invalid event order")
    result = {}
    for metric, span in [("rpo", outage-point), ("rto", restored-outage)]:
        target = drill[metric + "_target_minutes"]
        if target < 0:
            raise ValueError("Negative target")
        result[metric] = dict(seconds=span.total_seconds(), target_seconds=target * 60,
                              met=span.total_seconds() <= target * 60)
    return result


if __name__ == "__main__":
    print(json.dumps(score(json.loads(Path("drill.json").read_text())), indent=2))
