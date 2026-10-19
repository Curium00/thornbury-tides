import unittest

from thornbury.app import route


class RouteTests(unittest.TestCase):
    def test_health(self):
        self.assertEqual(route("/health", {}), (200, {"status": "ok"}))

    def test_tides_for_a_day(self):
        status, body = route("/tides", {"date": ["2026-12-14"]})
        self.assertEqual(status, 200)
        self.assertEqual(len(body["tides"]), 4)

    def test_unknown_day(self):
        self.assertEqual(route("/tides", {"date": ["2027-01-01"]})[0], 404)


if __name__ == "__main__":
    unittest.main()
