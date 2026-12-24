import tempfile
import unittest
from pathlib import Path

from organizer.config import category_for
from organizer.organizer import organize_directory, unique_destination


class TestSmartFileOrganizer(unittest.TestCase):
    def test_category_detection(self):
        self.assertEqual(category_for(Path("photo.JPG")), "Images")
        self.assertEqual(category_for(Path("notes.pdf")), "Documents")
        self.assertEqual(category_for(Path("unknown.xyz")), "Other")

    def test_dry_run_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp)
            sample = source / "hello.py"
            sample.write_text("print('hello')", encoding="utf-8")

            result = organize_directory(source, dry_run=True)

            self.assertEqual(result["processed"], 1)
            self.assertTrue(sample.exists())
            self.assertFalse((source / "Code" / "hello.py").exists())

    def test_apply_moves_file(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp)
            sample = source / "photo.png"
            sample.write_text("test", encoding="utf-8")

            result = organize_directory(source, dry_run=False)

            self.assertEqual(result["processed"], 1)
            self.assertFalse(sample.exists())
            self.assertTrue((source / "Images" / "photo.png").exists())
            self.assertEqual(result["files"][0]["status"], "moved")

    def test_duplicate_name_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp)
            (source / "Documents").mkdir()
            (source / "Documents" / "notes.txt").write_text("old", encoding="utf-8")
            sample = source / "notes.txt"
            sample.write_text("new", encoding="utf-8")

            organize_directory(source, dry_run=False)

            self.assertTrue((source / "Documents" / "notes_1.txt").exists())
            self.assertEqual(
                (source / "Documents" / "notes.txt").read_text(encoding="utf-8"),
                "old"
            )


if __name__ == "__main__":
    unittest.main()
