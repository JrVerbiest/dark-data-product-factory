# Review

Checks the answers and the code that produced them. Sends them back with findings when an answer is
wrong.

![Review reads the spec, the answers and the code, and writes output/review.json: approve, or request_changes with findings that go back to implement](io.svg)

Review only pays off when it catches a real mistake and implement can fix it in the rework round.
A review that sends good answers back costs a round for nothing.

**Steps to try, cheapest first**
1. **A checklist** in the instructions: one line per mistake your benchmark and traces found. Ask
   for a finding only when it can name the line of code and what it changes.
2. **Checks it can run**, like data tests: every day counted once, totals that add up, local time
   not UTC, no hours outside the window. Run them with the shell, not by reading.
3. **Recompute one answer a different way** and compare. A big difference is a finding.
4. **The city's rules** from the same skill or MCP server as intake and implement, so review
   checks against the same definitions.
5. **A second checker station** (`agents/line.yaml`) for one kind of mistake, if the benchmark
   says it is worth the cost.

**Challenge.** The baseline reviewer reads code and reruns queries with the model: the most
expensive way to check. Most of what it looks for can be computed: `dbt build` says which tests
fail, `checkup run` says how well the project is described and tested (see `checkup plugins` for
the dbt metrics), and the shape of `answers.json` is a function call. How much of a review is left
for the model once those have run? The review cases still have to pass: a finding has to name the
mistake. Compare dollars per run at the same score.

**Cases to add** (`benchmark/cases/review/`, see `docs/benchmark.md`)
- **One planted mistake per rule.** Copy `fixtures/review/clean/`, break one rule from the videos
  in `analysis.py`, and make `answers.json` match the mistake.
- **Mistakes you saw.** When implement got something wrong in a trace, its code is a ready-made
  fixture.
- **Clean controls.** For every broken case a correct one that must be approved, also on another
  request than parkeren. Otherwise an agent that always says "request changes" wins.
