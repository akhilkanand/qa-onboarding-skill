# QA onboarding skill

[![tests](https://github.com/akhilkanand/qa-onboarding-skill/actions/workflows/tests.yml/badge.svg)](https://github.com/akhilkanand/qa-onboarding-skill/actions/workflows/tests.yml)

A skill for AI coding agents that helps a new QA engineer get started on a team. It asks for the code, documents, Jira and Confluence, then works out what the product does, which parts break most, and what to test first.

**See a result:** [a starter pack for Apache Commons CSV](examples/apache-commons-csv/output/starter-pack.md), made from its real code and commits with made-up tickets.

**For a manual tester:** [a starter pack for an online shop](examples/made-up-web-shop/output/starter-pack.md), without code access. Everything in it is made up.

## How it works

| Step | It asks for | You get |
|---|---|---|
| 1. Setup | Product, your role, code and test repositories, test environments | A saved setup, so you can stop and continue later |
| 2. Documents | A folder with your documents | Summaries, a glossary and rules to test |
| 3. Jira and Confluence | Access or exports, and your projects | Bug workflow, current work and resolved bugs |
| 4. Code | Nothing | A map of features, how to run them, and existing tests |
| 5. Bug history | Without Jira: what went wrong in a few bugs | Resolved bugs matched to commits, and the files that break most |
| 6. Starter pack | Without Jira: the details of one ticket | What to test first, questions for the team, and a first-week plan |

Everything is saved in a `qa-memory/` folder that you can read and correct. Later sessions can use it to answer questions.

## Install

The skill uses the `SKILL.md` format. Clone this repository, then copy the skill to your tool's folder:

```bash
git clone https://github.com/akhilkanand/qa-onboarding-skill.git
cd qa-onboarding-skill
```

Claude Code:

```bash
mkdir -p ~/.claude/skills && cp -R skills/qa-onboarding ~/.claude/skills/
```

Cursor and Codex:

```bash
mkdir -p ~/.agents/skills && cp -R skills/qa-onboarding ~/.agents/skills/
```

You also need Git 2.31 or later, and Python 3.9 or later for step 5.

## Use

Start your tool in an empty folder, not inside the product's repository, and write:

> I'm a new QA on this team. Help me get started.

If the skill does not start, name it: "Use the qa-onboarding skill." In Codex, write `$qa-onboarding`. To continue later, open your tool in the same folder.

To give it Jira and Confluence access, follow [Atlassian's setup guide](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/). Without access, start anyway: it tells you which columns to export from Jira.

## Before you use it at work

- **Ask whether you may, with the account you use.** Your company's code, documents and tickets go to the AI provider behind your tool, and a personal account can have different rules on training and storage. The skill asks about this first and stops if the answer is no.
- **It is told to only read** Jira, Confluence and your code. These are instructions to an AI, not a technical lock. To enforce it, an Atlassian admin can [turn off Write for the MCP server](https://support.atlassian.com/security-and-access-policies/docs/configure-atlassian-mcp-server-permissions/), which affects the whole organisation. Otherwise, refuse any create, edit or comment action your tool asks you to approve.
- **It never asks for passwords or tokens.** You sign in to Atlassian in your browser.
- **The memory is saved as files on your computer.** Git ignores `qa-memory/`, but cloud sync does not, so do not start in a synced folder such as iCloud Drive or OneDrive. Your AI provider sees the memory again when a session reads it. Delete it, with any documents and clones, when you leave the team.

## Limits

- Bug history depends on ticket numbers such as `PROJ-123` in commit messages or merged branch names. The skill reports how many it could match.
- "No test found" means no matching test file was found. It is not measured coverage.
- Not tested yet: a full session in any tool, and a live Jira or Confluence connection. Both examples use made-up tickets from exports.

## Tests

The script that matches bugs to commits has its own tests:

```bash
python3 -m unittest discover tests
```
