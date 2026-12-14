# Time Leak Detector

Explore where service tickets spend time waiting and how changes to a workflow would affect a simulated backlog. The included dataset contains **2,000 synthetic tickets and 13,022 status events**. Python computes the metrics and Streamlit lets you inspect individual ticket timelines.

![Dashboard overview for the simulated ticket dataset](dashboard.png)

## What the ticket history shows

Queue time runs from ticket creation to its first in-progress event. Idle time adds the intervals spent waiting on a customer, waiting on a vendor, or blocked. A handoff occurs when consecutive events record different assigned teams.

In the included run, Tier 1 has the most queue-plus-idle time (24,398 hours across 888 tickets). Network has fewer tickets (209) and a higher average per ticket (30.6 hours versus 27.5 for Tier 1). Those observations suggest different questions about volume and per-ticket delays. The rankings use each ticket's initial team. Elapsed ticket time can accumulate across concurrent tickets.

## Intervention scenario

For this batch of tickets, suppose queue time falls 20%, idle time falls 15%, and handoffs fall 25%. The calculator assigns **$85 to each elapsed ticket-hour**. The low, base and high cases assume that each avoided handoff removes another 0.25, 0.50 or 0.75 idle hours, capped at the remaining idle time.

| Assumed hours per avoided handoff | Modeled reduction in delay value |
| --- | ---: |
| 0.25 | $924,849.32 |
| 0.50 | $929,664.03 |
| 0.75 | $934,426.29 |

These dollar figures cover the included tickets. Staffing costs, cash savings and yearly benefits would require separate measurements. The three cases vary one assumption and carry no assigned probabilities.

The feedback example reapplies the base assumptions and perturbs each ticket's remaining queue and idle hours with seeded noise (5% standard deviation). That simulation yields **$930,998.66**. The base case is **0.14% below** that figure, a comparison between two modeled scenarios. An independent evaluation would require ticket outcomes after an actual intervention.

[Simulator](src/simulator.py) · [Noise experiment](src/run_feedback_loop.py) · [Metric definitions](src/features.py)

## Run locally

From the repository root on macOS or Linux, using Python 3.12:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash run.sh
python -m pytest -q
PYTHONPATH=. python -m streamlit run app/streamlit_app.py
```

The pipeline reads the two committed CSVs. The optional `data/synthetic_generator.py` script generates replacement CSVs. Use the included files to reproduce the published example. Runtime depends on the machine. A manual analyst workflow has not been timed.

## Dashboard

Select a team, inspect the leakage breakdown, adjust scenario inputs, or open a ticket's timeline. The optional executive-summary feature requires `OPENAI_API_KEY`. Generating a summary sends aggregate metrics to the model. A validation step compares four reported financial fields against the supplied scenario. Reviewing the prose and interpretations remains a human task.
