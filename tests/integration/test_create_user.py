from sqlalchemy import select

import models
from tests.integration.base import IntegrationTestCase

URL = "/api/users/register"  # <- Tarkista reitti


class TestCreateUser(IntegrationTestCase):
    def get_saved_users(self) -> list[models.User]:
        # Haetaan testikannasta suoraan, ei luoteta API:n paluuarvoon
        return list(self.session.scalars(select(models.User)))

    def test_returns_201_and_created_user(self):
        response = self.client.post(
            URL, json={"username": "matti", "password": "salasana123"}
        )

        self.assertEqual(response.status_code, 201)
        body = response.json()
        self.assertEqual(body["username"], "matti")
        self.assertIsInstance(body["id"], int)

    def test_saves_user_to_database(self):
        response = self.client.post(
            URL, json={"username": "matti", "password": "salasana123"}
        )

        saved = self.get_saved_users()
        self.assertEqual(len(saved), 1)
        self.assertEqual(saved[0].id, response.json()["id"])
        self.assertEqual(saved[0].username, "matti")

    def test_two_users_get_different_ids(self):
        first = self.client.post(
            URL, json={"username": "matti", "password": "salasana123"}
        ).json()
        second = self.client.post(
            URL, json={"username": "kaisa", "password": "salasana123"}
        ).json()

        self.assertNotEqual(first["id"], second["id"])
        self.assertEqual(len(self.get_saved_users()), 2)

    def test_invalid_payload_returns_422_and_saves_nothing(self):
        cases = {
            "missing-body": {},
            "null-username": {"username": None, "password": "salasana123"},
            "empty-username": {"username": "", "password": "salasana123"},
        }
        for case, payload in cases.items():
            with self.subTest(case=case):
                response = self.client.post(URL, json=payload)

                self.assertEqual(response.status_code, 422)
                self.assertEqual(self.get_saved_users(), [])