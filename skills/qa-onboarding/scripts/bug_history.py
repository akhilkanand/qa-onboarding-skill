#!/usr/bin/env python3
"""Match resolved bugs to the commits that mention them. Only reads the repository."""
import argparse
import csv
import io
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

# Nearly every fix edits these, so they say nothing about where bugs are.
NOISE = re.compile(r"(^|/)(change(s|log)|history|news|release[-_]?notes)\b([^/]*\.(md|txt|rst|adoc|xml|vm)|[^/.]*)$"
                   r"|[.-]lock(\.\w+)?$", re.I)
TEST = re.compile(r"(^|/)(tests?|specs?|__tests__|e2e|cypress)/|[._-](test|spec|cy)\.|(^|/)test_|Tests?\.\w+$|_test\.\w+$")

KEY_COLUMNS = {"issue key", "work item key", "key"}
DETAILS = "## Commits that mention each bug"


def read_bugs(path):
    """Return {key: summary} from a CSV with a ticket key column, or from any text that contains keys."""
    raw = Path(path).read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1252", errors="replace")  # a CSV saved again by Excel
    if Path(path).suffix.lower() != ".csv":
        return dict.fromkeys(re.findall(r"\b[A-Z][A-Z0-9_]*-\d+\b", text.upper()), "")
    header = text.split("\n", 1)[0]
    rows = csv.DictReader(io.StringIO(text, newline=""), delimiter=max(",;\t", key=header.count))
    names = rows.fieldnames or []
    column = next((name for name in names if name.strip().lower() in KEY_COLUMNS), None)
    if column is None:
        raise SystemExit(f"{path} has no 'Issue key' column. Rename the ticket key column in a copy. Found: {names}")
    return {row[column].strip().upper(): row.get("Summary") or "" for row in rows if (row[column] or "").strip()}


def read_commits(repo, ref="HEAD"):
    """Yield (hash, date, message, files, is merge) for each commit, newest first. Files have their newest name."""
    log = subprocess.run(
        ["git", "-C", repo, "-c", "core.quotepath=off", "log", "--name-status", "-M",
         "--diff-merges=first-parent", "--format=%x1e%h%x1f%cs%x1f%P%x1f%B%x1f", "--end-of-options", ref, "--"],
        stdout=subprocess.PIPE, encoding="utf-8", errors="replace",
    )
    if log.returncode:
        raise SystemExit("git log failed. See git's message above.")
    renamed = {}
    for entry in log.stdout.split("\x1e")[1:]:
        commit, date, parents, message, changes = entry.split("\x1f")
        merge = " " in parents
        if merge:
            # "Merge main into PROJ-1" brings in everyone's work, so ignore the target branch.
            message = re.sub(r"^(.*?) into .*", r"\1", message)
        files = []
        for line in filter(None, changes.splitlines()):
            status, name, *new = line.split("\t")
            if status[0] == "R":
                renamed[name] = renamed.get(new[0], new[0])
            files.append(renamed.get(name, name))
        yield commit, date, message, files, merge


def match(bugs, commits):
    """Return {key: [(hash, date, files)]} for bugs named in a commit message."""
    projects = "|".join({re.escape(key.rpartition("-")[0]) for key in bugs})
    # Not \b: branch names such as fix/AB-1_login put an underscore right after the key.
    tickets = re.compile(rf"(?<![A-Z0-9])(?:{projects})-\d+")
    found = [(commit, date, files, merge, dict.fromkeys(tickets.findall(message.upper())))
             for commit, date, message, files, merge in commits]
    # A release merge names many tickets and repeats all their files. Use its files only for tickets without a commit.
    own = {key for *_, merge, keys in found if not merge or len(keys) == 1 for key in keys}
    fixes = defaultdict(list)
    for commit, date, files, merge, keys in found:
        for key in keys:
            if key in bugs:
                repeated = merge and len(keys) > 1 and key in own
                fixes[key].append((commit, date, [] if repeated else files))
    return fixes


def cell(text):
    # Also show HTML comments and image links as text, so nothing in a ticket is hidden or loaded.
    return text.replace("|", "\\|").replace("\n", " ").replace("<", "&lt;").replace("![", "!\\[")


def is_code(name):
    return not TEST.search(name) and not NOISE.search(name)


def ticket_list(keys):
    more = f" and {len(keys) - 10} more" if len(keys) > 10 else ""
    return ", ".join(list(keys)[:10]) + more


def report(bugs, fixes, top):
    by_file = defaultdict(dict)  # not sets: they would lose the order, newest ticket first
    for key, commits in fixes.items():
        for _, _, files in commits:
            for name in files:
                if is_code(name):
                    by_file[name][key] = True
    ranked = sorted(by_file.items(), key=lambda item: (-len(item[1]), item[0]))[:top]

    rate = 100 * len(fixes) // len(bugs)
    lines = [f"Matched {len(fixes)} of {len(bugs)} bugs to commits ({rate}%).", ""]
    lines += ["## Files with the most bugs", "", "| Bugs | File | Tickets |", "|---|---|---|"]
    lines += [f"| {len(keys)} | {cell(name)} | {ticket_list(keys)} |" for name, keys in ranked]
    lines += ["", DETAILS, "", "| Ticket | Summary | Commits | Last commit | Changed a test |", "|---|---|---|---|---|"]
    for key in bugs:
        if key in fixes:
            commits = fixes[key]
            names = [name for _, _, files in commits for name in files]
            tested = "no" if not any(map(TEST.search, names)) else "yes" if any(map(is_code, names)) else "test only"
            hashes = ", ".join(commit for commit, _, _ in commits)
            lines.append(f"| {key} | {cell(bugs[key])} | {hashes} | {commits[0][1]} | {tested} |")
    missing = [key for key in bugs if key not in fixes]
    lines += ["", "## Not found in any commit", "", ", ".join(missing) or "None"]
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows would use an encoding that cannot print every summary
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="path to the development repository")
    parser.add_argument("--bugs", required=True, help="CSV with an 'Issue key' column, or a text file of keys")
    parser.add_argument("--ref", default="HEAD", help="branch to read, such as origin/main")
    parser.add_argument("--out", help="save the full report here and print only the start of it")
    parser.add_argument("--top", type=int, default=15, help="how many files to list")
    args = parser.parse_args()
    bugs = read_bugs(args.bugs)
    if not bugs:
        raise SystemExit(f"{args.bugs} contains no ticket keys")
    commits = list(read_commits(args.repo, args.ref))
    text = f"Read {args.ref}, last commit {commits[0][0]} from {commits[0][1]}.\n"
    text += report(bugs, match(bugs, commits), args.top)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
        text = text.split(DETAILS)[0] + f"Full report: {args.out}"
    print(text)
