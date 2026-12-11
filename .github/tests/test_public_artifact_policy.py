"""Owner publication policy (2026-12-05): private by default for credentials and
certificates, internal instructions and internal audits; this release publishes
business content and public images only, with all resume PDFs withheld.
Offline checks of the committed reviewed manifest and Pages build exclusions."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / '.github/public-artifact-manifest.json'
DIGEST = ROOT / '.github/public-artifact-manifest.sha256'
WORKFLOW = ROOT / '.github/workflows/pages.yml'
EXCLUDES = ['*.pdf', '/js/resume-pdf.js', '/CLAUDE.md', '/NOTICE.md', '/docs/', '/credentials/', '/assets/credentials/',
            '/assets/Aaron_Bowman_Deadhang_Labor_Travel_Resume.pdf']
PRIVATE_PREFIXES = ('credentials/', 'assets/credentials/', 'docs/', '.github/', 'preview/')
PRIVATE_FILES = {'CLAUDE.md', 'AGENTS.md', 'NOTICE.md', 'README.md', 'LICENSE',
                 'assets/Aaron_Bowman_Deadhang_Labor_Travel_Resume.pdf'}


class PublicArtifactPolicy(unittest.TestCase):
    def setUp(self):
        self.raw = MANIFEST.read_bytes()
        self.rows = json.loads(self.raw)

    def test_manifest_digest_sidecar_matches(self):
        self.assertEqual(hashlib.sha256(self.raw).hexdigest(), DIGEST.read_text().strip())

    def test_private_categories_absent_from_manifest(self):
        for row in self.rows:
            path = row['path']
            self.assertFalse(path.startswith(PRIVATE_PREFIXES), path)
            self.assertNotIn(path, PRIVATE_FILES)

    def test_no_public_resume_or_reviewed_document_in_this_release(self):
        self.assertFalse([r for r in self.rows if 'publication_review' in r])
        self.assertFalse([r for r in self.rows if r['path'].lower().endswith('.pdf') or r['path'] == 'js/resume-pdf.js'])
        self.assertIn('Request resume', (ROOT / 'index.html').read_text(encoding='utf-8'))

    def test_both_build_steps_apply_exclusions(self):
        text = WORKFLOW.read_text(encoding='utf-8')
        for pattern in EXCLUDES:
            self.assertEqual(text.count(f"--exclude='{pattern}'"), 2, pattern)
        self.assertEqual(text.count('--reviewed-manifest .github/public-artifact-manifest.json'), 2)

    def test_public_pages_do_not_link_unpublished_documents(self):
        for page in ROOT.glob('*.html'):
            text = page.read_text(encoding='utf-8-sig')
            self.assertNotIn('credentials/', text, page.name)
            self.assertNotRegex(text, r'(?i)Travel_Resume[^"\s]*\.pdf', page.name)
            self.assertNotIn('resume-pdf.js', text, page.name)


if __name__ == '__main__':
    unittest.main()
