# Step 3: Jira and Confluence

## Connect

Check whether you have tools for Jira and Confluence.

- **Yes:** make one small read, such as listing projects.
- **No:** save progress in `config.md`, then point the user to [Atlassian's setup guide](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/). They sign in through the browser, and an admin may have to approve it. If the tools do not appear, ask them to restart this tool in the same folder and say "continue my QA onboarding". If approval takes days, use exports or let this step wait.
- **Not possible:** use exports.
  - Jira: search for the bugs, show only the columns Key, Summary, Priority, Component and Resolved, and export as CSV with **current fields**, not all fields. Save it as `qa-memory/resolved-bugs.csv`. Descriptions and comments often hold customer data. If the header row shows them, ask for a new export. Export the bugs that are not closed the same way, plus the Status column, as `qa-memory/open-bugs.csv`.
  - Confluence: export the important pages as PDF or Word into the documents folder.

## Ask

- Which Jira project is yours? Offer the names you can find.
- Where are bugs kept: the same project or another one? Which issue type?
- Where are test cases kept: Jira, a plugin such as Xray or Zephyr, another tool, or nowhere?
- Which Confluence spaces does the team use?

## Read

1. **Workflow:** the statuses a bug goes through, and which ones mean fixed. Check real tickets. From three to five good bugs, note what a report contains here, how severity and priority are used, and which role triages, retests and closes.
2. **Current work:** open bugs by priority, fixed bugs waiting for a retest, and what is in the current sprint or release.
3. **Resolved bugs:** take the last 12 months unless the user wants another period. Leave out duplicates and "won't fix". Request only these fields, and save them as `qa-memory/resolved-bugs.csv` with the headers `Issue key,Summary,Priority,Component,Resolved`. For more than about 100 bugs, give the user the JQL and ask for the export above instead of copying rows. Compare the number of rows with the total the user sees in Jira, or write "may be incomplete".
4. **Test cases:** how many there are, how they are organised, and one typical example.
5. **Confluence:** pages on testing, releases, environments, architecture and monitoring. Skip support tickets and incident reports: they often name people. List the titles, agree on about 20 at most, and summarise those with links.

Save `jira-confluence.md` with those five sections, and add the projects and spaces to `config.md`.
