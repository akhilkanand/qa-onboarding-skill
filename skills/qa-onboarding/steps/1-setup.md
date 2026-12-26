# Step 1: Setup

1. Ask this first, before you read any company file:
   "This sends company code, documents and tickets to the AI provider behind this tool. Does your company allow that?"
   If the answer is no or not sure, stop. Suggest asking their lead or IT, and offer to continue later.
2. Create `qa-memory/` with a `.gitignore` containing `*`, so the memory is never committed.
3. Ask, one at a time:
   - What is the product, and which part will you test?
   - What is your role: manual, automation or both? How much do you know about this kind of product?
   - Where is the development repository: a local folder or a URL?
   - Where are the automated tests: in the same repository, in another one, or nowhere yet?
4. For each repository:
   - Local folder: check that it is a git repository, run `git fetch`, and say how many commits the checkout is behind its upstream. Do not pull. Let the user decide.
   - URL: ask where to clone it, then clone with full history, because step 5 needs it.
   - If a local copy is shallow (`git rev-parse --is-shallow-repository`), say that bug history will be incomplete and offer `git fetch --unshallow`.

Save `config.md`:

```markdown
# QA onboarding

- Company allows AI on this material: yes, confirmed by the user on <date>
- Product and area:
- Role and experience:
- Development repository: <path>, branch, commit
- Test repository: <path>, "same" or "none"
- Documents folder:
- Jira: site, projects, where bugs are, where test cases are
- Confluence: spaces

## Steps
- [x] 1. Setup (<date>)
- [ ] 2. Documents
- [ ] 3. Jira and Confluence
- [ ] 4. Code
- [ ] 5. Bug history
- [ ] 6. Starter pack

## Open questions
```
