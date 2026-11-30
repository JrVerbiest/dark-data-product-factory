# Implement

Answers the questions of the spec from the data, and keeps the code that did it.

**In** `input/spec.json`, `data/*.csv` (in rework also `input/feedback.md`)
**Out** `output/answers.json`, `output/analysis.py` or `.sql`

Most points are here: the answers are 70 of the 100. Most lost points are a rule that wasn't
applied, or a messy file read the wrong way.

**Steps to try, cheapest first**
1. **Instructions.** What to check before answering: is every day counted once, do the parts add up
   to the city total, is the answer in the format the request asks for, is nothing rounded.
2. **A skill about the data.** What you learnt reading `data/raw/`: separators, decimal commas,
   time zones, which columns join, which rows to leave out. The traces show where the agent wastes
   turns finding this out every run.
3. **The `check_answers` tool** in `agent.py`: checks the shape of `answers.json` against the
   request. Cheap, and a wrong shape scores 0.
4. **Shared definitions.** Write residents, neighbourhood, working day, occupancy and the other
   definitions once, as SQL views or Python functions in a skill, so every answer uses the same rule.
5. **An MCP server with the definitions as tools** (`working_days(...)`, `residents(...)`). The
   agent calls them instead of rewriting the rule each time. Only the installed packages work in
   the final (`mcp`, `duckdb`, `pandas`).
6. **Reasoning** (`effort="low"`), or a higher `max_tool_calls` if traces stop mid-analysis.

**Cases to add**
- Mostly **line cases** (`benchmark/cases/line/`): a question and the right number. Quick to write,
  and they test the whole line. See `docs/benchmark.md`.
- **Same rule, new question.** For each rule in the videos, ask a number the rule changes, about
  another street, neighbourhood, parking, year or time window than the practice requests.
- **The edges.** A day right on a holiday, an hour right on the boundary of a window, a value right
  on a threshold. Ask questions where getting the edge wrong changes the number.
- **Two rules in one question.** The final combines them.
- Work out the right number yourself with SQL on `data/raw/`, and check a few rows by hand.
