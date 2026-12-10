"""Replay the Wiki's single-token quantization example with quantize-autoeval.

Usage: python replay_quantization.py <path-to-skills/quantize-autoeval>
All records use evidence_type=fixture. Performance values belong to the
upstream example and are excluded from this accuracy-only comparison.
"""

import argparse
import hashlib
import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path


CALIBRATION = [(127, 2)]
TUNING = [(0.375, 0.25)]
EVALUATION = [(3, 1), (1, 2), (0.25, 0.125), (2, 4)]


def quantized_label(token, scale):
    # The two weights (+1, -1) map exactly to signed INT8 (+127, -127).
    a, b = [max(-127, min(127, round(value / scale))) for value in token]
    return 127 * a - 127 * b > 0


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", type=Path)
    args = parser.parse_args()
    template = json.loads((args.skill_dir / "examples/pair.json").read_text())
    template["model_revision"] = "wiki-two-input-classifier@v1"
    template["thresholds"] = {"max_accuracy_loss_pp": 0}
    keys = template["holdout_ids"]
    assert len(keys) == len(EVALUATION)
    expected = [True, False, True, False]
    baseline = [a - b > 0 for a, b in EVALUATION]
    assert baseline == expected
    template["baseline"]["accuracy"]["cases"] = dict.fromkeys(keys, "correct")
    fixed_scale = max(max(map(abs, token)) for token in CALIBRATION) / 127
    for recipe, tokenwise in [("q1-static", False), ("q2-per-token", True)]:
        def predict(token):
            scale = max(map(abs, token)) / 127 if tokenwise else fixed_scale
            return quantized_label(token, scale)

        print(f"{recipe} tuning prediction: {predict(TUNING[0])}", flush=True)
        record = deepcopy(template)
        candidate = record["quantized"]
        candidate["recipe_sha256"] = digest(recipe)
        candidate["service_binding"] = "fixture-binding-" + recipe
        for kind in ("accuracy", "performance"):
            candidate[kind].update(run_id=f"{recipe}-{kind}-run",
                                   report_id=f"{recipe}-{kind}-report",
                                   artifact=f"fixture://{recipe}/{kind}")
        candidate["accuracy"]["cases"] = {
            key: "correct" if predict(token) == label else "incorrect"
            for key, token, label in zip(keys, EVALUATION, expected)
        }
        filename = Path(f"{recipe}-pair.json")
        filename.write_text(json.dumps(record, indent=2) + "\n", encoding="utf8")
        command = [sys.executable, str(args.skill_dir / "scripts/compare_pair.py"),
                   str(filename)]
        output = subprocess.check_output(command, text=True)
        comparison = json.loads(output)
        print(f"{recipe}: {comparison['quantized']['correct']}/{len(keys)}; "
              f"{comparison['accuracy_delta_pp']:+g} pp; "
              f"{comparison['threshold_status']}")


if __name__ == "__main__":
    main()
