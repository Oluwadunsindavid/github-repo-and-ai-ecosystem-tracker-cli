# Data filtering, ranking & sumary stats
# analyzer.py takes a list of owner/repo target strings (or pairs), uses GitHubClient to fetch each repository's dictionary, separates successes from failures, computes a helpful metric, and sorts the valid repositories.

"""from helper import calculate_stars_to_forks_ratio


class RepoAnalyzer:
    def __init__(self, client):
        self.client = client

    def analyze_repos(self, repo_targets):
        valid_repos = []  # stores dictionaries for repositories that succeeded.
        failed_repos = []  # stores targets that failed or had invalid format.
        for targets in repo_targets:
            if "/" not in targets:
                failed_repos.append(targets)
                continue

            owner, repo = targets.split("/", 1)
            repo_data = self.client.get_repo_info(owner, repo)
            if repo_data is not None:
                repo_data["stars_to_forks_ratio"] = calculate_stars_to_forks_ratio(
                    repo_data.get("stars", 0),
                    repo_data.get("forks", 0),
                )
            valid_repos.append(repo_data)

            else:
                failed_repos.append(targets
"""

from client import GitHubClient
from helper import calculate_stars_to_forks_ratio


class RepoAnalyzer:
    def __init__(self, client):
        self.client = client

    def analyze_repos(self, repo_targets):
        valid_repos = []  # stores dictionaries for repositories that succeeded.
        failed_repos = []  # stores targets that failed or had invalid format.

        for target in repo_targets:
            if "/" not in target:
                failed_repos.append(target)
                continue

            owner, repo = target.split("/", 1)
            repo_data = self.client.get_repo_info(owner, repo)

            if repo_data is not None:
                repo_data["stars_to_forks_ratio"] = calculate_stars_to_forks_ratio(
                    repo_data.get("stars", 0),
                    repo_data.get("forks", 0),
                )
                valid_repos.append(repo_data)
            else:
                failed_repos.append(target)

        sorted_repos = sorted(
            valid_repos,
            key=lambda repo: repo.get("stars", 0),
            reverse=True,
        )

        return {
            "repos": sorted_repos,
            "failed": failed_repos,
        }


# Keeps test prints from running automatically when main.py imports GitHubClient later in Milestone 4.
# if __name__ == "__main__":
#     client = GitHubClient()
#     analyzer = RepoAnalyzer(client)

#     # Test 1: Fetch extended metrics for a real repository
#     repo_targets = analyzer.analyze_repos(
#         ["oyewodayo/focusbell", "psf/this-repo-does-not-exist-999", "bad-format"]
#     )
#     print("Test 1 (analyzed repo):", repo_targets)

# Runs only when executing `python analyzer.py` directly, not when imported by `main.py`.
if __name__ == "__main__":
    client = GitHubClient()
    analyzer = RepoAnalyzer(client)

    # Case 1: Batch with multiple valid repos (to check star sorting), a missing repo, and bad input.
    sample_targets = [
        "oluwadunsindavid/github-repo-and-ai-ecosystem-tracker-cli",
        "psf/requests",
        "oyewodayo/focusbell",
        "psf/this-repo-does-not-exist-999",
        "bad-format-no-slash",
        "oluwadunsindavid/python-for-ai",
        "oluwadunsindavid/mojito_cocktails",
    ]
    result = analyzer.analyze_repos(sample_targets)

    print("=== Sorted Valid Repositories (Highest Stars First) ===")
    for index, repo in enumerate(result["repos"], start=1):
        print(
            f"{index}. {repo.get('name')} | "
            f"Stars: {repo.get('stars')} | "
            f"Forks: {repo.get('forks')} | "
            f"Ratio: {repo.get('stars_to_forks_ratio')}"
        )

    print("\n=== Failed / Skipped Targets ===")
    for failed_target in result["failed"]:
        print(f"- {failed_target}")

    # Case 2: Empty input list should return empty lists without crashing.
    empty_result = analyzer.analyze_repos([])
    print("\n=== Empty Input Check ===")
    print("Repos:", empty_result["repos"], "| Failed:", empty_result["failed"])
