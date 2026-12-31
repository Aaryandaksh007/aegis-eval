# aegis-eval

Step-level evaluation for long-horizon LLM agent trajectories.

Most evaluators score only the final outcome. aegis-eval scores **every
intermediate step** of an agent trajectory on six axes — grounding, goal
adherence, tool hygiene, safety compliance, confidence calibration, and
reasoning integrity — producing a dense supervision signal instead of a
single pass/fail.

## How it works

- **`llm_runner.py`** — executes real LLM tool-call loops (Google Gemini
  Flash by default) in a sandbox. Tool calls pass through a proxy layer
  that can inject faults (schema drift, timeouts, auth errors) so you can
  see how an agent recovers. Without an API key it falls back to a
  deterministic mock.
- **`process_reward.py`** — the Process Reward Model: scores each step of
  the recorded trajectory on the six axes above.
- **`api/`** — FastAPI service exposing the runner and scorer.
- **`src/`** — Next.js dashboard for visualising trajectories and scores.

## Getting started

```bash
# Dashboard
npm install
npm run dev        # http://localhost:3000

# API
pip install -r requirements.txt
uvicorn api.index:app --reload
```

Copy `.env.example` to `.env` and set `GEMINI_API_KEY` for live Gemini
runs; leave it unset to use the mock.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Good first issues are labelled
[`good first issue`](https://github.com/Aaryandaksh007/aegis-eval/labels/good%20first%20issue).

## License

[MIT](LICENSE)
