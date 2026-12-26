import unittest

from demo import changes
from identity import Row, compare


class IdentityTests(unittest.TestCase):
    def setUp(self):
        self.old = [Row(1, "a", "Inbox"), Row(2, "b", "Draft")]

    def test_two_different_updates_have_the_same_text_diff(self):
        before = [row.line() for row in self.old]
        renamed = [self.old[0], Row(2, "b", "Review")]
        replaced = [self.old[0], Row(2, "c", "Review")]
        for new in renamed, replaced:
            self.assertEqual(changes(before, [r.line() for r in new]), ['~ #2 button "Review"'])
        self.assertEqual(compare(self.old, renamed), ["Renamed at #2"])
        self.assertEqual(compare(self.old, replaced), ["Added at #2", "Removed from #2"])

    def test_same_text_can_hide_a_new_record(self):
        after = [self.old[0], Row(2, "c", "Draft")]
        self.assertEqual(compare(self.old, after), ["Added at #2", "Removed from #2"])

    def test_move_and_rename(self):
        after = [Row(1, "b", "Review"), Row(2, "a", "Inbox")]
        self.assertEqual(compare(self.old, after), ["Moved #2 to #1", "Renamed at #1", "Moved #1 to #2"])

    def test_partial_and_duplicate_identity_require_a_full_read(self):
        for bad in (Row(2, None, "Draft"), Row(2, "", "Draft"), Row(2, "a", "Draft"), Row(1, "b", "Draft")):
            partial = [self.old[0], bad]
            self.assertEqual(compare(self.old, partial), ["Read the full list again"])
            self.assertEqual(compare(partial, self.old), ["Read the full list again"])

    def test_no_change_and_empty_list(self):
        self.assertEqual(compare(self.old, self.old), ["No change"])
        self.assertEqual(compare(self.old, []), ["Removed from #1", "Removed from #2"])


if __name__ == "__main__":
    unittest.main()
