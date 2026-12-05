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
