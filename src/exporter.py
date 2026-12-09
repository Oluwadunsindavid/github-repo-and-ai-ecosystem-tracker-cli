# Saves the final report to json and CSV
import csv
import json
from pathlib import Path

from analyzer import RepoAnalyzer
from client import GitHubClient


# ReportExporter
class ReportExporter:
    def __init__(self, output_dir="reports"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def export_to_json(self, analysis_result, filename="repo_report.json"):
        json_path = self.output_dir / filename
        with json_path.open("w", encoding="utf-8") as file:
            json.dump(analysis_result, file, indent=2)

        return str(json_path)

    def export_to_csv(self, analysis_result, filename="repo_report.csv"):
        repos = analysis_result.get("repos", [])
        fieldnames = [
            "name",
            "stars",
            "forks",
            "stars_to_forks_ratio",
            "open_issues",
            "language",
            "updated_at",
            "pushed_at",
        ]
        csv_path = self.output_dir / filename
        with csv_path.open(mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()

            for repo in repos:
                writer.writerow(repo)
        return str(csv_path)


# Keeps test prints from running automatically when main.py imports GitHubClient later in Milestone 4.
if __name__ == "__main__":
    client = GitHubClient()
    analyzer = RepoAnalyzer(client)
    exporter = ReportExporter(output_dir="reports")

    sample_targets = [
        "psf/requests",
        "oyewodayo/focusbell",
        "psf/this-repo-does-not-exist-999",
        "bad-format-no-slash",
        "oluwadunsindavid/python-for-ai",
        "oluwadunsindavid/mojito_cocktails",
        "oluwadunsindavid/github-repo-and-ai-ecosystem-tracker-cli",
    ]

    analysis_result = analyzer.analyze_repos(sample_targets)

    json_file = exporter.export_to_json(analysis_result)
    csv_file = exporter.export_to_csv(analysis_result)

    print("JSON exported to", json_file)
    print("CSV exported to", csv_file)
