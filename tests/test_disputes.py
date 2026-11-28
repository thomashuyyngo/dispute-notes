import unittest
from disputes.tracker import DisputeCase


class TestDisputes(unittest.TestCase):
    def test_add_evidence_and_close(self):
        c = DisputeCase("D-101")
        h = c.add_evidence("photo-bytes-placeholder")
        self.assertEqual(len(h), 64)
        c.close("refund issued")
        self.assertEqual(c.status, "closed")
        with self.assertRaises(RuntimeError):
            c.close("duplicate close")


if __name__ == "__main__":
    unittest.main()
