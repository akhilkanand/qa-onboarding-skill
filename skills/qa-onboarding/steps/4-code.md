# Step 4: Code

1. Read the README, contributing guide, build files and CI configuration.
2. Map the main features to their folders or files. Aim for 5 to 15 features.
3. Find how to install, run and test it. Copy commands from the project's files, if the scripts they name exist.
4. Look at the automated tests: frameworks, unit, API and UI levels, how many test files, how to run one test, what CI runs, and on which systems. A CI file may be disabled or hide checks in a workflow elsewhere, and does not prove that a failure blocks a merge. Compare those systems with the ones the product supports. If `config.md` names a separate test repository, read that too: how to run it, against which environment, and which features its suites cover.
5. Name the features where you found no test in any repository. Say that this is not measured coverage.
6. Note how often each version line is released (tag dates, without release candidates), environments in deployment files or end-to-end tests, not unit tests, with the file's last change, and where to look when something fails: logs, feature flags, configuration, test data, alerts.

Save `code.md` with: features (name, what users do with it, where it is, tests found), how to run, how testing works, untested areas, releases, where to look when something fails.

In a large repository, start with the area the user will test.
