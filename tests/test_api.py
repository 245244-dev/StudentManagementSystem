import unittest
from app import app, students


class StudentApiTests(unittest.TestCase):
    def setUp(self):
        students._records.clear()
        students._next_id = 1
        self.client = app.test_client()

    def test_create_list_update_delete(self):
        created = self.client.post("/students", json={"name": "Ayesha", "mark": 88})
        self.assertEqual(created.status_code, 201)
        student_id = created.get_json()["id"]
        self.assertEqual(self.client.get("/students").status_code, 200)
        updated = self.client.put(f"/students/{student_id}", json={"name": "Ayesha Khan", "mark": 91})
        self.assertEqual(updated.status_code, 200)
        deleted = self.client.delete(f"/students/{student_id}")
        self.assertEqual(deleted.status_code, 200)

    def test_invalid_and_missing(self):
        self.assertEqual(self.client.post("/students", json={"name": "", "mark": 120}).status_code, 400)
        self.assertEqual(self.client.put("/students/999", json={"name": "Nobody", "mark": 50}).status_code, 404)
        self.assertEqual(self.client.delete("/students/999").status_code, 404)


if __name__ == "__main__":
    unittest.main()
