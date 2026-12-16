import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from forgeskills.catalog import discover, find, parse_skill, search
from forgeskills.cli import main
from forgeskills.installer import install, install_all, scaffold
from forgeskills.validator import validate_tree


class CatalogTests(unittest.TestCase):
    def test_bundled_skills_are_discovered(self):
        skills = discover()
        self.assertGreaterEqual(len(skills), 8)
        names = {s.name for s in skills}
        self.assertIn("test-loop", names)
        self.assertIn("bug-hunt", names)

    def test_find_is_case_insensitive(self):
        self.assertIsNotNone(find("TEST-LOOP"))
        self.assertIsNone(find("no-such-skill"))

    def test_search_matches_keywords(self):
        hits = search("regression test")
        self.assertTrue(any(s.name == "bug-hunt" for s in hits))

    def test_parse_rejects_missing_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "SKILL.md"
            bad.write_text("# No frontmatter\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                parse_skill(bad)


class InstallerTests(unittest.TestCase):
    def test_install_copies_skill_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = install("test-loop", Path(tmp))
            self.assertTrue((target / "SKILL.md").is_file())

    def test_install_refuses_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            install("test-loop", Path(tmp))
            with self.assertRaises(FileExistsError):
                install("test-loop", Path(tmp))
            install("test-loop", Path(tmp), force=True)

    def test_install_unknown_skill_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(LookupError):
                install("nope", Path(tmp))

    def test_install_all(self):
        with tempfile.TemporaryDirectory() as tmp:
            targets = install_all(Path(tmp))
            self.assertEqual(len(targets), len(discover()))

    def test_scaffold_creates_valid_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            created = scaffold("my-new-skill", "Use when testing scaffolds.", Path(tmp))
            self.assertTrue(created.is_file())
            self.assertEqual(validate_tree(Path(tmp)), [])

    def test_scaffold_rejects_bad_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                scaffold("Bad Name", "desc", Path(tmp))


class ValidatorTests(unittest.TestCase):
    def test_bundled_skills_are_valid(self):
        from forgeskills.catalog import bundled_root
        self.assertEqual(validate_tree(bundled_root()), [])

    def test_validator_flags_folder_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "wrong-folder"
            folder.mkdir()
            (folder / "SKILL.md").write_text(
                "---\nname: right-name\ndescription: Use when testing.\n---\n\n# Right\n\nBody.\n",
                encoding="utf-8")
            problems = validate_tree(Path(tmp))
            self.assertTrue(any("should match" in p.message for p in problems))

    def test_validator_flags_empty_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(validate_tree(Path(tmp)))


class CliTests(unittest.TestCase):
    def test_list_and_validate_exit_zero(self):
        self.assertEqual(main(["list"]), 0)
        self.assertEqual(main(["validate"]), 0)

    def test_show_unknown_exits_one(self):
        self.assertEqual(main(["show", "no-such-skill"]), 1)

    def test_install_via_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["install", "bug-hunt", "--dest", tmp]), 0)
            self.assertTrue((Path(tmp) / "bug-hunt" / "SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
