"""Tests for scripts/upgrade.

The upgrade writes into a book the author cares about, so every rule that
keeps it safe is tested against a real pair of git repositories: an
"upstream" p10t with two tagged releases, and a book created from the first.

The script has no .py extension, so it is loaded by path.
"""
import importlib.machinery
import importlib.util
import os
import pathlib
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "upgrade"
_spec = importlib.util.spec_from_loader(
    "p10t_upgrade", importlib.machinery.SourceFileLoader("p10t_upgrade", str(SCRIPT)))
upgrade = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(upgrade)

GIT_ENV = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com",
           "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


def git(root, *args):
    env = dict(os.environ, **GIT_ENV)
    subprocess.run(["git", "-c", "init.defaultBranch=main", *args], cwd=root,
                   check=True, capture_output=True, env=env)


def write(root, rel, text, executable=False):
    path = pathlib.Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    if executable:
        os.chmod(path, 0o755)


def project_yaml(version):
    return ('# Project metadata\n\np10t: "%s"\n\nlanguage: en\n'
            'title: "{Title}"\nauthor: "{Your name}"\n' % version)


V1 = {
    ".claude/skills/kept/SKILL.md": "kept v1\n",
    ".claude/skills/changed/SKILL.md": "changed v1\n",
    ".claude/skills/dropped/SKILL.md": "dropped v1\n",
    ".project/templates/framework.md": "framework v1\n",
    ".project/templates/export/README.md": "export readme v1\n",
    "scripts/tool": "#!/bin/sh\necho v1\n",
    "CLAUDE.md": "claude v1\n",
}


def build_upstream(root):
    git(root, "init", "-q")
    for rel, text in V1.items():
        write(root, rel, text, executable=rel.startswith("scripts/"))
    write(root, ".project/config/project.yaml", project_yaml("1.0.0"))
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "v1")
    git(root, "tag", "-a", "v1.0.0", "-m", "v1.0.0")

    write(root, ".claude/skills/changed/SKILL.md", "changed v2\n")
    (pathlib.Path(root) / ".claude/skills/dropped/SKILL.md").unlink()
    write(root, ".claude/skills/new/SKILL.md", "new v2\n")
    write(root, "scripts/tool", "#!/bin/sh\necho v2\n", executable=True)
    write(root, "CLAUDE.md", "claude v2\n")
    write(root, ".project/config/project.yaml", project_yaml("2.0.0"))
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "v2")
    git(root, "tag", "-a", "v2.0.0", "-m", "v2.0.0")


