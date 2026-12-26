#!/usr/bin/env python3
"""Match resolved bugs to the commits that mention them. Only reads the repository."""
import argparse
import csv
import re
import subprocess
from collections import defaultdict
from pathlib import Path

# Nearly every fix edits these, so they say nothing about where bugs are.
NOISE = re.compile(r"(^|/)(change(s|log)|history|release[-_]?notes)\b[^/]*$|[.-]lock(\.\w+)?$", re.I)
TEST = re.compile(r"(^|/)(tests?|specs?|__tests__|e2e|cypress)/|[._-](test|spec|cy)\.|(^|/)test_|Tests?\.\w+$|_test\.\w+$")


def read_bugs(path):
    """Return {key: summary} from a CSV with an 'Issue key' column, or from one key per line."""
    with open(path, encoding="utf-8-sig", newline="") as file:
        if Path(path).suffix.lower() != ".csv":
            return {line.strip().upper(): "" for line in file if line.strip()}
        rows = csv.DictReader(file)
        if "Issue key" not in (rows.fieldnames or []):
            raise SystemExit(f"{path} has no 'Issue key' column. Found: {rows.fieldnames}")
        return {row["Issue key"].strip().upper(): row.get("Summary") or "" for row in rows if row["Issue key"]}


def read_commits(repo):
    """Yield (hash, date, message, files) for each commit, newest first."""
    log = subprocess.run(
        ["git", "-C", repo, "-c", "core.quotepath=off", "log", "--name-only",
         "--diff-merges=first-parent", "--format=%x1e%h%x1f%cs%x1f%P%x1f%B%x1f"],
        check=True, capture_output=True, encoding="utf-8", errors="replace",
    ).stdout
    for entry in log.split("\x1e")[1:]:
        commit, date, parents, message, files = entry.split("\x1f")
        if " " in parents:
            # "Merge main into PROJ-1" brings in everyone's work, so ignore the target branch.
            message = message.split(" into ")[0]
        yield commit, date, message, [name for name in files.splitlines() if name]


def match(bugs, commits):
    """Return {key: [(hash, date, files)]} for bugs named in a commit message."""
    # Not \b: branch names such as fix/AB-1_login put an underscore right after the key.
    keys = re.compile(rf"(?<![A-Z0-9])(?:{'|'.join(map(re.escape, bugs))})(?!\d)")
    fixes = defaultdict(list)
    for commit, date, message, files in commits:
        for key in set(keys.findall(message.upper())):
            fixes[key].append((commit, date, files))
    return fixes


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def report(bugs, fixes, top):
    by_file = defaultdict(set)
    for key, commits in fixes.items():
        for _, _, files in commits:
            for name in files:
                if not TEST.search(name) and not NOISE.search(name):
                    by_file[name].add(key)
    ranked = sorted(by_file.items(), key=lambda item: (-len(item[1]), item[0]))[:top]

    rate = 100 * len(fixes) // len(bugs)
    lines = [f"Matched {len(fixes)} of {len(bugs)} bugs to commits ({rate}%).", ""]
    lines += ["## Files with the most bugs", "", "| Bugs | File | Tickets |", "|---|---|---|"]
    lines += [f"| {len(keys)} | {cell(name)} | {', '.join(sorted(keys))} |" for name, keys in ranked]
    lines += ["", "## Fixes", "", "| Ticket | Summary | Commits | Last commit | Changed a test |", "|---|---|---|---|---|"]
    for key in bugs:
        if key in fixes:
            commits = fixes[key]
            tested = any(TEST.search(name) for _, _, files in commits for name in files)
            hashes = ", ".join(commit for commit, _, _ in commits)
            lines.append(f"| {key} | {cell(bugs[key])} | {hashes} | {commits[0][1]} | {'yes' if tested else 'no'} |")
    missing = [key for key in bugs if key not in fixes]
    lines += ["", "## Not found in any commit", "", ", ".join(missing) or "None"]
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="path to the development repository")
    parser.add_argument("--bugs", required=True, help="CSV with an 'Issue key' column, or a text file of keys")
    parser.add_argument("--top", type=int, default=15, help="how many files to list")
    args = parser.parse_args()
    bugs = read_bugs(args.bugs)
    if not bugs:
        raise SystemExit(f"{args.bugs} contains no ticket keys")
    print(report(bugs, match(bugs, read_commits(args.repo)), args.top))
