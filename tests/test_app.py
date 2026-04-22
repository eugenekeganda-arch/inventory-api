import unittest
from app import create_app

class TestInventory(unittest.TestCase):

    def setUp(self):
        self.app = create_app().test_client()

    def test_get_items(self):
        res = self.app.get("/items/")
        self.assertEqual(res.status_code, 200)

    def test_add_item(self):
        res = self.app.post("/items/", json={"name": "Test"})
        self.assertEqual(res.status_code, 201)

    def test_get_single_item_not_found(self):
        res = self.app.get("/items/999")
        self.assertEqual(res.status_code, 404)

    def test_delete_item(self):
        self.app.post("/items/", json={"name": "Test"})
        res = self.app.delete("/items/1")
        self.assertEqual(res.status_code, 200)

if __name__ == "__main__":
    unittest.main()