# Step 4: Code

Explain what the code does for users before how it is built.

1. Read the README, contributing guide, build files and CI configuration.
2. Map the main features to the folders or files that implement them. Aim for 5 to 15 features.
3. Find how to install, run and test it. Copy the commands from the project's files.
4. Look at the automated tests: frameworks, unit, API and UI levels, how many test files there are, how to run one test, what CI runs, and on which systems. A CI file does not prove that a failure blocks a merge, and it may hide checks in a workflow elsewhere. Compare those systems with the ones the product supports. If `config.md` names a separate test repository, read that too: how to run it, against which environment, and which features its suites cover.
5. Name the features where you found no test in any repository. Say that this is not measured coverage.
6. Note how often releases happen (tag dates), environments in deployment files or end-to-end tests (those in unit tests are made up), and where to look when something fails: logs, feature flags, configuration, test data, alerts.

Save `code.md` with: features (name, what users do with it, where it is, tests found), how to run, how testing works here, untested areas, releases, where to look when something fails.

In a large repository, start with the area the user will test.
