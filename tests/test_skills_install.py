import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from rigel.skills_install import checksum, install_skills


class SkillsInstallTests(unittest.TestCase):
    def test_upgrades_old_files_and_preserves_owned_local_edits(self):
        with tempfile.TemporaryDirectory(prefix="rigel skill install ") as directory:
            root = Path(directory)
            source = root / "skills/rgx-spec"
            source.mkdir(parents=True)
            (source / "SKILL.md").write_text("new version")
            (source.parent / "previous-hashes.json").write_text(json.dumps(
                {"rgx-spec": [checksum(b"old version")]}
            ))
            destination = root / "installed"
            target = destination / "rgx-spec/SKILL.md"
            target.parent.mkdir(parents=True)
            target.write_text("old version")
            with patch("rigel.skills_install.ROOT", root):
                self.assertEqual(install_skills(destination, True), 0)
                self.assertEqual(target.read_text(), "old version")
                self.assertEqual(install_skills(destination), 0)
                self.assertEqual(target.read_text(), "new version")
                backup = next(destination.glob(".rigel-backup-*/rgx-spec.md"))
                self.assertEqual(backup.read_text(), "old version")
                self.assertEqual(install_skills(destination), 0)
                target.write_text("owner edits")
                with self.assertRaisesRegex(ValueError, "Local skill edits preserved"):
                    install_skills(destination)
                self.assertEqual(target.read_text(), "owner edits")

    def test_retired_skill_is_backed_up_and_removed_only_if_owned(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "skills").mkdir()
            (root / "skills/previous-hashes.json").write_text(json.dumps(
                {"rgx-change": [checksum(b"old change skill")]}
            ))
            target = root / "installed/rgx-change/SKILL.md"
            target.parent.mkdir(parents=True)
            target.write_bytes(b"old change skill")
            with patch("rigel.skills_install.ROOT", root):
                self.assertEqual(install_skills(target.parents[1], True), 0)
                self.assertTrue(target.is_file())
                self.assertEqual(install_skills(target.parents[1]), 0)
                self.assertFalse(target.exists())
                backup = next(target.parents[1].glob(".rigel-backup-*/rgx-change.md"))
                self.assertEqual(backup.read_bytes(), b"old change skill")
                target.write_bytes(b"locally edited skill")
                self.assertEqual(install_skills(target.parents[1]), 0)
                self.assertEqual(target.read_bytes(), b"locally edited skill")
