"""Line: one question through the whole line, graded on the number. Written like a task in the
agent-evaluation course:

    id: line-01-gemeentestraat
    stage: line
    question: Hoeveel fietsers passeren er op een gewone werkdag in 2025 tussen 7 en 19 uur in de Gemeentestraat?
    answer: 970 per working day (how you got it, for the reader)
    grading: {type: number, value: 970}          # or values: {Redingen: 1484, Sint-Maartensdal: 1392}

The harness turns the question into a request with an Answers template and runs `factory line` on it.
`tolerance` is relative here (default 0.005, as in the final), not absolute as in the course.
"""

from __future__ import annotations

import json
from pathlib import Path

from benchmark.core import Case, Grade, Stage
from factory import answers


def _right(case: Case) -> float | dict[str, float]:
    g = case.expected["grading"]
    if g.get("type", "number") != "number":
        raise ValueError(f"grading type {g.get('type')!r}: the factory grades numbers, use type: number")
    return g["values"] if "values" in g else g["value"]


def request(case: Case) -> str:
    right = _right(case)
    tpl = {"Q1": {k: 0 for k in right} if isinstance(right, dict) else 0}
    return (f"---\nnumber: 900\ntitle: \"{case.id}\"\nrequested_by: a resident\n---\n\n{case.input['question']}\n\n"
            f"## Questions\n\n- **Q1** {case.input['question']}\n\n## Answers\n\n"
            f"Write the answers in this format. Don't round the numbers.\n\n```json\n{json.dumps(tpl)}\n```\n")


class Line(Stage):
    name = "line"
    agent = "line"  # only names the run: the line uses agents/line.yaml

    def setup(self, case: Case, ws: Path) -> dict:
        (ws / "input" / "issue.md").write_text(request(case))
        return {}

    async def run(self, case: Case, run_dir: Path, agents_dir: Path | None) -> dict:
        from factory.line import run_line

        run_dir.mkdir(parents=True)
        (run_dir / "request.md").write_text(request(case))
        s = await run_line(run_dir / "request.md", agents_dir=agents_dir, run_dir=run_dir)
        st = s["stations"]
        return {"agent": "line", "agent_fingerprint": "line", "status": s["outcome"],
                "total_cost_usd": s["total_cost_usd"], "num_turns": sum(x["turns"] or 0 for x in st),
                "duration_ms": sum(x["duration_ms"] or 0 for x in st)}

    def oracle(self, case: Case, ws: Path) -> None:
        (ws / "output" / "answers.json").write_text(json.dumps({"Q1": _right(case)}))

    def grade(self, case: Case, ws: Path, judge: bool = False) -> list[Grade]:
        given = answers.load(ws / "output" / "answers.json")
        if not isinstance(given, dict):
            return [Grade("answer", 0, 1, "output/answers.json missing or not a JSON object")]
        tol = case.expected["grading"].get("tolerance", answers.TOLERANCE)
        right = _right(case)
        s = answers.score_question(given.get("Q1"), right, tol)
        return [Grade("answer", s, 1, f"{json.dumps(given.get('Q1'))[:80]}, expected {json.dumps(right)}")]
