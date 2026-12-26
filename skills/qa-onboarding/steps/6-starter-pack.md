# Step 6: Starter pack

Read the other files in `qa-memory/` and write `starter-pack.md`: about two pages, with links to the others for detail.

1. **The product in one paragraph**, in plain words.
2. **What to test first:** the 3 to 5 riskiest areas. Rank by harm to users first (money, lost data, security, a blocked main task), then by likelihood (current sprint or release, open bugs, repeated bugs, no test found). Include a high-harm area even without bugs. For each, give the harm with its source (a document, the user, or "guess" for the lead to confirm), why it is likely to fail, and one test to try. For a manual tester, write steps in the product with an expected result, not code.
3. **How we work:** where bugs and test cases go, what the statuses mean, a short bug report template in this team's style, and which role triages and retests. Then **from ticket to users**: stages, how often, what must pass, what QA checks, which role approves, and how a bad release or urgent fix is handled, each with a source.
4. **Where and how to test:** environments, their addresses, whether a test there can reach real customers, payments or messages (if unknown, suggest none that does), how to see the deployed version and get test accounts and data, supported browsers, devices or systems, the commands to run the app and tests, and where production problems show up. Add each missing item to the questions.
5. **Questions for the team:** open questions, conflicts and things not found, each with the role likely to know.
6. **First-week plan:** one realistic goal a day, using the role from `config.md`. Give one day to a real ticket, open or waiting for a retest: its key, what is unclear, and three checks tied to its acceptance criteria. Read it in Jira, or ask the user to open it. Never write missing criteria. Without a ticket, use a rule from `documents.md`. Include one small contribution: a missing regression test (automation) or an exploratory session with notes (manual).
7. **What this is based on:** the date, the commit, steps skipped or waiting, and what was not read.
