import unittest
from main import compare

class DNSWatchTests(unittest.TestCase):
    def test_detects_added_and_removed_addresses(self):
        old = {"records": {"A": ["192.0.2.1"], "AAAA": []}}
        new = {"records": {"A": ["192.0.2.2"], "AAAA": ["2001:db8::1"]}}
        self.assertEqual(compare(old, new), {
            "A": {"added": ["192.0.2.2"], "removed": ["192.0.2.1"]},
            "AAAA": {"added": ["2001:db8::1"], "removed": []}
        })

    def test_no_change_is_empty(self):
        value = {"records": {"A": ["192.0.2.1"], "AAAA": []}}
        self.assertEqual(compare(value, value), {})

if __name__ == "__main__":
    unittest.main()
