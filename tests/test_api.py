import unittest
from fastapi.testclient import TestClient
from app.main import app
class TestFleet(unittest.TestCase):
    def setUp(self): self.client=TestClient(app)
    def test_health(self): self.assertEqual(self.client.get("/health").json()["status"],"ok")
    def test_summary(self):
        records=self.client.get("/api/fleet").json()
        summary=self.client.get("/api/summary").json()
        self.assertEqual(len(records),120)
        self.assertEqual(summary["monthly_cost"],sum(r["monthly_cost"] for r in records))
        self.assertTrue(all(0<=r["risk"]<=1 for r in records))
    def test_routes(self):
        for q,agent in [("maintenance risks","Maintenance"),("underused vehicles","Fleet analytics"),("fuel cost","Cost optimization"),("governance policy","Policy RAG")]:
            with self.subTest(q=q):
                v=self.client.post("/api/ask",json={"question":q}).json()
                self.assertEqual(v["agent"],agent)
                self.assertTrue(v["citations"])
                self.assertTrue(v["human_review_required"])
    def test_validation(self): self.assertEqual(self.client.post("/api/ask",json={"question":""}).status_code,422)
    def test_ui(self): self.assertIn("Fleet intelligence", self.client.get("/").text)
    def test_metrics(self): self.assertIn("fleetai_http_requests_total",self.client.get("/metrics").text)
if __name__=="__main__": unittest.main()
