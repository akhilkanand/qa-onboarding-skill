# Bug history

> Example output. The code, commits and tags are real. The tickets and team documents are made up.

15 resolved bugs from March to December 2026. The script matched 13 of them to commits on `origin/master` (86%). CSV-9001 and CSV-9002 name an import page and an export page, which are not in this repository.

## Files with the most bugs
- `CSVFormat.java`: 4 (CSV-328, CSV-326, CSV-322, CSV-321)
- `CSVParser.java`: 3 (CSV-330, CSV-327, CSV-325)
- `ExtendedBufferedReader.java`: 3 (CSV-332, CSV-329, CSV-323)

## Patterns
- **Byte positions:** three bugs with multi-byte characters or a starting offset (CSV-323, CSV-325, CSV-329).
- **Format settings that affect each other:** changing one left another out of date, or it was forgotten in a comparison (CSV-321, CSV-322, CSV-328).
- **Unusual delimiters:** longer than one character, or an emoji (CSV-324, CSV-329).

## Bugs studied
Found after release: not recorded, because the export has no such field. None of the commits for the 13 matched bugs is in a release tag, so users of 1.14.1 do not have these changes yet.

| Ticket | Cause in the fix | Test that would have caught it |
|---|---|---|
| CSV-333 (`db62b570`) | A failed flush stopped the close from running | Make the output fail on flush, then check it was closed |
| CSV-327 (`966b3851`) | The row limit used the record number, not the rows returned | Set a limit on a parser that starts at a later record number |
| CSV-329 (`1d89cd5f`) | Bytes were counted after the "last character" was updated, so the two halves of an emoji were not paired | Use an emoji as the delimiter and check the byte position |
| CSV-326 (`68b4b091`) | Text from a `Reader` had its quotes doubled, but not its escape characters | Write the same text as a string and from a `Reader`, then compare |
| CSV-324 (`2cded673`) | Text left from an earlier delimiter check completed half a delimiter | End a file halfway through a long delimiter |

## Matched bugs without a test change
None, but CSV-334 matched only `f6a6eab3`, which changes a test and no product code. Its fix was not identified. The commits for the other 12 bugs change both code and a test.

One commit can mislead: `6e558080` mentions CSV-328 but fixes a different problem with null text, five months later.

All commits for each ticket: [bug-commits.md](bug-commits.md).
