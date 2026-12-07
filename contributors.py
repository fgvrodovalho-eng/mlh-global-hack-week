"""Summarize author counts from a local Git repository."""
import argparse
import subprocess
from collections import Counter
from pathlib import Path


def summarize(repo):
    result = subprocess.run(
        ["git", "-C", str(repo), "log", "--no-merges", "--format=%aN", "HEAD"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    )
    return Counter(result.stdout.splitlines())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path, nargs="?", default=Path("."))
    args = parser.parse_args()
    try:
        authors = summarize(args.repository)
    except (subprocess.CalledProcessError, OSError) as error:
        parser.exit(2, f"Cannot read repository history: {error}\n")
    for name, count in sorted(authors.items(), key=lambda item: (-item[1], item[0])):
        print(f"{count:4}  {name}")
