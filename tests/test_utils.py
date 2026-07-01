import unittest

from app.utils import generate_code, is_valid_url


class ShortNekoUtilsTest(unittest.TestCase):
    def test_valid_urls(self):
        self.assertTrue(is_valid_url("https://example.com/path"))
        self.assertTrue(is_valid_url("http://localhost:8000"))
        self.assertFalse(is_valid_url("ftp://example.com"))
        self.assertFalse(is_valid_url("not-a-url"))

    def test_generate_code_length(self):
        code = generate_code(10)
        self.assertEqual(len(code), 10)
        self.assertTrue(code.isalnum())


if __name__ == "__main__":
    unittest.main()
