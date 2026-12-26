import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "skills/qa-onboarding/scripts"))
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

    def test_reports_hotspots_tests_and_missing_bugs(self):
        self.commit("AB-1 fix", "src/cart.py", "tests/test_cart.py")
        self.commit("AB-2 fix", "src/cart.py")
        bugs_file = self.repo / "bugs.csv"
        bugs_file.write_text("\ufeffIssue key,Summary\nAB-1,Total | wrong\nAB-2,Empty cart\nAB-3,Lost\n", encoding="utf-8")
        bugs = read_bugs(bugs_file)
        text = report(bugs, match(bugs, read_commits(str(self.repo))), 15)
        self.assertIn("Matched 2 of 3 bugs to commits (66%)", text)
        self.assertIn("| 2 | src/cart.py | AB-1, AB-2 |", text)
        self.assertNotIn("| tests/test_cart.py |", text)
        self.assertRegex(text, r"AB-1 \| Total \\\| wrong .* yes \|")
        self.assertRegex(text, r"AB-2 .* no \|")
        self.assertTrue(text.endswith("AB-3"))

    def test_recognises_test_files(self):
        for name in ["src/test/java/A.java", "a.spec.ts", "e2e/login.ts", "pkg/a_test.go", "FooTest.java", "FooTests.cs"]:
            self.assertRegex(name, TEST)
        for name in ["src/latest/a.py", "contest.py", "src/Testimonial.tsx"]:
            self.assertNotRegex(name, TEST)

    def test_recognises_noise(self):
        for name in ["CHANGELOG.md", "src/changes/changes.xml", "RELEASE-NOTES.txt", "yarn.lock", "package-lock.json"]:
            self.assertRegex(name, NOISE)
        for name in ["src/exchange.py", "src/changePassword.ts", "src/lock.py", "src/OrderHistory.tsx"]:
            self.assertNotRegex(name, NOISE)


if __name__ == "__main__":
    unittest.main()
