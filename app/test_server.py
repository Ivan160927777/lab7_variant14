import json
import unittest
from unittest.mock import patch
from server import Handler
from http.server import ThreadingHTTPServer
from threading import Thread
from urllib.request import urlopen
from urllib.error import HTTPError


class ReadingsApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_health(self):
        with urlopen(self.base + "/healthz") as response:
            data = json.loads(response.read())
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["service"], "readings")

    def test_readings_payload(self):
        with urlopen(self.base + "/readings") as response:
            data = json.loads(response.read())
        self.assertEqual(data["status"], "ok")
        self.assertEqual(len(data["readings"]), 3)
        self.assertEqual(data["readings"][0]["sensor"], "temperature")

    def test_unknown_path(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(self.base + "/missing")
        self.assertEqual(error.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
