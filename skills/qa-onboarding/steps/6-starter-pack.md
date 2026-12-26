# Step 6: Starter pack

Read the other files in `qa-memory/` and write `starter-pack.md`: about two pages, with links to the others. Unless a source says that an environment cannot reach real customers, payments or messages, every test in the pack stops before that point.

1. **The product in one paragraph**, in plain words.
2. **What to test first:** the 3 to 5 riskiest areas, including high-harm ones without bugs. Rank by harm to users (money, lost data, security, a blocked main task), then by likelihood (current sprint or release, open or repeated bugs, no test found). For each:
   - **Harm** and its source: a document, the user, or "guess" for the lead to confirm.
   - **Likely because:** the evidence.
   - **Try:** one test. For a manual tester, steps in the product with an expected result, not code.
3. **How we work:** where bugs and test cases go, what the statuses mean, a short bug report template in this team's style, and which role triages and retests. Then **from ticket to users**: stages, how often, what must pass, what QA checks, which role approves, and how a bad release or urgent fix is handled, each with a source.
4. **Where and how to test.** Answer each or add a question:
   - Environments: address, deployed version, and whether tests reach real customers, payments or messages.
   - How to get accounts and test data.
   - Supported browsers, devices or systems.
   - Commands to run the app and tests.
   - Where production problems show up.
5. **Questions for the team:** open questions, conflicts and things not found, each with the role likely to know.
6. **First-week plan:** one realistic goal a day for the role in `config.md`, with:
   - **One real ticket**, open or waiting for a retest: its key, what is unclear, and three checks tied to its acceptance criteria. Read it in Jira, or ask the user to retell it without customer data. If criteria are missing, say so and never write them. Then, or without a ticket, use a rule or bug from the memory.
   - **One small contribution:** a missing regression test (automation) or an exploratory session with notes (manual).
7. **What this is based on:** date, commit, steps skipped or waiting, and what was not read.
