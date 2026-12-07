# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` filters `data/jobs.json` (325 fictional posts) into a fresher-only feed.

Pehla Kadam is fictional, and every listing shown by this demo is made up. The hiring role for this exercise is full-time and in person in Baner, Pune.

Start the HTTP API with `python -m jobfeed.api`. It listens on port 8000.
Try `http://localhost:8000/jobs?city=Pune&q=analyst`; results are JSON sorted newest first.
Pass `fresher_only=false` to include experienced roles.

Run the tests with `python -m pytest -q`.

The mobile-first frontend is at `index.html` and reads `data/jobs.json` directly.
Serve the project root with `python -m http.server 8080`, then open `http://localhost:8080`.

The task prompts provided to the AI tool are recorded in `AI_PROMPTS.md`.
