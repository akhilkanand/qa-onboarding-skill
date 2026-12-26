# Starter pack: Apache Commons CSV

> Example output. The code and commits are real. The tickets and team documents (testing-policy.md, import-export-requirements.md, R1 to R5) are made up.

## The product
A Java library that other programs use to read and write CSV files, including the variants used by Excel and common databases. It has no screen, so testing means calling the code with different input and checking the result.

## What to test first

No document states the harm, and the user was not asked in this example. Every harm below is a guess for the product owner to confirm.

1. **Writing a file and reading it back.** Harm: users' data changes without an error (guess). Likely: CSV-326 broke requirement R1.
   *Try:* write empty text, a missing value, quotes and line breaks, both as strings and from a `Reader`. Read them back and compare.
2. **Windows.** Harm: failures reach Windows users unnoticed (guess). Likely: CI runs only on Ubuntu and macOS, and three tests failed on Windows until 25 December 2026, according to commit `eacaaee3`.
   *Try:* run the full test suite on Windows and note any failures.
3. **Format settings that affect each other.** Harm: wrong output without an error (guess). Likely: `CSVFormat.java` has the most bugs, four (CSV-321, CSV-322, CSV-326, CSV-328).
   *Try:* set the quote character and null text in both orders. The output should be the same.
4. **Byte positions with unusual characters.** Harm: only programs that use positions are affected (guess). Likely: three of the 13 matched bugs (CSV-323, CSV-325, CSV-329), but the fixes added tests.
   *Try:* read a file with emoji in the values and the delimiter, starting from an offset. Check the byte position of every record.

## How we work
- Bugs are in the Jira project CSV. "Resolved" means merged, and "Closed" means checked by QA in a release candidate (testing-policy.md).
- Every fix needs a regression test (testing-policy.md). For 12 of the 13 matched bugs, the commits change code and a test. CSV-334 matched only a test commit.
- Manual test cases, a bug report template, and who triages: not found.

**From ticket to users**
- **Stages:** commit or pull request to `master`, release candidate, release (commits and Git tags). QA checks the candidate (testing-policy.md).
- **How often:** the documents say a candidate comes monthly or every two weeks. The Git tags show five releases from May 2024 to July 2025, and none since.
- **What must pass:** CI runs `mvn` on every pull request. Whether a failure blocks the merge: not found.
- **What QA checks:** bugs of priority Major or higher, on Windows and Linux (testing-policy.md).
- **Who approves, and how a bad release or urgent fix is handled:** not found.

## Where and how to test
- It is a library, so there is no test environment, deployed version or test account, and tests cannot reach customers or payments. Test on Windows and Linux, as the policy asks.
- Where to get a release candidate, and where problems found by users show up: not found.
- Run everything: `mvn`
- Run one test class: `mvn test -Dtest=CSVParserTest` (usual Maven command, not yet tried here)

## Questions for the team
- **QA lead:** how often do release candidates come out? The policy says monthly, the requirements say every two weeks, and the tags match neither.
- **QA lead:** which outside rules affect our testing, and which test data may we use?
- **QA lead:** where are manual test cases kept, and who checks Windows today?
- **QA lead:** what should a bug report contain, and who triages, retests and closes it?
- **Release manager:** where can QA get a release candidate, who approves a release, and what happens when one is bad?
- **Developers:** does a failed CI run block a merge, can we add Windows, and how do we learn about bugs found after a release?
- **Product owner:** are the harms above right?
- **Product owner:** which repository has the import and export pages from CSV-9001 and CSV-9002?

## First week
- **Day 1:** build the project and run all tests. Get access to Confluence.
- **Day 2:** read `CSVParserTest` and `CSVPrinterTest`, then change one test and watch it fail.
- **Day 3:** practise on rule R3, because the export has no open ticket. Check that a limit of 2 returns 2 rows, that it still does when record numbers start higher (CSV-327), and that 0 means no limit. R3 does not mention 0, but a comment in `CSVFormat.java` does.
- **Day 4:** write the round-trip test from point 1.
- **Day 5:** run the suite on Windows, and share the results and the questions above.

## What this is based on
26 December 2026, commit `9b5eaf2a`. Confluence is waiting for access, Jira came from an export, and no tests were run. More detail: [documents](documents.md), [Jira](jira-confluence.md), [code](code.md), [bug history](bug-history.md).
