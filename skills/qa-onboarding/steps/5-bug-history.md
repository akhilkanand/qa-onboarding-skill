# Step 5: Bug history

Match resolved bugs to the commits that fixed them, to learn which parts break and why.

1. Use the bugs from step 3, `qa-memory/resolved-bugs.csv` or a Jira CSV export. Any CSV with an `Issue key` column works, and so does a text file with one key per line.
2. Run the script next to this skill (it needs Python 3.9 or later and only reads):

   ```bash
   python3 <skill folder>/scripts/bug_history.py --repo <development repository> --bugs qa-memory/resolved-bugs.csv
   ```

3. Check the match rate before you draw conclusions:
   - **Under 50%:** tell the user the results are weak, because the team often leaves ticket numbers out of commits. Do not match by guessing from similar words.
   - **Zero:** check that the project key and repository are right. If they are, skip to what the tickets alone can tell you.
4. For the 5 to 10 most useful bugs, read the ticket and the fix (`git show <commit>`). Prefer high priority, recent, and in files that break often. Write down what the user saw, the cause, and what test would have caught it.
5. Look for patterns, such as the same kind of input or the same component failing repeatedly.

Save `bug-history.md` with: bugs checked, match rate and period, files with the most bugs, patterns, the bugs you studied, and fixes that changed no test file.

A file with many bugs may just be large or changed often. A fix that changed no test may still be covered by a test that already existed. Present both as places to look, not as proof.
