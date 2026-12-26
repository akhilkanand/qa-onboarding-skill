# Starter pack: Apache Commons CSV

> Example output. The code and commits are real. The tickets and team documents are made up.

## The product
A Java library that other programs use to read and write CSV files, including the variants used by Excel and common databases. It has no screen, so testing means calling the code with different input and checking the result.

## What to test first

1. **Byte positions with unusual characters.** Three of the 13 matched bugs were here (CSV-323, CSV-325, CSV-329).
   *Try:* read a file with emoji in the values and the delimiter, starting from an offset. Check the byte position of every record.
2. **Format settings that affect each other.** `CSVFormat.java` has the most bugs, four (CSV-321, CSV-322, CSV-326, CSV-328).
   *Try:* set the quote character and null text in both orders. The output should be the same.
3. **Writing a file and reading it back.** This is requirement R1, and CSV-326 broke it.
   *Try:* write empty text, a missing value, quotes and line breaks, both as strings and from a `Reader`. Read them back and compare.
4. **Windows.** The policy asks QA to check it, but CI runs only on Ubuntu and macOS.
   *Try:* run the full test suite on Windows and note any failures.

## How we work
- Bugs are in the Jira project CSV. "Resolved" means merged, and "Closed" means checked by QA in a release candidate.
- Every fix needs a regression test. All 13 matched fixes changed a test.
- Manual test cases: not found.

## Commands you need
- Run everything: `mvn`
- Run one test class: `mvn test -Dtest=CSVParserTest` (usual Maven command, not yet tried here)

## Questions for the team
- **QA lead:** do release candidates come out monthly or every two weeks? The policy and the requirements disagree.
- **QA lead:** where are manual test cases kept, and who checks Windows today?
- **Developers:** can we add Windows to CI?
- **Product owner:** which repository has the import and export pages from CSV-9001 and CSV-9002?

## First week
- **Day 1:** build the project and run all tests. Get access to Confluence.
- **Day 2:** read `CSVParserTest` and `CSVPrinterTest`, then change one test and watch it fail.
- **Day 3:** reproduce CSV-324 by running its test against the code from before the fix.
- **Day 4:** write the round-trip test from point 3.
- **Day 5:** run the suite on Windows, and share the results and the questions above.

## What this is based on
26 December 2026, commit `9b5eaf2a`. Confluence was skipped, Jira came from an export, and no tests were run. More detail: [documents](documents.md), [Jira](jira-confluence.md), [code](code.md), [bug history](bug-history.md).
