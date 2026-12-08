import os 
import unittest
from unittest import mock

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

    def test_version_reports_the_build_and_the_environment(self):
        settings = {"GIT_COMMIT": "4f2c9e1", "SITE_BANNER": "Staging"}
        with mock.patch.dict(os.environ, settings):
            self.assertEqual(route("/version", {}), (200, {"commit": "4f2c9e1", "banner": "Staging"}))


if __name__ == "__main__":
    unittest.main()
