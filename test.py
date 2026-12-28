from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["profile"][0]["deflection_mm"] == 0
assert run(1,1000,[[1,3]],2)["profile"][-1]["deflection_mm"] == 1
print("Checks passed")
