# GitHub Repo & AI Ecosystem Tracker CLI

A command-line Python application that queries the live GitHub REST API to collect, analyze, and export metrics for open-source AI repositories. Built with object-oriented programming, defensive HTTP/network error handling, and `uv` for reproducible environment management.

## Overview

Tracking fast-moving open-source AI projects manually across dozens of repositories gets messy quickly. This CLI tool automates the process by:

- Fetching live repository metadata and engagement metrics (`stars`, `forks`, `open issues`, `primary language`, and `last updated` timestamp) without requiring an authentication token for standard public lookups.
- Handling missing repositories (`404`), rate limits (`403`), non-200 HTTP responses, and network timeouts/dropouts gracefully.
- Ranking repositories, computing engagement ratios, and exporting clean reports for further inspection.

## Project Structure

github-repo-and-ai-ecosystem-tracker-cli/
├── pyproject.toml      # Project metadata and dependencies managed by uv
├── uv.lock           # Exact locked dependency versions for reproducible runs
├── .gitignore        # Ignores virtual environments, caches, and local artifacts
├── client.py         # GitHubClient class for querying the GitHub REST API
├── analyzer.py       # Ranking, metric calculations, and lookup status tracking
├── exporter.py       # JSON and CSV report generation into reports/
├── main.py           # CLI entry point tying client, analyzer, and exporter together
└── README.md         # Project documentation

## Architecture & How It Works

1. **API Layer (`client.py` — `GitHubClient`)**
* Initializes with a configurable `base_url` (defaulting to `https://api.github.com`).
* Builds endpoint URLs of the form `{base_url}/repos/{owner}/{repo}` and sends `GET` requests with a timeout (`timeout=10`).
* Parses JSON responses on `HTTP 200` and normalizes fields into a consistent dictionary.
* Catches `requests.exceptions.RequestException` for connection failures or timeouts and logs non-`200` status codes cleanly.


2. **Analysis Layer (`analyzer.py`)**
* Processes fetched repository records, sorts projects by popularity/activity, calculates community metrics (such as stars-to-forks ratio), and tracks any repositories that failed to resolve.


3. **Export Layer (`exporter.py`)**
* Writes structured snapshots to timestamped/dated files inside `reports/` in JSON and CSV formats.


4. **CLI Entry Point (`main.py`)**
* Orchestrates repository input (default AI ecosystem list or custom `owner/repo` targets), runs analysis, prints a terminal summary, and triggers report export.



## Prerequisites & Setup

This project uses [`uv`](https://docs.astral.sh/uv/) to manage Python versions, virtual environments, and dependencies.

1. **Clone the repository:**
```bash
git clone github-repo-and-ai-ecosystem-tracker-cli
cd github-repo-and-ai-ecosystem-tracker-cli

```


2. **Create the environment and install dependencies:**
```bash
uv sync

```


*(If setting up from scratch with `requests`, run `uv add requests`.)*

## Usage

Run scripts inside the `uv`-managed environment:

```bash
uv run python main.py

```

To test `client.py` directly during development:

```bash
uv run python client.py

```

### Example Target Repositories

* `psf/requests`
* `openai/openai-python`
* `huggingface/transformers`
* `langchain-ai/langchain`

## Error Handling & Rate Limits

* **Unauthenticated GitHub API limits:** Public requests without a token are subject to GitHub's unauthenticated rate limit per IP address. If you hit `403` rate-limit responses during heavy testing, adding optional `Authorization` header support to `GitHubClient` is a straightforward next upgrade.
* **Invalid or private repositories:** Repositories that do not exist or are private return a `404` status code and are handled without crashing the batch run.
* **Network interruptions:** Timeouts and dropped connections are caught via `requests.exceptions.RequestException` so a single failed request does not halt the entire CLI.

## Roadmap

* [x] Initialize repository with `uv` and push to GitHub
* [x] Build `GitHubClient` in `client.py` with error handling
* [ ] Implement ranking and engagement metrics in `analyzer.py`
* [ ] Add dated JSON/CSV export in `exporter.py`
* [ ] Wire up interactive/default CLI execution in `main.py`


## Author
Akinmuboni Oluwadunsin David