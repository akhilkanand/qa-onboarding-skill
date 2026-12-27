# Step 2: Documents

1. Ask for the folder with their documents, or offer to create `qa-documents/` with a `.gitignore` containing `*`. Save the path in `config.md`. Suggest what helps: test environments, how to get test accounts, how to report a bug, requirements, manuals, test plans, release notes.
2. If their own folder is in a git repository, warn that the files could be committed.
3. Read each file. If you cannot open one, ask for a PDF or text version. Read long files in parts, and note the page with each rule.
4. With over 20 files, ask which to read first.

Save `documents.md`:

- For each document: name, date or version, three to five lines on what a tester needs, and whether it looks out of date.
- **Glossary**: product terms and abbreviations.
- **Rules to test**: concrete expected behaviour, such as limits, formats and permissions.
- **Where to test**: each environment's address, difference from production, whether tests reach real customers, payments or messages, how to see its version, test accounts by role, test data, and supported browsers or systems.
- **Releases and harm**: stages, how often, what must pass, approving role, urgent fixes, how production problems show up, and features called critical.
- **Outside rules**: laws, contracts or standards that a document names, as its claim, with the checks or evidence it asks for. Never decide that one applies or is met. Unless answered, add an open question: "Which outside rules affect our testing, and which test data may we use?"
- **Conflicts**: where documents disagree.
