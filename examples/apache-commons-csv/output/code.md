# Code

> Example output. The code, commits and tags are real. The tickets and team documents are made up.

Paths are under `src/main/java/org/apache/commons/csv/`. Tests are under `src/test/java/org/apache/commons/csv/`.

| Feature | What users do with it | Code | Tests |
|---|---|---|---|
| Read CSV | Turn a file or text into records | `CSVParser.java`, `Lexer.java` | `CSVParserTest`, `LexerTest`, `CSVFileParserTest` |
| Use records | Get values by position or column name | `CSVRecord.java` | `CSVRecordTest` |
| Write CSV | Print values, records and database results | `CSVPrinter.java` | `CSVPrinterTest`, `CSVPrinterCloseTest` |
| Choose a format | Delimiter, quotes, escapes, null text, row limit | `CSVFormat.java`, `QuoteMode.java` | `CSVFormatTest` |
| Ready-made formats | Excel, MySQL, Oracle, PostgreSQL, MongoDB and others | `CSVFormat.java` | `CSVFormatPredefinedTest` |
| Headers | Use the first row as names, handle repeated names | `CSVParser.java`, `DuplicateHeaderMode.java` | `CSVDuplicateHeaderTest` |
| Track position | Find the line, character and byte of a record | `ExtendedBufferedReader.java` | `ExtendedBufferedReaderTest` |

## How to run
Needs a Java JDK and Maven (`README.md`). It is a library, so there is no app to start.

- All tests and checks: `mvn` (`README.md`)
- One test class: `mvn test -Dtest=CSVParserTest`. This is the usual Maven command, not one from the project's documentation.

`mvn` uses the default goal in `pom.xml`. Neither command was run during this onboarding.

## How testing works here
- JUnit 5, with 45 files named `*Test.java`. Many are named after the ticket they cover, such as `issues/JiraCsv288Test.java`.
- CI runs `mvn` on Ubuntu and macOS with Java 8, 11, 17, 21, 25 and 27, plus an experimental Java 28 job on Ubuntu (`.github/workflows/maven.yml`).
- **Windows is not in CI**, but the testing policy asks QA to check it. A commit from 25 December 2026 (`eacaaee3`) fixed three tests that, by its own message, failed on Windows while CI stayed green.

## Releases
- **How often:** the last five releases are tagged from 2 May 2024 (1.11.0) to 30 July 2025 (1.14.1), each three or four days after its last release candidate. There is no later tag, and `pom.xml` says `1.15.0-SNAPSHOT`.
- **What must pass:** contributors are asked to run `mvn` and to write tests (`.github/pull_request_template.md`), and CI runs `mvn` on every pull request. Whether a failure blocks a merge: not found. `.asf.yaml` protects the main branch from deletion and force pushes, and lists no required check.
- **Who approves, and how an urgent fix is handled:** not found.

## Lightly tested areas
Found by searching test files for each name. This is not measured coverage.

- `setLenientEof` and `setTrailingData`: one test file each

## Where to look when something fails
- `CSVException` for invalid input. Records also report their line, character and byte position.
- Alerts: not found. It is a library, so problems appear in the programs that use it.
- Sample files: `src/test/resources/org/apache/commons/csv/`

## Not read
The benchmarks and most of `CSVFormat.java` (3,910 lines).
