# Agents

One folder per station. `agents/line.yaml` lists the stations the line runs and how many rework
rounds it allows. The final runs this folder from your fork.

![The line: a request goes through intake, implement and review, with a rework loop from review back to implement](../docs/line.svg)

Each station's README shows what it reads and writes: [intake](intake/README.md),
[implement](implement/README.md), [review](review/README.md).

## How to work

Start with one agent, the one that loses the most points, and change it where it is.

1. **Benchmark.** Add a case of your own in `benchmark/cases/<station>/`, then score the agent as
   it is: `factory bench run implement --label baseline --repeats 3`
2. **Traces.** Open the runs that lost points in Phoenix (http://localhost:6006), or read
   `runs/bench-…/<case>-r<n>/trace.jsonl`, until you know what went wrong.
3. **Context.** Change one thing: the instructions, a skill, a tool, an MCP server.
4. **Repeat.** Run the benchmark again with a new label (`--label rules`), then
   `factory bench compare implement` puts the last two runs side by side and says, case by case,
   whether the difference is more than noise. Commit the change if the score went up. If it didn't, throw
   it away: *Discard Changes* in the Source Control panel, or `git restore agents/implement`.

When the agent stops improving, take the next one.

## What an agent is

```
agents/<station>/
  agent.py           TASK (the message the agent gets) and build(workspace) -> an Agno agent
  instructions.md    who the agent is and how it works
  README.md          what the station is responsible for, and hints
```

Every baseline starts from the same base agent:

```python
from factory.agent import base_agent

TASK = "Answer the questions in input/spec.json ..."

def build(workspace):
    return base_agent(workspace, instructions=(HERE / "instructions.md").read_text())
```

Each `agent.py` has the levers in it, commented out: a skill, a tool (with a working example for
that station), an MCP server, reasoning. Uncomment one, run the benchmark, keep it if
the score goes up.

The base agent can read and write files, run shell commands (Python with duckdb and pandas) and
query the CSV files with SQL (`run_sql`), all inside its workspace. Its keyword arguments are your
levers:

```python
base_agent(
    workspace,
    instructions="...",                       # more context: the city's rules, a checklist, examples
    skills=[HERE / "skills" / "leuven"],    # folders with a SKILL.md, loaded when the agent needs them
    tools=[my_function, MCPTools(command="...")],  # Python functions, Agno toolkits, an MCP server
    effort="low",                             # reasoning before answering: low, medium or high
    max_tool_calls=40,
)
```

- **A skill** is a folder with a `SKILL.md` that starts with `name` and `description` front matter.
- **An MCP server:** `from agno.tools.mcp import MCPTools`, then `MCPTools(command="python server.py")`
  in `tools`. Agno starts and stops it for each run.
- **Reasoning** shows up in the traces (Phoenix and `trace.jsonl`), and costs tokens.
- You can also build the Agno agent yourself in `build()`: the runner only needs `.arun(TASK)`.

Every agent gets a hook that refuses tool calls outside its workspace. Python packages are those in
`pyproject.toml`: the final installs the organisers' lock file, not yours.

## Tokens or tools

Each README lists **steps to try**: they need a text editor and, from the tools on, a few lines of
Python. Start there if this is new to you. Each also has a **challenge**, for teams that have built
agents before: move work the model does on every run into something that runs without it (dbt,
duckdb, checkup, your own code). The challenges say what to reach and how it is measured, not how
to build it. `dbt` and `checkup` are on the PATH of the agents' shell; `duckdb` is a Python package.

## Adding a station

Add a folder with an `agent.py` and list it in `agents/line.yaml`:

- **before `implement`** it runs once, in order. For example a data explorer that writes notes to
  `input/` for implement.
- **after `implement`** it is a checker, like review. It runs side by side with the other checkers
  and writes `output/<name>.json` in the review format (`factory schema review`). Its findings go
  back to implement.

A station costs money and minutes on every run. Add one when the benchmark says it pays off.

## Other agents worth trying

On the line, where they count in the final:

- A second checker that recomputes one answer by another route, or only runs `dbt build` and
  reports the tests that fail. It can catch what review misses, and the second kind needs no model.
- An explorer before implement that writes down what it found in the data (gaps in a counter, a
  code that changed between years), so implement doesn't have to find it again.

Off the line, as help for your team. These never run in the final, so they cost nothing there:

- A trace reader. After every benchmark run, or on a schedule, it reads the `trace.jsonl` of the
  runs that lost points (or the same traces in Phoenix) and proposes one change to an agent's
  instructions. You decide whether to try it, and the benchmark decides whether it stays.
- A case writer that takes one rule from your notes and drafts a benchmark case for it. Check the
  number yourself before you trust the case.
- A note taker that turns an interview transcript into the rules file your skill is built from.
- A mutation tester for your dbt project. It plants one small bug at a time in a model (a
  `LEFT JOIN` becomes an `INNER JOIN`, `sum` becomes `avg`, a `WHERE` loses a condition), runs
  `dbt build`, and lists the bugs no test noticed. The governance score counts how many columns
  have a test; this tells you whether those tests would catch a wrong rule.
  [dbt-saboteur](https://github.com/johnmikel/dbt-saboteur) does it, but it's a young Go tool that
  isn't installed, and it won't be in the final. The Codespace has Go, so
  `go install github.com/johnmikel/dbt-saboteur@latest` gets it. A home-made one is a short script: change one thing in a copy of a model, build, see
  whether a test fails, put it back.

opencode can play all three if you give it a prompt file per job. The rule about a human in the
loop is only about the final: what you build with before the freeze is up to you.
