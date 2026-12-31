# Contributing to aegis-eval

Thanks for your interest! Issues and pull requests are welcome.

## Setup

```bash
# Dashboard (Next.js)
npm install
npm run dev

# API (FastAPI)
pip install -r requirements.txt
uvicorn api.index:app --reload
```

Copy `.env.example` to `.env` and set `GEMINI_API_KEY` if you want live
Gemini runs; without it the runner uses a deterministic mock.

## Making a change

1. Fork the repo and create a branch from `main`.
2. Keep the change focused; one fix or feature per pull request.
3. Run `npm run lint` for dashboard changes, and make sure the API still
   starts for Python changes.
4. Describe what changed and how you checked it in the pull request.

Good first issues are labelled
[`good first issue`](https://github.com/Aaryandaksh007/aegis-eval/labels/good%20first%20issue).
