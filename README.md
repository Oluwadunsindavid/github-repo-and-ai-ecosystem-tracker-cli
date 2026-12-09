```markdown
# GitHub Repo & AI Ecosystem Tracker CLI

A command-line Python application that queries the live GitHub REST API to collect, analyze, and export metrics for open-source AI repositories. Built with object-oriented design, defensive HTTP/network error handling, and `uv` for reproducible environment management.

## Overview

Tracking fast-moving open-source projects across multiple repositories manually gets messy quickly. This CLI automates the workflow by:

- Fetching live repository metadata and engagement metrics (stars, forks, open issues, primary language, and last-updated timestamps) for public repositories.
- Handling missing repositories (`404`), rate limits (`403`), non-`200` HTTP responses, and network timeouts or dropouts without crashing batch runs.
- Computing engagement metrics, tracking failed lookups, and exporting structured JSON and CSV reports.

## Project Structure

```text
github-repo-and-ai-ecosystem-tracker-cli/
├── pyproject.toml
├── .gitignore
├── README.md
└── src/
    ├── client.py
    ├── analyzer.py
    ├── exporter.py
    └── main.py

```

## Architecture & How It Works

1. **API Layer (`client.py` — `GitHubClient`):** Initializes with a configurable `base_url` (defaulting to `[https://api.github.com](https://api.github.com)`) and optional token support, sends `GET /repos/{owner}/{repo}` requests with a timeout, normalizes response fields, and catches `requests.exceptions.RequestException` and non-`200` statuses cleanly.
2. **Analysis Layer (`analyzer.py` — `RepoAnalyzer`):** Processes fetched repository records, computes engagement metrics (such as stars-to-forks ratio), ranks or organizes results, and records targets that fail to resolve.
3. **Export Layer (`exporter.py` — `ReportExporter`):** Writes structured output files into the target output directory (defaulting to `reports/`) in JSON and CSV formats using `pathlib.Path`.
4. **CLI Entry Point (`main.py`):** Parses command-line arguments with `argparse`, wires `GitHubClient`, `RepoAnalyzer`, and `ReportExporter` together, prints a terminal summary, and triggers report export.

## Prerequisites & Setup

This project uses `uv` to manage virtual environments and dependencies.

1. **Clone the repository:**

```bash
git clone https://github.com/oluwadunsindavid/github-repo-and-ai-ecosystem-tracker-cli.git
cd github-repo-and-ai-ecosystem-tracker-cli

```

2. **Sync dependencies:**

```bash
uv sync

```

*(If setting up dependencies from scratch, install `requests` with `uv add requests`.)*

## Usage

Run from the `src/` directory inside your virtual environment (or with `uv run`):

```bash
uv run python src/main.py psf/requests huggingface/transformers langchain-ai/langchain

```

Customize the output directory, report filenames, or optional GitHub token:

```bash
uv run python src/main.py psf/requests openai/openai-python \
  --output-dir reports \
  --json-file ai_tracker.json \
  --csv-file ai_tracker.csv

```

## Error Handling & Rate Limits

* **Rate limits (`403`):** Unauthenticated GitHub API requests are capped per IP address. Passing a personal access token via `--token` or `GITHUB_TOKEN` raises the limit for larger batch runs.
* **Missing or private repositories (`404`):** Invalid `owner/repo` strings or inaccessible repositories are recorded under failed targets while valid repositories still export.
* **Network interruptions:** Timeouts and connection errors are caught via `requests.exceptions.RequestException` so one failed request does not stop the entire run.

## Author

Akinmuboni Oluwadunsin David

```

### One Final Check Before Sharing
Run the exact command you put under **Usage** in a fresh terminal session from a clean state to confirm it works end-to-end before sending the link.

```
