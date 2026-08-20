import unittest

def check_guess(secret_number, guess):
    if guess < 1 or guess > 100:
        return "Invalid"

    if guess < secret_number:
        return "Too Low"

    elif guess > secret_number:
        return "Too High"

    else:
        return "Correct"


class TestNumberGuessingGame(unittest.TestCase):

    def test_low_guess(self):
        self.assertEqual(check_guess(50, 25), "Too Low")

    def test_high_guess(self):
        self.assertEqual(check_guess(50, 75), "Too High")

    def test_correct_guess(self):
        self.assertEqual(check_guess(50, 50), "Correct")

    def test_below_range(self):
        self.assertEqual(check_guess(50, 0), "Invalid")

    def test_above_range(self):
        self.assertEqual(check_guess(50, 101), "Invalid")


if __name__ == "__main__":
    unittest.main()