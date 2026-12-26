# QA onboarding skill

[![tests](https://github.com/akhilkanand/qa-onboarding-skill/actions/workflows/tests.yml/badge.svg)](https://github.com/akhilkanand/qa-onboarding-skill/actions/workflows/tests.yml)

A skill for AI coding agents that helps a new QA engineer get started on a team. It asks for the code, documents, Jira and Confluence, then works out what the product does, which parts break most, and what to test first.

**See a result:** [a starter pack for Apache Commons CSV](examples/apache-commons-csv/output/starter-pack.md), made from its real code and commits with made-up tickets.

## How it works

| Step | It asks for | You get |
|---|---|---|
| 1. Setup | Product, your role, code and test repositories | A saved setup, so you can stop and continue later |
| 2. Documents | A folder with your documents | Summaries, a glossary and rules to test |
| 3. Jira and Confluence | Access or exports, and your projects | Bug workflow, current work and resolved bugs |
| 4. Code | Nothing | A map of features, how to run them, and existing tests |
| 5. Bug history | Nothing | Resolved bugs matched to their fixes, and the files that break most |
| 6. Starter pack | Nothing | What to test first, questions for the team, and a first-week plan |

Everything is saved as Markdown in a `qa-memory/` folder that you can read and correct. Later sessions can use it to answer questions.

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

Cursor:

```bash
mkdir -p ~/.cursor/skills && cp -R skills/qa-onboarding ~/.cursor/skills/
```

Codex:

```bash
mkdir -p ~/.agents/skills && cp -R skills/qa-onboarding ~/.agents/skills/
```

You also need Git, and Python 3.9 or later for step 5.

## Use

Start your tool in an empty folder, not inside the product's repository, and write:

> I'm a new QA on this team. Help me get started.

To give it Jira and Confluence access, follow [Atlassian's setup guide](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/). Without access, export your bugs from Jira as CSV and it uses those.

## Before you use it at work

- **Ask whether you may.** Your company's code, documents and tickets go to the AI provider behind your tool. The skill asks about this first and stops if the answer is no.
- **It is told to only read** Jira, Confluence and your code. These are instructions to an AI, not a technical lock, so also give it read-only access where you can.
- **It never asks for passwords or tokens.** You sign in to Atlassian in your browser.
- **The memory stays on your computer.** `qa-memory/` tells Git to ignore it.

## Limits

- Bug history depends on ticket numbers such as `PROJ-123` in commit messages or merged branch names. The skill reports how many it could match.
- "No test found" means no matching test file was found. It is not measured coverage.
- The example used exported tickets. A live Jira and Confluence connection has not been tested yet.

## Tests

The script that matches bugs to commits has its own tests:

```bash
python3 -m unittest discover tests
```
