import unittest
from src.app import StickyNotesApp

class TestStickyNotesApp(unittest.TestCase):
    def setUp(self):
        self.app = StickyNotesApp()

    def test_add_note_success(self):
        result = self.app.add_note("Buy groceries")
        self.assertTrue(result)
        self.assertIn("Buy groceries", self.app.get_all_notes())

    def test_add_note_empty(self):
        result = self.app.add_note("")
        self.assertFalse(result)

    def test_delete_note_success(self):
        self.app.add_note("Do homework")
        result = self.app.delete_note("Do homework")
        self.assertTrue(result)
        self.assertNotIn("Do homework", self.app.get_all_notes())

    def test_delete_note_not_exist(self):
        result = self.app.delete_note("Non-existent")
        self.assertFalse(result)

    def test_edit_note_success(self):
        self.app.add_note("Read book")
        result = self.app.edit_note("Read book", "Read novel")
        self.assertTrue(result)
        self.assertIn("Read novel", self.app.get_all_notes())

    def test_edit_note_fail(self):
        self.app.add_note("Read book")
        result = self.app.edit_note("Read book", "")
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()
