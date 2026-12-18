import unittest
from main import analyze_password, detect_patterns


class PasswordAnalyzerTests(unittest.TestCase):

    def test_common_password(self):
        score, strength, checks, recommendations = analyze_password("password123")
        self.assertEqual(strength, "Weak")

    def test_strong_password(self):
        score, strength, checks, recommendations = analyze_password("T9#mQ2!vLp7@")
        self.assertEqual(score, 5)

    def test_repeated_pattern(self):
        warnings = detect_patterns("abc111xyz")
        self.assertTrue(any("Repeated" in w for w in warnings))

    def test_sequential_pattern(self):
        warnings = detect_patterns("Abcd1234!xyz")
        self.assertTrue(any("Sequential" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
