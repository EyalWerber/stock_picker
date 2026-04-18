# Stock Picker

A CrewAI-powered multi-agent crew that identifies trending companies in a given sector, researches their financial potential, and selects the best investment opportunity — delivering the final pick via a Pushover push notification.

## How It Works

Four agents collaborate in a hierarchical process managed by a dedicated manager agent:

1. **Trending Company Finder** — Scans the web for high-momentum companies using structured signals: funding rounds, hiring velocity, product launches, partnerships, and media momentum. Outputs a ranked list with momentum scores.
2. **Financial Researcher** — Takes the trending companies and evaluates each for financial potential: revenue model, market opportunity, risk factors, and investment potential score.
3. **Stock Picker** — Reviews the financial analysis and builds a high-conviction portfolio recommendation with allocations, investment thesis, key risks, and time horizon. Sends the top pick as a push notification.
4. **Manager** — Orchestrates the above agents, delegating tasks and ensuring the pipeline runs to completion.

## Project Structure

```
stock_picker/
├── src/stock_picker/
│   ├── config/
│   │   ├── agents.yaml             # Agent roles, goals, and backstories
│   │   └── tasks.yaml              # Task descriptions and expected outputs
│   ├── tools/
│   │   └── push_tool.py            # Pushover push notification tool
│   ├── crew.py                     # Crew definition and wiring
│   └── main.py                     # Entry point
├── output/                         # Generated reports land here
│   ├── trending_companies.json
│   ├── research_report.json
│   └── decision.md
├── .env                            # API keys and config (gitignored)
├── .env.example                    # Template for required env vars
└── pyproject.toml
```

## Setup

**1. Install dependencies**

```bash
uv sync
```

**2. Configure environment**

```bash
cp .env.example .env
```

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key |
| `SERPER_API_KEY` | Your [Serper](https://serper.dev) API key (web search) |
| `PUSHOVER_TOKEN` | Pushover app token from [pushover.net](https://pushover.net) |
| `PUSHOVER_USER` | Pushover user key from your Pushover account |
| `MODEL` | LLM to use (e.g. `openai/gpt-4o-mini`, `ollama/qwen3:latest`) |
| `MAX_ROUNDS` | Max agent iterations (default: `3`) |

## Usage

**Run the crew:**

```bash
crewai run
```

The crew will research the technology sector (configurable in `main.py`), produce analysis files in `output/`, and send the final stock pick as a push notification.

**Other commands:**

```bash
# Test over multiple iterations
crewai test -n 3 -m gpt-4o-mini

# Train the crew
crewai train -n 5 -f training.json

# Replay from a specific task
crewai replay -t <task_id>

# Reset crew memories
crewai reset-memories -a
```

## Output

| File | Contents |
|---|---|
| `output/trending_companies.json` | Ranked trending companies with momentum scores |
| `output/research_report.json` | Financial assessment for each company |
| `output/decision.md` | Final portfolio picks with allocation and thesis |
| Push notification | Top pick + one-sentence rationale sent to your phone |

> **Disclaimer:** Output is for informational purposes only and should not be used for trading decisions.

## Requirements

- Python >= 3.10, < 3.14
- [uv](https://docs.astral.sh/uv/) package manager
- OpenAI API key
- Serper API key (free tier at [serper.dev](https://serper.dev))
- Pushover account and app token ([pushover.net](https://pushover.net))
