import ast, importlib.util, tempfile, unittest, zipfile
from pathlib import Path

SCRIPT=Path(__file__).resolve().parents[1]/'scripts'/'validate_package.py'
spec=importlib.util.spec_from_file_location('mizan_validator',SCRIPT); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

class ValidatorSecurityTests(unittest.TestCase):
    def test_reject_parent_traversal(self):
        with self.assertRaises(ValueError): mod.safe_relpath('../outside')
    def test_reject_absolute(self):
        with self.assertRaises(ValueError): mod.safe_relpath('/etc/passwd')
    def test_reject_windows_drive(self):
        with self.assertRaises(ValueError): mod.safe_relpath('C:/secret')
    def test_accept_safe_relative(self):
        self.assertEqual(str(mod.safe_relpath('protocols/LAW.md')),'protocols/LAW.md')
    def test_read_package_version_accepts_semver(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/'MIZAN_VERSION').write_text('3.1.1\n',encoding='utf-8')
            self.assertEqual(mod.read_package_version(root),'3.1.1')

    def test_read_package_version_rejects_malformed_version(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/'MIZAN_VERSION').write_text('3.1\n',encoding='utf-8')
            with self.assertRaises(ValueError): mod.read_package_version(root)

    def test_read_package_version_requires_file(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError): mod.read_package_version(Path(td))
    def test_validator_has_no_network_or_process_imports(self):
        tree=ast.parse(SCRIPT.read_text(encoding='utf-8'))
        forbidden={'urllib','requests','httpx','socket','subprocess','shlex','ftplib','smtplib'}
        found=set()
        for n in ast.walk(tree):
            if isinstance(n,ast.Import): found.update(a.name.split('.')[0] for a in n.names)
            elif isinstance(n,ast.ImportFrom) and n.module: found.add(n.module.split('.')[0])
        self.assertFalse(found & forbidden,found & forbidden)
    def test_manifest_cannot_escape(self):
        for p in ('../x','/tmp/x','..\\x'):
            with self.assertRaises(ValueError): mod.safe_relpath(p)
    def test_zip_traversal_is_rejected_before_crc_read(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td); root=base/'mizan-universal-research'; root.mkdir()
            archive=base/'bad.zip'
            with zipfile.ZipFile(archive,'w') as z: z.writestr('../outside.txt','x')
            result=mod.validate_archive(archive,root)
            self.assertTrue(any('Unsafe ZIP member' in e for e in result.errors))
    def test_symlink_inside_skill_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)/'mizan-universal-research'; root.mkdir()
            target=Path(td)/'outside.txt'; target.write_text('secret',encoding='utf-8')
            try: (root/'link.txt').symlink_to(target)
            except (OSError,NotImplementedError): self.skipTest('Symlinks unavailable on this platform')
            result=mod.validate_tree(root)
            self.assertTrue(any('Symlink forbidden' in e for e in result.errors))

if __name__=='__main__': unittest.main()
