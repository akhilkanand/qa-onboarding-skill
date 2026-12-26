# Step 3: Jira and Confluence

## Connect

Check whether you have tools for Jira and Confluence.

- **Yes:** make one small read, such as listing projects, to prove the connection works.
- **No:** point the user to [Atlassian's setup guide](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/). They sign in through the browser, and an admin may have to approve it.
- **Not possible:** use exports, saved in the documents folder.
  - Jira: search for the bugs, then export the results as CSV.
  - Confluence: export the important pages as PDF or Word.

## Ask

- Which Jira project is yours?
- Where are bugs kept: the same project or another one? Which issue type?
- Where are test cases kept: Jira, a plugin such as Xray or Zephyr, another tool, or nowhere?
- Which Confluence spaces does the team use?

Offer what you can find, such as project names, instead of making them type.

## Read

1. **Workflow:** the statuses a bug goes through, and which ones mean fixed. Look at real tickets, because the names differ between teams.
2. **Current work:** open bugs by priority, and what is in the current sprint or release.
3. **Resolved bugs:** key, summary, priority, component and resolved date. Take the last 12 months unless the user wants another period. Leave out duplicates and "won't fix". Save them as `resolved-bugs.csv` in `qa-memory/`, with the headers `Issue key,Summary,Priority,Component,Resolved`. Fetch every page of results, and state the total.
4. **Test cases:** how many there are, how they are organised, and one typical example.
5. **Confluence:** pages on testing, releases, environments and architecture. Give titles and links, and summarise only the useful ones.

Save `jira-confluence.md` with those five sections, and add the projects and spaces to `config.md`.
