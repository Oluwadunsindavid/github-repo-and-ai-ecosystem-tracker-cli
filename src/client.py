# GitHubClient class (API calls & error handling)
import requests


class GitHubClient:
    def __init__(self, base_url="https://api.github.com", token=None):
        self.base_url = base_url
        self.headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "github-repo-ai-tracker-cli",
        }

        if token:
            self.headers["Authorization"] = f"Bearer {token}"

    def get_repo_info(self, owner, repo):
        url = f"{self.base_url}/repos/{owner}/{repo}"

        try:
            response = requests.get(url, timeout=10, headers=self.headers)
            if response.status_code == 200:
                data = response.json()
                return {
                    "name": data.get("full_name"),
                    "stars": data.get("stargazers_count", 0),
                    "forks": data.get("forks_count", 0),
                    "open_issues": data.get("open_issues_count", 0),
                    "language": data.get("language"),
                    "description": data.get("description"),
                    "updated_at": data.get("updated_at"),
                    "pushed_at": data.get("pushed_at"),
                }

            if response.status_code == 403:
                remaining = response.headers.get("X-RateLimit-Remaining", "unknown")
                print(
                    f"Error 403: Rate limit reached for {owner}/{repo} (remaining: {remaining})."
                )
                return None

            if response.status_code == 404:
                print(f"Error 404: Repository '{owner}/{repo}' not found.")
                return None

            print(
                f"Error: Received status code {response.status_code} for {owner}/{repo}"
            )
            return None

        except requests.exceptions.RequestException as e:
            print(f"Network error while fetching {owner}/{repo}: {e}")
            return None


# Keeps test prints from running automatically when main.py imports GitHubClient later in Milestone 4.
if __name__ == "__main__":
    client = GitHubClient()

    # Test 1: Fetch extended metrics for a real repository
    repo_data = client.get_repo_info("oyewodayo", "focusbell")
    print("Test 1 (valid repo):", repo_data)

    # Test 2: Missing repository (404)
    missing_repo = client.get_repo_info("psf", "this-repo-does-not-exist-999")
    print("Test 2 (missing repo):", missing_repo)
