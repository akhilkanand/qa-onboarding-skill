import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "skills/qa-onboarding/scripts/bug_history.py"
sys.path.insert(0, str(SCRIPT.parent))
from bug_history import NOISE, TEST, match, read_bugs, read_commits, report  # noqa: E402


class BugHistoryTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name)
        self.git("init", "-q", "-b", "main")
        self.commit("start", "README.md")

    def git(self, *args):
        subprocess.run(
            ["git", "-C", str(self.repo), "-c", "user.name=t", "-c", "user.email=t@example.com",
             "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)

    def commit(self, message, *files):
        for name in files:
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("a") as file:
                file.write(message + "\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", message)

    def fixes(self, *keys):
        found = match(dict.fromkeys(keys, ""), read_commits(str(self.repo)))
        return {key: {name for _, _, files in commits for name in files} for key, commits in found.items()}

    def run_script(self, *args):
        # cp1252 is what a Windows pipe uses, and it has no arrow.
        return subprocess.run([sys.executable, str(SCRIPT), "--repo", str(self.repo), *map(str, args)],
                              capture_output=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "cp1252"})

    def test_matches_whole_keys_in_subject_and_body(self):
        self.commit("[AB-1] fix login", "login.py")
        self.commit("fix logout\n\nCloses ab-2", "größe.py")
        self.commit("AB-10 other, XAB-1 other project", "other.py")
        self.assertEqual(self.fixes("AB-1", "AB-2", "AB-3"), {"AB-1": {"login.py"}, "AB-2": {"größe.py"}})

    def test_matches_key_inside_branch_name(self):
        self.commit("Merge pull request #3 from someone/fix/AB-1_login_page", "login.py")
        self.assertEqual(self.fixes("AB-1"), {"AB-1": {"login.py"}})

    def test_uses_merged_branch_but_not_merge_target(self):
        self.git("checkout", "-q", "-b", "bugfix/AB-1")
        self.commit("no key here", "fix.py")
        self.git("checkout", "-q", "main")
        self.commit("unrelated", "unrelated.py")
        self.git("checkout", "-q", "bugfix/AB-1")
        self.git("merge", "-q", "main", "-m", "Merge branch 'main' into bugfix/AB-1")
        self.assertEqual(self.fixes("AB-1"), {})
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "bugfix/AB-1", "-m", "Merged in bugfix/AB-1 (pull request #1)")
        self.assertEqual(self.fixes("AB-1"), {"AB-1": {"fix.py"}})

    def test_matches_title_and_body_of_a_gitlab_merge(self):
        self.git("checkout", "-q", "-b", "fix-login")
        self.commit("no key here", "login.py")
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "fix-login", "-m",
                 "Merge branch 'AB-3-login' into 'main'\n\nAB-1 Fix login\n\nCloses AB-2")
        self.assertEqual(self.fixes("AB-1", "AB-2", "AB-3"), dict.fromkeys(["AB-1", "AB-2", "AB-3"], {"login.py"}))

    def test_does_not_credit_every_ticket_with_a_whole_release(self):
        self.git("checkout", "-q", "-b", "develop")
        self.commit("AB-1, AB-4: fix", "login.py")
        self.git("checkout", "-q", "-b", "AB-2")
        self.commit("no key here", "cart.py")
        self.git("checkout", "-q", "develop")
        self.git("merge", "-q", "--no-ff", "AB-2", "-m", "Merge branch 'AB-2'")
        self.commit("no key here", "pay.py")
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "develop", "-m", "Release 1.2: AB-1, AB-2, AB-3")
        release = {"login.py", "cart.py", "pay.py"}
        self.assertEqual(self.fixes("AB-1", "AB-2", "AB-3"), {"AB-1": {"login.py"}, "AB-2": {"cart.py"}, "AB-3": release})
        self.assertEqual(self.fixes("AB-1"), {"AB-1": {"login.py"}})  # also when the list has only one of them
        self.commit("AB-1, AB-2: one fix for both", "both.py")
        self.assertEqual(self.fixes("AB-1", "AB-2"), {"AB-1": {"login.py", "both.py"}, "AB-2": {"cart.py", "both.py"}})

    def test_keeps_text_after_into_in_ordinary_commits(self):
        self.commit("Move login into AB-1 module", "login.py")
        self.assertEqual(self.fixes("AB-1"), {"AB-1": {"login.py"}})

    def test_counts_a_renamed_file_under_its_newest_name(self):
        self.commit("AB-1 fix", "old/cart.py")
        for source, target in [("old", "mid"), ("mid", "new")]:
            self.git("mv", source, target)
            self.git("commit", "-q", "-m", "move")
        self.commit("AB-2 fix", "new/cart.py")
        self.assertEqual(self.fixes("AB-1", "AB-2"), {"AB-1": {"new/cart.py"}, "AB-2": {"new/cart.py"}})

    def test_reports_hotspots_tests_and_missing_bugs(self):
        self.commit("AB-1 fix", "src/cart.py", "tests/test_cart.py")
        self.commit("AB-2 fix", "src/cart.py")
        bugs_file = self.repo / "bugs.csv"
        bugs_file.write_text("\ufeffIssue key,Summary\nAB-1,Total | wrong\nAB-2,Empty cart\nAB-3,Lost\n", encoding="utf-8")
        bugs = read_bugs(bugs_file)
        text = report(bugs, match(bugs, read_commits(str(self.repo))), 15)
        self.assertIn("Matched 2 of 3 bugs to commits (66%)", text)
        self.assertIn("| 2 | src/cart.py | AB-2, AB-1 |", text)
        self.assertNotIn("| tests/test_cart.py |", text)
        self.assertRegex(text, r"AB-1 \| Total \\\| wrong .* yes \|")
        self.assertRegex(text, r"AB-2 .* no \|")
        self.assertTrue(text.endswith("AB-3"))

    def test_reports_test_only_commits_and_shortens_long_ticket_lists(self):
        fixes = {f"AB-{number}": [("abc", "2026-01-01", ["cart.py"])] for number in range(10, 22)}
        fixes["AB-22"] = [("abc", "2026-01-01", ["tests/test_cart.py", "CHANGELOG.md"])]
        text = report(dict.fromkeys(fixes, "<!-- hidden --> ![x](http://example.com)"), fixes, 15)
        self.assertIn("AB-18, AB-19 and 2 more |", text)
        self.assertRegex(text, r"AB-22 .* test only \|")
        self.assertNotIn("<!--", text)
        self.assertNotIn("![", text)

    def test_reads_bug_lists_from_other_tools(self):
        path = self.repo / "bugs.csv"
        for header in ["Issue key", "Issue Key", "Key"]:
            path.write_bytes(f"Summary;{header}\nGröße, falsch;ab-1\n;\n".encode("cp1252"))
            self.assertEqual(read_bugs(path), {"AB-1": "Größe, falsch"})
        path = self.repo / "keys.txt"
        path.write_text("AB-1 login broken\nAB-2, AB-3\n", encoding="utf-8")
        self.assertEqual(list(read_bugs(path)), ["AB-1", "AB-2", "AB-3"])

    def test_command_saves_the_report_and_prints_its_start(self):
        self.commit("AB-1 first", "a.py", "CHANGELOG.md")
        self.commit("AB-2 second", "z→.py", "CHANGELOG.md")
        self.commit("AB-1 third", "z→.py", "CHANGELOG.md")
        self.git("checkout", "-q", "-b", "old", "HEAD~3")
        bugs, out = self.repo / "bugs.csv", self.repo / "report.md"
        bugs.write_text("Issue key,Summary\nAB-1,Broken → link\nAB-2,\n", encoding="utf-8")
        result = self.run_script("--bugs", bugs, "--ref", "main", "--top", 1, "--out", out)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertRegex(result.stdout, r"^Read main, last commit \w+ from \d{4}-\d\d-\d\d\.\nMatched 2 of 2")
        rows = [line for line in result.stdout.splitlines() if line.startswith("| ")]
        self.assertEqual(rows, ["| Bugs | File | Tickets |", "| 2 | z→.py | AB-1, AB-2 |"])
        self.assertNotIn("Broken → link", result.stdout)
        self.assertIn("Broken → link", out.read_text(encoding="utf-8"))
        self.assertIn("Matched 0 of 2", self.run_script("--bugs", bugs).stdout)

    def test_last_commit_is_the_newest(self):
        fixes = {"AB-1": [("new", "2026-02-02", ["a.py"]), ("old", "2026-01-01", ["a.py"])]}
        self.assertIn("| new, old | 2026-02-02 |", report({"AB-1": ""}, fixes, 15))

    def test_explains_bad_input(self):
        bugs = self.repo / "bugs.csv"
        bugs.write_text("Ticket,Summary\nAB-1,x\n", encoding="utf-8")
        result = self.run_script("--bugs", bugs)
        self.assertIn("no 'Issue key' column", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        bugs.write_text("Issue key\nAB-1\n", encoding="utf-8")
        result = self.run_script("--bugs", bugs, "--ref", "missing")
        self.assertIn("bad revision", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertNotEqual(self.run_script("--bugs", bugs, "--ref=--output=oops").returncode, 0)
        self.assertFalse((self.repo / "oops").exists())

    def test_recognises_test_files(self):
        for name in ["src/test/java/A.java", "a.spec.ts", "e2e/login.ts", "pkg/a_test.go", "FooTest.java", "FooTests.cs"]:
            self.assertRegex(name, TEST)
        for name in ["src/latest/a.py", "contest.py", "src/Testimonial.tsx"]:
            self.assertNotRegex(name, TEST)

    def test_recognises_noise(self):
        for name in ["CHANGELOG.md", "src/changes/changes.xml", "RELEASE-NOTES.txt", "NEWS.md", "HISTORY", "yarn.lock", "package-lock.json"]:
            self.assertRegex(name, NOISE)
        for name in ["src/exchange.py", "src/changePassword.ts", "src/lock.py", "src/OrderHistory.tsx", "src/History.tsx", "history.component.html"]:
            self.assertNotRegex(name, NOISE)


if __name__ == "__main__":
    unittest.main()
