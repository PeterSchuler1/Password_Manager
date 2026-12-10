import unittest

from app_v2 import app


class TestStageSevenFlaskApp(unittest.TestCase):
    def setUp(self) -> None:
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_homepage_loads(self) -> None:
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Compare the Two Functions", response.data)

    def test_encrypt_bijective_example(self) -> None:
        response = self.client.post(
            "/",
            data={
                "sample_password": "DOG",
                "selected_function": "bijective",
                "action": "encrypt",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"XAM", response.data)

    def test_encrypt_non_bijective_example(self) -> None:
        response = self.client.post(
            "/",
            data={
                "sample_password": "DOG",
                "selected_function": "non_bijective",
                "action": "encrypt",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"OKU", response.data)

    def test_decrypt_non_bijective_shows_error(self) -> None:
        response = self.client.post(
            "/",
            data={
                "sample_password": "OKU",
                "selected_function": "non_bijective",
                "action": "decrypt",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"an inverse function does not exist", response.data.lower())

    def test_invalid_input_shows_error(self) -> None:
        response = self.client.post(
            "/",
            data={
                "sample_password": "Dog1",
                "selected_function": "bijective",
                "action": "encrypt",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"uppercase letters A-Z only", response.data)
