import unittest

import hush


class HushTest(unittest.TestCase):
    def test_aws_and_password(self):
        text = "key=AKIAIOSFODNN7EXAMPLE\npassword=hunter2\n"
        out, hits = hush.redact(text)
        self.assertEqual(out, "key=[redacted]\npassword=[redacted]\n")
        self.assertEqual(hits, ["aws-access-key", "assignment"])

    def test_pem_and_bearer(self):
        text = (
            "Authorization: Bearer abcdefghijklmnop\n"
            "-----BEGIN PRIVATE KEY-----\nSECRET\n-----END PRIVATE KEY-----\n"
        )
        out, hits = hush.redact(text)
        self.assertIn("[redacted]", out)
        self.assertNotIn("SECRET", out)
        self.assertNotIn("abcdefghijklmnop", out)
        self.assertEqual(hits[0], "private-key")
        self.assertIn("bearer", hits)

    def test_leaves_plain_text(self):
        out, hits = hush.redact("the scale is 1.0\n")
        self.assertEqual(out, "the scale is 1.0\n")
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
