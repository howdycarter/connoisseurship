"""Run the grader once for a composite action and expose its results to later steps."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


GRADER = Path(__file__).with_name("grade.py")


def main():
    minimum = os.environ["MIN_SCORE"]
    if not re.fullmatch(r"(?:[0-9]{1,2}|100)", minimum):
        sys.stderr.write("min-score must be an integer from 0 to 100.\n")
        return 2

    # A fresh directory keeps retries and multiple invocations in one job independent.
    bundle = Path(tempfile.mkdtemp(prefix="connoisseurship-", dir=os.environ["RUNNER_TEMP"]))
    result = subprocess.run([
        sys.executable, str(GRADER), "--bundle", str(bundle),
        "--profile=" + os.environ["PROFILE"], "--min-score", "0", "--", os.environ["TARGET"],
    ])
    if result.returncode:
        return result.returncode

    report = json.loads((bundle / "connoisseurship-report.json").read_text(encoding="utf-8"))
    score = report["score"]
    grade = report["grade"]
    passed = score >= int(minimum)
    message = f"{grade} ({score}/100)"
    if int(minimum):
        message += f" {'meets' if passed else 'falls below'} the minimum of {minimum}."
    else:
        message += " · Advisory only."

    markdown = (bundle / "connoisseurship-report.md").read_text(encoding="utf-8")
    if len(markdown.encode("utf-8")) > 900_000:
        markdown = (
            f"{report['files_graded']} files, {report['flags_total']} flags. "
            "The full report exceeds the job summary budget. "
            "Use the report-dir output in this job to read the bundle."
        )
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
        summary.write(f"**Connoisseurship {message}**\n\n{markdown}\n")
    outputs = {
        "score": score,
        "grade": grade,
        "passed": str(passed).lower(),
        "report-dir": bundle,
        "files": report["files_graded"],
        "flags": report["flags_total"],
    }
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        for key, value in outputs.items():
            output.write(f"{key}={value}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
