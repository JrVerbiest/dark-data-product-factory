# Dark data factory

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/dark-data-product-factory)

Capstone project of the AI engineering bootcamp.

## The goal

A resident of the Brusselsestraat writes to the city: *"My neighbour says it is mostly cars that
pass here. I think not. And does nobody cycle when it rains?"* The city has the counts to settle it.

Your team builds a **dark factory** that answers questions like this from the city's data: a line
of AI agents, with nobody in the loop.

```
 request ──▶ intake ──▶ spec.json ──▶ implement ──▶ answers.json ──▶ review ──▶ answers
 (issue.md)    │                          ▲                             │
               ▼                          └──────── rework ◀────────────┘
        can't be answered:
        questions back to the requester
```

The line already works, but it scores about 25 out of 100 on that question: it does not know how
the city counts. You find that out from interviews with the city's people and from the data, and
you teach it to the agents: instructions, skills, tools.

At the end of the capstone every team's factory answers a request nobody has seen. The score is
mostly the right answers, with some points for cost and speed, your own benchmark cases and a
documented dbt project.

## Get started

1. **Fork** this repository, one fork per team.
2. **Open a Codespace** on the fork (the green *Code* button, tab *Codespaces*). It asks for an
   OpenRouter key (`LLM_API_KEY`) and installs everything. Wait for `Setup done.` in the terminal.
3. **Score the baseline:**

   ```bash
   factory bench run intake --repeat 3                        # the score of one station
   factory line --issue benchmark/products/fietsers/issue.md  # the whole line on a practice request
   factory score runs/<the line run>                          # its score, the way the final scores it
   ```

4. **Follow [docs/capstone-day.md](docs/capstone-day.md).** It has a step-by-step path if this is
   your first time with a terminal, and a challenge if you have built agents before.

On a laptop instead of a Codespace: `uv sync --extra dev`, `source .venv/bin/activate`,
`export LLM_API_KEY=...`, and `make phoenix` in a second terminal for the traces.

## Where things are

```
data/raw/             The city's data, one CSV per table (data/README.md)
agents/<station>/     The line: agent.py, instructions.md, README.md          ← yours
agents/line.yaml      Which stations run, how many rework rounds              ← yours
benchmark/cases/      Benchmark cases per station                             ← yours
benchmark/products/   Practice requests with their right answers
factory/              The line, the runner, the scoring, the CLI
```

## Read more

- [docs/capstone-day.md](docs/capstone-day.md): the two days, the score, the rules
- [agents/README.md](agents/README.md): how to improve an agent
- [docs/benchmark.md](docs/benchmark.md): how grading works, how to write a case
- [docs/interviews.md](docs/interviews.md): who is who at the city

Instructors: the final request, its answers and the organiser guide are in the private
[oracle repository](https://github.com/datamindedacademy/dark-data-product-factory-oracle).
