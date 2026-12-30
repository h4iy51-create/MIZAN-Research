import importlib.util
import unittest
from pathlib import Path
from urllib.request import Request

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'check_compatibility.py'
spec = importlib.util.spec_from_file_location('compat_monitor', SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class CompatibilityMonitorTests(unittest.TestCase):
    def test_rejects_non_https(self):
        result = mod.check_one({'id':'x','url':'http://agentskills.io/specification'}, {})
        self.assertEqual(result['status'], 'rejected_url')
    def test_rejects_embedded_credentials(self):
        result = mod.check_one({'id':'x','url':'https://user:pass@support.google.com/gemini'}, {})
        self.assertEqual(result['status'], 'rejected_url')
    def test_rejects_unlisted_host(self):
        result = mod.check_one({'id':'x','url':'https://example.com/'}, {})
        self.assertEqual(result['status'], 'rejected_url')
    def test_rejects_redirect_to_unlisted_host(self):
        handler = mod.AllowlistedRedirectHandler()
        with self.assertRaises(ValueError):
            handler.redirect_request(Request('https://support.google.com/'), None, 302, 'Found', {}, 'https://example.com/steal')
    def test_allows_https_redirect_to_listed_host(self):
        handler = mod.AllowlistedRedirectHandler()
        redirected = handler.redirect_request(Request('https://support.google.com/'), None, 302, 'Found', {}, 'https://support.google.com/gemini')
        self.assertEqual(redirected.full_url, 'https://support.google.com/gemini')
    def test_allowlist_contains_only_official_sources(self):
        self.assertIn('support.google.com', mod.ALLOWED_HOSTS)
        self.assertNotIn('example.com', mod.ALLOWED_HOSTS)

if __name__ == '__main__':
    unittest.main()
