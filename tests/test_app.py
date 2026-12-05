"""Automated tests for the User Profile Card Generator Flask backend."""

import unittest
from app import app


class TestProfileGenerator(unittest.TestCase):
    """Test cases covering all required validation and generation scenarios."""

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_index_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"User Profile Card Generator", response.data)

    def test_valid_profile_generation(self):
        payload = {
            "name": "Kiruthickraja",
            "bio": "Full Stack Developer",
            "image_url": "https://example.com/profile.jpg",
        }
        response = self.client.post("/generate_profile", json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data["success"])
        self.assertEqual(data["profile"], payload)

    def test_empty_name_returns_400(self):
        response = self.client.post(
            "/generate_profile",
            json={
                "name": "   ",
                "bio": "Full Stack Developer",
                "image_url": "https://example.com/profile.jpg",
            },
        )
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertFalse(data["success"])
        self.assertEqual(data["field"], "name")

    def test_empty_bio_returns_400(self):
        response = self.client.post(
            "/generate_profile",
            json={
                "name": "Kiruthickraja",
                "bio": "",
                "image_url": "https://example.com/profile.jpg",
            },
        )
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertFalse(data["success"])
        self.assertEqual(data["field"], "bio")

    def test_invalid_image_url_returns_400(self):
        for bad_url in [
            "",
            "not-a-url",
            "javascript:alert(1)",
            "ftp://example.com/pic.png",
            "https://user:pass@example.com/pic.png",
            "https://example.com/my pic.png",
        ]:
            with self.subTest(bad_url=bad_url):
                response = self.client.post(
                    "/generate_profile",
                    json={
                        "name": "Kiruthickraja",
                        "bio": "Full Stack Developer",
                        "image_url": bad_url,
                    },
                )
                self.assertEqual(response.status_code, 400)
                data = response.get_json()
                self.assertFalse(data["success"])
                self.assertEqual(data["field"], "image_url")

    def test_non_json_content_type_returns_415(self):
        response = self.client.post("/generate_profile", data="name=test")
        self.assertEqual(response.status_code, 415)
        data = response.get_json()
        self.assertFalse(data["success"])


if __name__ == "__main__":
    unittest.main()
