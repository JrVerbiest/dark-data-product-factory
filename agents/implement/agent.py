"""Implement: answers the questions of the spec from the data."""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from factory import answers
from factory.agent import _env, base_agent

HERE = Path(__file__).parent

# The message the agent gets. Yours to change, as long as the agent ends up writing output/answers.json.
TASK = """Answer the questions in input/spec.json from the data in data/.

output/dbt/ already holds a dbt project with the city's rules as tested models. Read
your instructions: you deliver that project, with an `answers` model, and write the answers
to output/answers.json in the format the request asks for (input/issue.md, section "Answers").

The dbt project is already built (all existing models and tests pass) and your shell starts in the
workspace folder: no cd, no pwd. Do not cat the existing models: read the schema.yml files. When your models
are ready, call the `finish` tool once: it runs dbt build, writes output/answers.json from the `answers`
model and checks its shape.

If input/feedback.md exists, a reviewer sent your previous answers back: fix every finding."""


# --- Your levers. Uncomment one, run the benchmark, keep it if the score goes up. ---------------

# A tool is a plain Python function: its name, arguments and docstring are what the model sees.
# This one tells the agent whether answers.json has the shape the request asks for. It needs the
# workspace, so it is made inside a function that gets it.
# def check_answers_tool(workspace):
#     def check_answers() -> str:
#         """Check output/answers.json against the format in input/issue.md. Returns the problems, or OK."""
#         from factory.answers import load, shape_problems, template
#         issue = (workspace / "input" / "issue.md").read_text()
#         return "\n".join(shape_problems(load(workspace / "output" / "answers.json"), template(issue))) or "OK"
#     return check_answers

# An MCP server, e.g. Context7 for the current dbt and DuckDB documentation:
# from agno.tools.mcp import MCPTools
# docs = MCPTools(url="https://mcp.context7.com/mcp", transport="streamable-http")


DBT = ["--project-dir", "output/dbt", "--profiles-dir", "output/dbt"]


def _dbt(workspace, *args, timeout=600):
    """Run dbt from the workspace folder with the project's paths. Returns the finished process."""
    exe = Path(sys.executable).with_name("dbt")
    return subprocess.run([str(exe) if exe.exists() else "dbt", *args, *DBT, "--no-use-colors"], cwd=workspace,
                          env=_env(), capture_output=True, text=True, timeout=timeout, check=False)


def prebuild(workspace):
    """Build the project once, before the agent starts (a few seconds, no model turns): the agent then begins
    with every existing model built and tested. A failure is not fatal: the agent sees it in its own run."""
    try:
        _dbt(workspace, "build", timeout=300)
    except Exception:  # noqa: BLE001
        pass


def finish_tool(workspace):
    """One call for the end: dbt build (models and tests), then output/answers.json from the `answers` model."""
    def finish() -> str:
        """Run `dbt build` for the whole project and, when it passes, write output/answers.json from the
        `answers` model and check its shape against input/issue.md. Returns what to fix, or OK."""
        build = _dbt(workspace, "build")
        text = build.stdout + build.stderr
        if build.returncode != 0:
            lines = text.splitlines()
            bad = [ln for ln in lines if re.search(r"\b(ERROR|FAIL)\b|Error|Failure", ln)]
            done = [ln for ln in lines if "Done." in ln]
            return "dbt build FAILED. Fix this, do not remove a test:\n" + "\n".join((bad + done)[:40] or lines[-30:])
        show = _dbt(workspace, "show", "--select", "answers", "--output", "json", "--limit", "100000", "--quiet")
        try:
            rows = json.loads(show.stdout)["show"]
        except Exception:  # noqa: BLE001
            detail = (show.stdout + show.stderr).strip()[-1500:]
            return ("dbt build passes, but `dbt show --select answers` failed. Is there a model named `answers` "
                    "in output/dbt/models/ with the columns question, key and value?\n" + detail)
        found = {}
        for r in rows:  # question, key, value: key is empty for a question with one number
            if r.get("key") in (None, ""):
                found[str(r["question"])] = r["value"]
            else:
                found.setdefault(str(r["question"]), {})[str(r["key"])] = r["value"]
        out = workspace / "output" / "answers.json"
        out.write_text(json.dumps(found, indent=2))
        issue = (workspace / "input" / "issue.md").read_text()
        problems = answers.shape_problems(answers.load(out), answers.template(issue))
        if problems:
            return "dbt build passes, answers.json written, but its shape is wrong:\n" + "\n".join(problems)
        return f"OK: dbt build passes, output/answers.json written ({len(rows)} rows):\n{out.read_text()}"
    return finish


def patient(agent):
    """Rate limits (HTTP 429) are temporary: retry one request a few times (the client waits and honours
    Retry-After), and the whole run twice with a growing pause, before a station gives up."""
    agent.model.max_retries = 6
    agent.retries, agent.delay_between_retries, agent.exponential_backoff = 2, 10, True
    return agent


def build(workspace):
    # The city's rules as tested dbt models: the agent builds on them and delivers the project in output/dbt/.
    shutil.copytree(HERE / "dbt", workspace / "output" / "dbt", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("target", "logs", "*.duckdb"))
    prebuild(workspace)  # build once in Python, so the agent does not spend a turn on it
    return patient(base_agent(
        workspace,
        # Who the agent is and how it works: which tables to trust, how to join them, what to check
        # before answering (is every day counted once? do the totals add up?).
        instructions=(HERE / "instructions.md").read_text(),
        # skills=[HERE / "skills" / "leuven-data"],    # a folder with a SKILL.md (name + description on top)
        tools=[finish_tool(workspace)],                  # functions, Agno toolkits or MCP servers (docs)
        # effort="low",                                  # let the model reason first: low, medium or high
        max_tool_calls=30,                               # the run stops after this many tool calls
    ))
