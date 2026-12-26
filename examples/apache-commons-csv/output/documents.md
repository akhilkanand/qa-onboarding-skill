# Documents

> Example output. The code, commits and tags are real. The tickets and team documents are made up.

- **testing-policy.md** (version 3, March 2026): when a fix needs a test, what "Resolved" and "Closed" mean, and which bugs QA checks on Windows and Linux.
- **import-export-requirements.md** (version 1.2, January 2026): five numbered requirements. Older than the policy.

## Glossary
- **Release candidate:** the build where QA checks fixes before a bug is closed (testing-policy.md).
- **Delimiter:** the text between two values. It can be longer than one character (import-export-requirements.md, R4).

## Rules to test
- A file written and read back gives the same values, including empty text and missing values (R1).
- An empty file is accepted and reports line 0 (R2).
- A row limit counts returned rows, not skipped rows (R3).
- Every bug fix has a regression test before it is merged (testing-policy.md).
- QA checks bugs of priority Major or higher on Windows and Linux (testing-policy.md).

## Where to test
Not applicable, it is a library. QA checks release candidates (testing-policy.md). Where to get one: not found.

## Outside rules
Neither document names one. Question for the lead: which outside rules affect our testing, and which test data may we use?

## Conflicts
- Release candidates come out on the first Monday of the month (testing-policy.md) or every two weeks (R5).
