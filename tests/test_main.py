import subprocess
import sys
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / "src" / "main.py"


def run(*lines):
    """Type the lines into a fresh session, quit, and return its output."""
    return subprocess.run(
        [sys.executable, str(MAIN)], input="\n".join([*lines, "12", ""]),
        capture_output=True, text=True, timeout=20, check=True,
    ).stdout


def book(name, price, category):
    return ["3", name, "writer", price, category]


class MenuTest(unittest.TestCase):
    def test_subcategory_can_be_added_first(self):
        self.assertIn("(sub) was successfully added to category (Library)", run("2", "sub", "Library"))

    def test_root_category_is_kept(self):
        self.assertIn("can't be deleted", run("4", "Library"))

    def test_category_listing_uses_the_entered_name(self):
        self.assertIn("Name: b1", run("1", "A", "1", "B", *book("b1", "5", "A"), "8", "A"))

    def test_deleting_a_category_removes_books_of_its_subcategories(self):
        out = run("1", "A", "2", "sub", "A", *book("b1", "5", "sub"), "4", "A", "7", "b1")
        self.assertIn("not found!", out)

    def test_deleting_a_later_book_reports_only_success(self):
        out = run("1", "A", *book("b1", "5", "A"), *book("b2", "6", "A"), "5", "b2", "A")
        self.assertIn("Book b2 was successfully deleted", out)
        self.assertNotIn("Didn't find", out)

    def test_later_order_wins_at_equal_price(self):
        out = run("1", "A", *book("b1", "5", "A"), *book("b2", "5", "A"), "9", "b1", "9", "b2", "10")
        self.assertLess(out.index("b25/"), out.index("b15/"))

    def test_bad_numbers_do_not_stop_the_program(self):
        out = run("x", "1", "A", *book("b1", "cheap", "A"))
        self.assertIn("Enter a number", out)
        self.assertIn("must be a whole number", out)


if __name__ == "__main__":
    unittest.main()
