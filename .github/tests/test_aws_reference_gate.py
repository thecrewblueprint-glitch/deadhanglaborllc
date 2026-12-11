"""Synthetic and source-reference tests for non-destructive AWS exit guard."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from aws_reference_gate import audit, scan


def baseline():
    return {"schema_version": "deadhang-aws-static-asset-inventory/1.0.0",
            "unique_external_urls": 1,
            "asset_rows": [{"url": "https://d111.cloudfront.net/example.jpg"}]}


class WebsiteAwsGate(unittest.TestCase):
    def test_legacy_references_can_remain_until_verified_cutover(self):
        observed = {"https://d111.cloudfront.net/example.jpg": {"index.html"}}
        self.assertTrue(audit(baseline(), observed)["ok"])
        self.assertFalse(audit(baseline(), observed, require_zero=True)["ok"])

    def test_replacement_can_remove_known_urls(self):
        result = audit(baseline(), {}, require_zero=True)
        self.assertTrue(result["ok"])
        self.assertEqual(result["remaining_known_urls"], 0)

    def test_unapproved_new_host_is_blocked_without_logging_urls(self):
        observed = {"https://private.s3.us-east-1.amazonaws.com/object?token=SECRET": {"index.html"}}
        result = audit(baseline(), observed)
        self.assertFalse(result["ok"])
        self.assertEqual(result["new_aws_url_count"], 1)
        self.assertNotIn("SECRET", json.dumps(result))
        self.assertNotIn("private.s3", json.dumps(result))

    def test_source_scan_detects_new_cloudfront_and_s3_without_scanning_docs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text('<img src="https://d111.cloudfront.net/example.jpg">')
            (root / "css").mkdir()
            (root / "css/style.css").write_text('body{background:url(//d222.cloudfront.net/hero.jpg)}')
            (root / "docs").mkdir()
            (root / "docs/old.html").write_text('<img src="https://d333.cloudfront.net/old.jpg">')
            found = scan(root)
            self.assertEqual(set(found), {
                "https://d111.cloudfront.net/example.jpg",
                "https://d222.cloudfront.net/hero.jpg",
            })
            self.assertEqual(found["https://d111.cloudfront.net/example.jpg"], {"index.html"})

    def test_escaped_new_aws_references_are_denied_without_logging(self):
        cases = {
            "index.html": '<img src="https:&#47;&#47;new.cloudfront.net/image.jpg?token=SECRET">',
            "script.js": r'const url = "https:\/\/new.s3.amazonaws.com/object?token=SECRET";',
        }
        for name, content in cases.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / name).write_text(content, encoding="utf-8")
                observed = scan(root)
                self.assertEqual(len(observed), 1)
                for require_zero in (False, True):
                    result = audit(baseline(), observed, require_zero=require_zero)
                    self.assertFalse(result["ok"])
                    self.assertFalse(result["zero_aws_refs"])
                    self.assertEqual(result["new_aws_url_count"], 1)
                    self.assertNotIn("SECRET", json.dumps(result))

    def test_escaped_known_aws_reference_preserves_legacy_allowance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text('<img src="https:&#x2f;&#x2f;d111.cloudfront.net/example.jpg">', encoding="utf-8")
            (root / "script.js").write_text(r'const url = "https:\/\/d111.cloudfront.net/example.jpg";', encoding="utf-8")
            observed = scan(root)
            self.assertEqual(observed, {"https://d111.cloudfront.net/example.jpg": {"index.html", "script.js"}})
            self.assertTrue(audit(baseline(), observed)["ok"])
            self.assertFalse(audit(baseline(), observed, require_zero=True)["ok"])

    def test_query_only_aws_url_does_not_inherit_bare_host_allowance(self):
        b = baseline()
        b["asset_rows"][0]["url"] = "https://fixture.cloudfront.net"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text(
                '<img src="https://fixture.cloudfront.net?token=SYNTHETIC">', encoding="utf-8")
            observed = scan(root)
            self.assertEqual(set(observed), {"https://fixture.cloudfront.net?token=SYNTHETIC"})
            result = audit(b, observed)
            self.assertFalse(result["ok"])
            self.assertNotIn("SYNTHETIC", json.dumps(result))

    def test_host_suffix_is_not_aws_and_port_is_not_truncated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text(
                '<img src="https://fixture.cloudfront.net.example.org/a">'
                '<img src="https://fixture.cloudfront.net:443/a">', encoding="utf-8")
            self.assertEqual(set(scan(root)), {"https://fixture.cloudfront.net:443/a"})

    def test_baseline_integrity_is_not_silently_ignored(self):
        b = baseline()
        b["unique_external_urls"] = 99
        with self.assertRaisesRegex(ValueError, "inconsistent"):
            audit(b, {})


if __name__ == "__main__":
    unittest.main()
