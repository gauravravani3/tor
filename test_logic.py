import unittest
from logic import AppLogic

class TestAppLogic(unittest.TestCase):
    def test_login_validation_success(self):
        success, error = AppLogic.validate_login("admin", "admin123")
        self.assertTrue(success)
        self.assertIsNone(error)

    def test_login_validation_failure(self):
        success, error = AppLogic.validate_login("wrong", "password")
        self.assertFalse(success)
        self.assertEqual(error, "Invalid username or password")

    def test_format_task_success(self):
        task = "Buy milk"
        formatted = AppLogic.format_task(task)
        self.assertEqual(formatted, "• Buy milk\n")

    def test_format_task_empty(self):
        task = "   "
        formatted = AppLogic.format_task(task)
        self.assertIsNone(formatted)

if __name__ == '__main__':
    unittest.main()
