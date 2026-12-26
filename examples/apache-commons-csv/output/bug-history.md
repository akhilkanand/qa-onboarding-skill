# Bug history

15 resolved bugs from March to December 2026. The script matched 13 of them to commits (86%). CSV-9001 and CSV-9002 name an import page and an export page, which are not in this repository.

## Patterns
- **Byte positions:** three bugs with multi-byte characters or a starting offset (CSV-323, CSV-325, CSV-329).
- **Format settings that affect each other:** changing one left another out of date, or it was forgotten in a comparison (CSV-321, CSV-322, CSV-328).
- **Unusual delimiters:** longer than one character, or an emoji (CSV-324, CSV-329).

## Bugs studied
| Ticket | Cause in the fix | Test that would have caught it |
|---|---|---|
| CSV-333 (`db62b570`) | A failed flush stopped the close from running | Make the output fail on flush, then check it was closed |
| CSV-327 (`966b3851`) | The row limit used the record number, not the rows returned | Set a limit on a parser that starts at a later record number |
| CSV-329 (`1d89cd5f`) | Bytes were counted after the "last character" was updated, so the two halves of an emoji were not paired | Use an emoji as the delimiter and check the byte position |
| CSV-326 (`68b4b091`) | Text from a `Reader` had its quotes doubled, but not its escape characters | Write the same text as a string and from a `Reader`, then compare |
| CSV-324 (`2cded673`) | Text left from an earlier delimiter check completed half a delimiter | End a file halfway through a long delimiter |

## Fixes that changed no test file
None. All 13 matched fixes changed a test, as the testing policy asks.

## Script output

Matched 13 of 15 bugs to commits (86%).

### Files with the most bugs

| Bugs | File | Tickets |
|---|---|---|
| 4 | src/main/java/org/apache/commons/csv/CSVFormat.java | CSV-321, CSV-322, CSV-326, CSV-328 |
| 3 | src/main/java/org/apache/commons/csv/CSVParser.java | CSV-325, CSV-327, CSV-330 |
| 3 | src/main/java/org/apache/commons/csv/ExtendedBufferedReader.java | CSV-323, CSV-329, CSV-332 |
| 1 | src/main/java/org/apache/commons/csv/CSVPrinter.java | CSV-333 |
| 1 | src/main/java/org/apache/commons/csv/CSVRecord.java | CSV-330 |
| 1 | src/main/java/org/apache/commons/csv/Lexer.java | CSV-324 |

### Fixes

| Ticket | Summary | Commits | Last commit | Changed a test |
|---|---|---|---|---|
| CSV-334 | Original error is lost when the printer fails during construction | f6a6eab3 | 2026-12-08 | yes |
| CSV-333 | Output stays open when the final flush fails | db62b570 | 2026-12-06 | yes |
| CSV-332 | Empty input reports line 1 instead of 0 | f75e4cfd, c693b042, eba75e5f | 2026-12-08 | yes |
| CSV-330 | Consistency check is wrong when header names repeat | d3d076e9, 129ab9e7, dcdf69ea | 2026-12-08 | yes |
| CSV-329 | Byte position is wrong when the delimiter is an emoji | 871f7457, 1d89cd5f | 2026-06-19 | yes |
| CSV-328 | Null text still has quotes after quoting is turned off | 6e558080, 28d8bfba, a6ee67ec | 2026-11-16 | yes |
| CSV-327 | Row limit counts skipped rows | 7a4f93f3, 966b3851 | 2026-06-11 | yes |
| CSV-326 | Text from a Reader is not escaped when it contains quotes | 6887303c, 3af32d5c, 68b4b091 | 2026-06-11 | yes |
| CSV-325 | Byte position is wrong after starting from an offset | 971b629a, 37500641, 513aac23 | 2026-05-22 | yes |
| CSV-324 | Half a delimiter at the end of the file is accepted as a full one | f11278e6, 2cded673 | 2026-05-21 | yes |
| CSV-323 | Byte position drifts with multi-byte characters | 7cf896b0, 67cde829, 23eb602d | 2026-05-20 | yes |
| CSV-322 | Changing the quote character does not update the null text | 4c67ed89, 3b179bcd, 4a28ba82 | 2026-05-20 | yes |
| CSV-321 | Two formats with different row limits compare as equal | add38c3e, 6d5993cb, 5e2d0590 | 2026-05-20 | yes |

### Not found in any commit

CSV-9001, CSV-9002
