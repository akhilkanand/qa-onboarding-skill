# Step 2: Documents

1. Ask for the folder with their documents, or offer to create `qa-documents/` with a `.gitignore` containing `*`. Save the path in `config.md`. Suggest what helps: test environments, how to get test accounts, how to report a bug, requirements, manuals, test plans, release notes, onboarding slides.
2. If their own folder is inside a git repository, warn them that the files could be committed.
3. List the files and read each one. If you cannot open a format, say so and ask for a PDF or text version. Read long files in parts, and note the page with each rule.
4. With more than about 20 files, show the list and ask which to read first.

Save `documents.md`:

- For each document: file name, date or version if it has one, three to five lines on what a tester needs from it, and whether it looks out of date.
- **Glossary**: product terms and abbreviations, each with its source.
- **Rules to test**: concrete expected behaviour, such as limits, formats and permissions, each with its source.
- **Where to test**: each environment's address, purpose and difference from production, test accounts by role, and test data.
- **Outside rules**: laws, contracts or standards that a document says apply, with the checks or evidence QA needs. Never decide that one applies or is met. Unless answered, add an open question: "Which outside rules affect our testing, and which test data may we use?"
- **Conflicts**: where documents disagree.
