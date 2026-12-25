"""Exercise two disposable devices against a local bare Git repository."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import practice_sync as s


def git(root, *args):
    return s.run(root, "git", *args)


def device(root, remote):
    root.mkdir(exist_ok=True)
    (root / "README.md").write_text("Public docs")
    git(root, "init", "-b", "main")
    git(root, "config", "user.name", "Fixture")
    git(root, "config", "user.email", "test@example.invalid")
    git(root, "config", "commit.gpgsign", "false")
    git(root, "config", "ascend.repoId", "123")
    git(root, "remote", "add", "origin", remote.as_posix())
    (root / ".git/info/exclude").write_text("/README.md\n")


class SyncTests(unittest.TestCase):
    def test_protection(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            git(root, "init", "-b", "main")
            data = root / "data"
            data.mkdir()
            with self.assertRaisesRegex(s.SyncError, "configured"):
                s.sync(data)
            with self.assertRaises(s.SyncError):
                s.remote_id(data, "https://github.com/example/ascend.git")
            with patch.object(s, "run", return_value='{"full_name":"example/ascend-data","private":false}'):
                with self.assertRaisesRegex(s.SyncError, "private"):
                    s.remote_id(data, "https://github.com/example/ascend-data.git")

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(s, "remote_id", return_value="123"):
            root = Path(folder)
            remote, a, b = [root / n for n in ("remote", "desktop", "laptop")]
            git(root, "init", "--bare", "-b", "main", "remote")
            device(a, remote)
            (a / "notes.json").write_text("{}")
            git(a, "add", "notes.json")
            git(a, "commit", "-m", "seed")
            git(a, "push", "origin", "main")
            b.mkdir()
            (b / "README.md").write_text("Public docs")
            original = s.run

            def local(root, *args, **kwargs):
                if args[:3] == ("git", "remote", "add"):
                    args = (*args[:-1], remote.as_posix())
                return original(root, *args, **kwargs)

            with patch.object(s, "run", local):
                s.setup(b, "example")
            self.assertEqual((b / "notes.json").read_text(), "{}")
            self.assertEqual((b / "README.md").read_text(), "Public docs")
            with self.assertRaises(s.SyncError):
                s.setup(b, "example")
            (a / "solutions").mkdir()
            (a / "solutions/Test.py").write_text("pass\n")
            drafts = {"draft:Test": "print(1)", "activeDraft": "Test"}
            s.sync(a, drafts)
            self.assertEqual(s.sync(b), drafts)
            self.assertEqual((b / "solutions/Test.py").read_text(), "pass\n")
            self.assertNotIn("README.md", git(remote, "ls-tree", "--name-only", "HEAD"))
            (a / "secret.txt").write_text("fixture")
            with self.assertRaisesRegex(s.SyncError, "Unexpected"):
                s.sync(a)
            (a / "secret.txt").unlink()
            git(a, "remote", "set-url", "--push", "origin", "wrong")
            with self.assertRaisesRegex(s.SyncError, "settings"):
                s.sync(a)
            git(a, "remote", "set-url", "--push", "origin", remote.as_posix())
            (a / "notes.json").write_text('{"Test":"desktop"}')
            s.sync(a)
            (b / "notes.json").write_text('{"Test":"laptop"}')
            with self.assertRaisesRegex(s.SyncError, "Both devices"):
                s.sync(b)
            self.assertIn("laptop", (b / "notes.json").read_text())
            self.assertIn("desktop", git(remote, "show", "HEAD:notes.json"))


if __name__ == "__main__":
    unittest.main()
