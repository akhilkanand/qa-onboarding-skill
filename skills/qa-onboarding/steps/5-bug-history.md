# Step 5: Bug history

Match resolved bugs to commits, to learn which parts break and why.

1. Use `qa-memory/resolved-bugs.csv` from step 3. A text file that contains ticket keys works too.
   **No bug list?** Collect the keys that start with the project key from the commit messages (`git log --format=%B <branch>`) into `qa-memory/ticket-keys.txt`. These are not only bugs, so say "most changed by tickets" and ignore the match rate.
2. Run the script. It needs Python 3.9 and Git 2.31 or later. `<skill folder>` contains `SKILL.md`.

   ```bash
   python3 "<skill folder>/scripts/bug_history.py" --repo "<development repository>" --ref origin/<branch for fixes> --bugs qa-memory/resolved-bugs.csv --out qa-memory/bug-commits.md
   ```

   `--ref` reads the fetched branch, because the user's checkout may be old. It prints the match rate and top files. Search `bug-commits.md` for single tickets instead of reading it all. With several repositories, run it for each with its own `--out`. A bug is unmatched only if none has it.
3. Check the match rate before you draw conclusions. Under 50%, first check for a wrong branch or project key, a shallow clone, or fixes in another repository. Only then say that commits often lack ticket numbers and the results are weak. Do not match by guessing from similar words. At zero, use the tickets alone.
4. **Tests in a separate repository:** run the script there too, with its own `--out`, and use only its list of matched tickets. For the bugs you study, also run `git grep -iw <key>`. Report "test found" or "no test names this ticket", and ignore the "Changed a test" column.
5. For the 5 to 10 most useful bugs, read the ticket and the change. Prefer high priority, recent, and in files that break often. Use `git show --diff-merges=first-parent <commit>`, because merges show nothing without that option. Add `--stat` first if the change may be large. Write down what the user saw, the cause, and what test would have caught it. If you did not see the ticket or the code change, write "not found".
6. Look for patterns, such as the same kind of input or the same component failing repeatedly.

Save `bug-history.md` with: bugs checked, match rate and period, files with the most bugs, patterns, the bugs you studied, and matched bugs without a test change. Link to `bug-commits.md` instead of copying it.

A commit that mentions a ticket is not always its fix, so say "fix" only for commits you opened. "test only" means no product code changed. Leave out files that no longer exist. A file with many bugs may just be large, and a test may have existed already. Present these as places to look, not as proof.
