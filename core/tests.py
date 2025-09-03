from rest_framework.test import APITestCase
from rest_framework import status

class BookApiTests(APITestCase):
    def test_crud(self):
        # Create
        resp = self.client.post("/api/books/", {
            "title": "Test Book",
            "author": "Alice",
            "published_date": "2024-01-01"
        }, format="json")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        book_id = resp.data["id"]

        # List
        resp = self.client.get("/api/books/")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(resp.data), 1)

        # Update
        resp = self.client.patch(f"/api/books/{book_id}/", {"author": "Bob"}, format="json")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.data["author"], "Bob")

        # Delete
        resp = self.client.delete(f"/api/books/{book_id}/")
        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
