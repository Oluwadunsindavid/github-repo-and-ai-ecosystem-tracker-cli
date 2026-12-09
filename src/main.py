# Entry point (CLI menu & orchestrartion)
# Created a parse_args() function using argparse.ArgumentParser:
import argparse
import os

from analyzer import RepoAnalyzer
from client import GitHubClient
from exporter import ReportExporter


def parse_args():
    parser = argparse.ArgumentParser(
        description="GitHub Repo and AI Ecosystem Tracker CLI"
    )
    parser.add_argument(
        "targets",
        nargs="+",
        help="One or more GitHub repositories in 'owner/repo' format.",
    )
    parser.add_argument(
        "--output-dir",
        "-o",
        default="reports",
        help="Directory to save JSON and CSV reports (default: reports).",
    )
    # Added optional CLI convenience flags, specifically --json-file and --csv-file for custom filenames, plus --token so users can pass a GitHub personal access token directly on the command line or fall back to GITHUB_TOKEN
    parser.add_argument(
        "--json-file",
        default="repo_report.json",
        help="JSON output filename inside the output directory (default: repo_report.json).",
    )
    parser.add_argument(
        "--csv-file",
        default="repo_report.csv",
        help="CSV output filename inside the output directory (default: repo_report.csv).",
    )
    parser.add_argument(
        "--token",
        default=None,
        help="GitHub personal access token (or set GITHUB_TOKEN in the environment).",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    # import the pipelines
    token = args.token or os.getenv("GITHUB_TOKEN")
    client = GitHubClient(token=token)
    analyzer = RepoAnalyzer(client)
    exporter = ReportExporter(output_dir=args.output_dir)

    # analyze and export
    analysis_result = analyzer.analyze_repos(args.targets)
    json_path = exporter.export_to_json(analysis_result, filename=args.json_file)
    csv_path = exporter.export_to_csv(analysis_result, filename=args.csv_file)

    print(f"Analyzed {len(analysis_result['repos'])} repositories.")
    print("Failed targets:", analysis_result["failed"])
    print("JSON report:", json_path)
    print("CSV report:", csv_path)


# ENTRY GAURD
if __name__ == "__main__":
    main()
