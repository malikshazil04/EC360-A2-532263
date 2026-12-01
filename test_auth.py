import unittest
from auth_service import register_user, verify_password


class TestAuthentication(unittest.TestCase):

    def test_user_registration(self):
        user = register_user("test@example.com", "pass123")

        self.assertEqual(user["email"], "test@example.com")
        self.assertNotEqual(user["password_hash"], "pass123")

    def test_password_verification(self):
        user = register_user("test@example.com", "pass123")

        self.assertTrue(
            verify_password("pass123", user["password_hash"])
        )

        self.assertFalse(
            verify_password("wrong123", user["password_hash"])
        )


if __name__ == "__main__":
    unittest.main()