def build_book(root, version="1.0.0"):
    """A book created from v1, with content of its own."""
    git(root, "init", "-q")
    for rel, text in V1.items():
        write(root, rel, text, executable=rel.startswith("scripts/"))
    yaml = project_yaml(version) if version else project_yaml("x").replace('p10t: "x"\n\n', "")
    write(root, ".project/config/project.yaml",
          yaml.replace('"{Title}"', '"My Book"'))
    write(root, ".claude/skills/mine/SKILL.md", "the author's own skill\n")
    write(root, ".project/templates/export/submission.typ", "the author's template\n")
    write(root, "manuscript/01.01.md", "# 1\n\nProse.\n")
    write(root, "CLAUDE.md", "claude, customized for the book\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "book")


class UpgradeCase(unittest.TestCase):
    def setUp(self):
        if shutil.which("git") is None:
            self.skipTest("git is not installed")
        self.tmp = tempfile.TemporaryDirectory()
        base = pathlib.Path(self.tmp.name)
        self.upstream = base / "p10t"
        self.book = base / "book"
        self.upstream.mkdir()
        self.book.mkdir()
        build_upstream(self.upstream)

    def tearDown(self):
        self.tmp.cleanup()

    def run_upgrade(self, *args):
        lines = []
        code = upgrade.main(["--from", str(self.upstream), *args],
                            out=lines.append, root=self.book)
        return code, "\n".join(lines)

    def read(self, rel):
        return (self.book / rel).read_text(encoding="utf-8")

    def exists(self, rel):
        return (self.book / rel).exists()


class TestDryRun(UpgradeCase):
    def test_nothing_is_written_without_apply(self):
        build_book(self.book)
        code, output = self.run_upgrade()
        self.assertEqual(code, 0)
        self.assertIn("Dry run", output)
        self.assertEqual(self.read(".claude/skills/changed/SKILL.md"), "changed v1\n")
        self.assertTrue(self.exists(".claude/skills/dropped/SKILL.md"))
        self.assertIn('p10t: "1.0.0"', self.read(".project/config/project.yaml"))

    def test_the_latest_release_is_the_default_target(self):
        build_book(self.book)
        _, output = self.run_upgrade()
        self.assertIn("→ v2.0.0", output)


class TestApply(UpgradeCase):
    def setUp(self):
        super().setUp()
        build_book(self.book)
        self.code, self.output = self.run_upgrade("--apply")

    def test_succeeds(self):
        self.assertEqual(self.code, 0, self.output)

    def test_changed_machinery_is_updated_and_new_machinery_added(self):
        self.assertEqual(self.read(".claude/skills/changed/SKILL.md"), "changed v2\n")
        self.assertEqual(self.read(".claude/skills/new/SKILL.md"), "new v2\n")
        self.assertEqual(self.read(".claude/skills/kept/SKILL.md"), "kept v1\n")

    def test_what_p10t_removed_is_removed(self):
        self.assertFalse(self.exists(".claude/skills/dropped"))

    def test_the_authors_files_are_never_touched(self):
        self.assertEqual(self.read(".claude/skills/mine/SKILL.md"),
                         "the author's own skill\n")
        self.assertEqual(self.read(".project/templates/export/submission.typ"),
                         "the author's template\n")
        self.assertEqual(self.read("manuscript/01.01.md"), "# 1\n\nProse.\n")
        self.assertEqual(self.read("CLAUDE.md"), "claude, customized for the book\n")

    def test_the_version_line_is_updated_and_nothing_else_in_config(self):
        yaml = self.read(".project/config/project.yaml")
        self.assertIn('p10t: "2.0.0"', yaml)
        self.assertIn('title: "My Book"', yaml)

    def test_executable_bit_survives(self):
        self.assertEqual(self.read("scripts/tool"), "#!/bin/sh\necho v2\n")
        self.assertTrue(os.access(self.book / "scripts/tool", os.X_OK))

    def test_nothing_is_committed(self):
        status = subprocess.run(["git", "status", "--porcelain"], cwd=self.book,
                                capture_output=True, text=True).stdout
        self.assertTrue(status.strip())
        self.assertIn("chore: upgrade p10t to v2.0.0", self.output)

    def test_a_second_run_has_nothing_to_do(self):
        git(self.book, "add", "-A")
        git(self.book, "commit", "-q", "-m", "chore: upgrade p10t to v2.0.0")
        code, output = self.run_upgrade()
        self.assertEqual(code, 0)
        self.assertIn("Already on p10t v2.0.0", output)


class TestSafety(UpgradeCase):
    def test_a_dirty_tree_is_refused(self):
        build_book(self.book)
        write(self.book, "manuscript/01.01.md", "# 1\n\nHalf a rewrite.\n")
        code, output = self.run_upgrade("--apply")
        self.assertEqual(code, 1)
        self.assertIn("uncommitted changes", output)
        self.assertEqual(self.read(".claude/skills/changed/SKILL.md"), "changed v1\n")

    def test_a_machinery_file_the_author_edited_is_skipped(self):
        build_book(self.book)
        write(self.book, ".claude/skills/changed/SKILL.md", "my local fix\n")
        git(self.book, "commit", "-qam", "tweak a skill")
        code, output = self.run_upgrade("--apply")
        self.assertEqual(code, 0)
        self.assertEqual(self.read(".claude/skills/changed/SKILL.md"), "my local fix\n")
        self.assertIn("you changed it", output)

    def test_overwrite_modified_replaces_it_anyway(self):
        build_book(self.book)
        write(self.book, ".claude/skills/changed/SKILL.md", "my local fix\n")
        git(self.book, "commit", "-qam", "tweak a skill")
        self.run_upgrade("--apply", "--overwrite-modified")
        self.assertEqual(self.read(".claude/skills/changed/SKILL.md"), "changed v2\n")

    def test_an_author_file_at_a_path_p10t_starts_using_is_skipped(self):
        build_book(self.book)
        write(self.book, ".claude/skills/new/SKILL.md", "mine, same name\n")
        git(self.book, "add", "-A")
        git(self.book, "commit", "-qm", "a skill of my own")
        self.run_upgrade("--apply")
        self.assertEqual(self.read(".claude/skills/new/SKILL.md"), "mine, same name\n")

    def test_unknown_version_removes_nothing(self):
        build_book(self.book, version=None)
        code, output = self.run_upgrade("--apply")
        self.assertEqual(code, 0, output)
        self.assertTrue(self.exists(".claude/skills/dropped/SKILL.md"))
        self.assertTrue(self.exists(".claude/skills/mine/SKILL.md"))
        self.assertIn("version is unknown", output)
        self.assertEqual(self.read(".claude/skills/changed/SKILL.md"), "changed v2\n")
        self.assertIn('p10t: "2.0.0"', self.read(".project/config/project.yaml"))

    def test_a_missing_release_is_refused(self):
        build_book(self.book)
        code, output = self.run_upgrade("--to", "v9.9.9")
        self.assertEqual(code, 1)
        self.assertIn("could not fetch v9.9.9", output)

    def test_outside_a_book_is_refused(self):
        git(self.book, "init", "-q")
        code, output = self.run_upgrade()
        self.assertEqual(code, 1)
        self.assertIn("project.yaml", output)


class TestTemplate(unittest.TestCase):
    def test_the_template_declares_its_version(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        self.assertIsNotNone(upgrade.current_version(root))


if __name__ == "__main__":
    unittest.main()
