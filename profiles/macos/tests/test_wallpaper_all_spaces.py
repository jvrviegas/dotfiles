"""Regressions: static-image provider choices and cache-safe wallpaper replacement."""
import hashlib
import importlib.machinery
import importlib.util
import pathlib
import plistlib
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlparse

HELPER = pathlib.Path(__file__).resolve().parents[1] / 'home/.local/bin/wallpaper-all-spaces'
loader = importlib.machinery.SourceFileLoader('wallpaper_all_spaces', str(HELPER))
spec = importlib.util.spec_from_loader(loader.name, loader)
helper = importlib.util.module_from_spec(spec)
with patch('sys.dont_write_bytecode', True):
    loader.exec_module(helper)


class WallpaperTests(unittest.TestCase):
    def test_replaced_image_gets_a_new_url_but_unchanged_image_reuses_it(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp).resolve()
            image = root / 'the-witcher.jpg'
            store = root / 'Index.plist'
            store.write_bytes(plistlib.dumps({'SystemDefault': {'Desktop': {'Content': {}}}}))

            def apply():
                with patch.object(helper, 'PLIST_PATH', str(store)), \
                     patch.object(helper.sys, 'argv', ['wallpaper-all-spaces', str(image)]), \
                     patch.object(helper.subprocess, 'run'), \
                     patch.dict(helper.os.environ, {'XDG_CACHE_HOME': str(root / 'cache')}):
                    helper.main()
                choice = plistlib.loads(store.read_bytes())['SystemDefault']['Desktop']['Content']['Choices'][0]
                return plistlib.loads(choice['Configuration'])['url']['relative']

            image.write_bytes(b'old wallpaper')
            old_url = apply()
            self.assertEqual(apply(), old_url)
            image.write_bytes(b'Moonlit Rider')
            new_url = apply()
            self.assertNotEqual(new_url, old_url, 'macOS must not reuse a stale same-path image')
            self.assertEqual(apply(), new_url)

            old_copy = pathlib.Path(unquote(urlparse(old_url).path))
            new_copy = pathlib.Path(unquote(urlparse(new_url).path))
            self.assertEqual(old_copy.read_bytes(), b'old wallpaper')
            self.assertEqual(new_copy.read_bytes(), b'Moonlit Rider')
            self.assertTrue(new_copy.is_relative_to(root / 'cache'))

    def test_replaces_provider_and_all_choices_without_touching_idle(self):
        with tempfile.TemporaryDirectory() as temp:
            image = pathlib.Path(temp) / 'wallpaper with spaces.jpg'
            image.touch()
            store = pathlib.Path(temp) / 'Index.plist'
            aerial = {'Provider': 'com.apple.wallpaper.choice.aerials',
                      'Files': [], 'Configuration': b'old'}
            desktop = {'Content': {'Choices': [aerial, aerial.copy()],
                                  'EncodedOptionValues': b'aerial-options', 'Shuffle': '$null'}}
            idle = {'Content': {'Choices': [aerial]}}
            store.write_bytes(plistlib.dumps({
                'SystemDefault': {'Desktop': desktop, 'Idle': idle},
                'Spaces': {'space': {'Default': {'Desktop': desktop}}},
                'Displays': {'screen': {'Desktop': {'Content': {}}}},
            }))
            with patch.object(helper, 'PLIST_PATH', str(store)), \
                 patch.object(helper.sys, 'argv', ['wallpaper-all-spaces', str(image)]), \
                 patch.object(helper.subprocess, 'run'), \
                 patch.dict(helper.os.environ, {'XDG_CACHE_HOME': str(pathlib.Path(temp) / 'cache')}):
                helper.main()
            revision = hashlib.sha256(image.read_bytes()).hexdigest()[:16]
            cached_image = pathlib.Path(temp) / 'cache/dotfiles/wallpapers' / f'{image.stem}-{revision}.jpg'
            self.assertEqual(cached_image.read_bytes(), image.read_bytes())
            data = plistlib.loads(store.read_bytes())
            desktops = [data['SystemDefault']['Desktop'],
                        data['Spaces']['space']['Default']['Desktop'],
                        data['Displays']['screen']['Desktop']]
            for node in desktops:
                choices = node['Content']['Choices']
                self.assertEqual(choices[0]['Provider'], 'com.apple.wallpaper.choice.image')
                self.assertEqual(len(choices), 1)
                self.assertEqual(plistlib.loads(choices[0]['Configuration'])['url']['relative'],
                                 cached_image.resolve().as_uri())
                self.assertNotIn('EncodedOptionValues', node['Content'])
            self.assertEqual(data['SystemDefault']['Idle'], idle)


if __name__ == '__main__':
    unittest.main()
