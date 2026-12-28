"""Plot deflection along a cantilever under multiple point loads."""

import json
import sys
from pathlib import Path


def run(length, rigidity, loads, intervals):
    if min(length,rigidity,intervals)<=0 or any(not 0<=a<=length for a,_ in loads):
        raise ValueError("Invalid beam or load location")
    def contribution(x,a,f):
        s,t = sorted((x,a))
        return f*s*s*(3*t-s)/(6*rigidity)
    points = []
    for i in range(intervals+1):
        x = length*i/intervals
        points.append(dict(x_m=x, deflection_mm=1000*sum(
            contribution(x,a,f) for a,f in loads)))
    return dict(clamp_moment_Nm=sum(a*f for a,f in loads), profile=points)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
