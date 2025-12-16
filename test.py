import unittest
from password_validator import is_strong_password  # Замените your_module на имя файла, например password_checker

class TestStrongPassword(unittest.TestCase):

    def test_valid_passwords(self):
        valid_passwords = [
            "Passwor/D4!",
            "Jf37!!ioll_",
            "A1b2C3d4!",
            "VeryL0ngP@ssw0rd!",
        ]
        for pwd in valid_passwords:
            with self.subTest(password=pwd):
                self.assertTrue(is_strong_password(pwd))

    def test_invalid_passwords_too_short(self):
        self.assertFalse(is_strong_password("Pass1!"))

    def test_invalid_passwords_no_upper(self):
        self.assertFalse(is_strong_password("password1!"))

    def test_invalid_passwords_no_lower(self):
        self.assertFalse(is_strong_password("PASSWORD1!"))

    def test_invalid_passwords_no_digit(self):
        self.assertFalse(is_strong_password("Password!"))

    def test_invalid_passwords_no_special(self):
        self.assertFalse(is_strong_password("Password1"))

    def test_invalid_passwords_empty(self):
        self.assertFalse(is_strong_password(""))

    def test_invalid_passwords_only_special(self):
        self.assertFalse(is_strong_password("!@#$%^&*()"))

    def test_edge_case_valid_min_length(self):
        self.assertTrue(is_strong_password("Aa1!aaaa"))

if __name__ == "__main__":
    unittest.main()