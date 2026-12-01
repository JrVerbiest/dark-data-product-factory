"""The line with fake agents: hand-offs, the shape check, rework and scoring, without a model."""

import asyncio
import json
import shutil

from factory import competition, paths

FAKE = '''
import json, pathlib
TASK = "fake"

class Out:
    messages, metrics, status = [], None, "completed"

class Fake:
    model, tool_hooks = type("M", (), {{"id": "anthropic/claude-haiku-5.5"}})(), []
    def __init__(self, ws): self.ws = pathlib.Path(ws)
    async def arun(self, task):
        {body}
        return Out()

def build(ws):
    return Fake(ws)
'''
INTAKE = 'self.ws.joinpath("output/spec.json").write_text(json.dumps({"status": "ready", "questions": []}))'
# first round: Q2 missing; after feedback: complete
IMPLEMENT = ('done = self.ws.joinpath("input/feedback.md").exists(); '
             'self.ws.joinpath("output/answers.json").write_text(json.dumps({"Q1": 1, **({"Q2": 2} if done else {})}))')
REVIEW = 'self.ws.joinpath("output/review.json").write_text(json.dumps({"verdict": "approve"}))'


def test_line_reworks_until_the_shape_is_right(tmp_path, monkeypatch):
    from factory.line import run_line

    for name, body in [("intake", INTAKE), ("implement", IMPLEMENT), ("review", REVIEW)]:
        (tmp_path / "agents" / name).mkdir(parents=True)
        (tmp_path / "agents" / name / "agent.py").write_text(FAKE.format(body=body))
    shutil.copy(paths.AGENTS / "line.yaml", tmp_path / "agents" / "line.yaml")
    issue = tmp_path / "issue.md"
    issue.write_text('## Answers\n\n```json\n{"Q1": 0, "Q2": 0}\n```\n')
    monkeypatch.setattr(paths, "RUNS", tmp_path / "runs")

    out = asyncio.run(run_line(issue, agents_dir=tmp_path / "agents"))
    assert out["outcome"] == "answered" and out["answers"] == {"Q1": 1, "Q2": 2}
    assert [s["stage"] for s in out["stations"]] == ["intake", "implement", "review", "implement", "review"]

    sub = competition.export_submission(tmp_path / "sub")
    right = tmp_path / "right.json"
    right.write_text(json.dumps({"Q1": 1, "Q2": 3}))
    s = competition.score(sub, right, duration_s=60, cost_usd=0.0)
    assert s["points"]["correctness"] == 35.0 and s["points"]["efficiency"] == 7.5
    assert s["points"]["governance"] == 0 and sum(competition.POINTS.values()) == 100

    # a dbt manifest in the submission: one of two models described, one of two declared columns tested
    (sub / "manifest.json").write_text(json.dumps({"nodes": {
        "model.a": {"resource_type": "model", "unique_id": "model.a", "description": "x", "columns": {"c": {}, "d": {}}},
        "model.b": {"resource_type": "model", "unique_id": "model.b", "description": "", "columns": {}},
        "test.t": {"resource_type": "test", "attached_node": "model.a", "column_name": "c"}}}))
    assert competition.governance(sub / "manifest.json")[0] == 0.5
    assert competition.score(sub, right, duration_s=60, cost_usd=0.0)["points"]["governance"] == 1.2  # 5 x 0.5 x 0.5


def test_case_change_needs_more_than_the_noise():
    from benchmark.harness import case_change

    c = lambda mean, stdev, n: {"mean": mean, "stdev": stdev, "runs": ["r"] * n}  # noqa: E731
    assert case_change(c(0.2, 0.05, 3), c(0.9, 0.05, 3)) == "better"
    assert case_change(c(0.9, 0.05, 3), c(0.2, 0.05, 3)) == "worse"
    assert case_change(c(0.5, 0.3, 3), c(0.7, 0.3, 3)) == "better?"
    assert case_change(c(0.0, 0.0, 1), c(1.0, 0.0, 1)) == "better?"
    assert case_change(c(0.5, 0.1, 3), c(0.5, 0.2, 3)) == ""
    assert case_change(None, c(1.0, 0.0, 3)) == ""

