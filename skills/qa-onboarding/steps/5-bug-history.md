# Step 5: Bug history

1. Use `qa-memory/resolved-bugs.csv` from step 3.
   **No bug list?** Use the commits' keys (on Windows, in Git Bash): `git -C "<development repository>" log --format=%B <ref> | grep -oiE '\b<PROJECT>-[0-9]+' > qa-memory/ticket-keys.txt`, and pass it as `--bugs`. Not all are bugs: say "most changed by tickets", ignore the match rate.
2. Run the script. It needs Python 3.9 and Git 2.31 or later. `<skill folder>` contains `SKILL.md`.

   ```bash
   python3 "<skill folder>/scripts/bug_history.py" --repo "<development repository>" --ref <ref> --bugs qa-memory/resolved-bugs.csv --out qa-memory/bug-commits.md
   ```

   Search `bug-commits.md` by ticket, do not read it all. With several repositories, run it for each with its own `--out`. A bug is unmatched only if none has it.
3. If the match rate is under 50%, first check for a wrong branch or project key, a shallow clone, or fixes in another repository. Only then say that commits often lack ticket numbers. Do not match by guessing. At zero, or without a repository, use the tickets alone: count bugs by component and look for patterns in the summaries.
4. **Tests in a separate repository:** run the script there too, with its own `--ref` and `--out`, and use only its list of matched tickets. For the bugs you study, also run `git -C "<test repository>" grep -liE '<PROJECT>[-_ ]?<number>([^0-9]|$)' <ref>`. Count only test files, not changelogs. Report "test found" or "no test names this ticket", and ignore the "Changed a test" column.
5. Pick the 5 to 10 most useful bugs: found after release (if a field, label or linked incident says so), high priority, recent, in files that break often. Read each change with `git show --diff-merges=first-parent <commit>` (merges show nothing without that option; if large, `--stat` first). Read the ticket's description, not its comments. Without Jira tools, ask the user once what went wrong in these bugs, without customer data. Write down what users saw, the cause, and what test would have caught it, or "not found".

Save `bug-history.md` with: bugs checked, match rate and period, files with the most bugs, patterns (one kind of input or component failing often), the bugs you studied, and matched bugs without a test change. Link to `bug-commits.md`.

A commit that mentions a ticket is not always its fix, so say "fix" only for commits you opened. "test only" means no product code changed. Leave out build files, translations and files that are gone from `<ref>`. These are places to look, not proof: a file may just be large, and a test may have existed already.
