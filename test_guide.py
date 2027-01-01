"""Checks the guide itself: links, tables and the numbers that are written in two ways."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = [ROOT / 'README.md', ROOT / 'CHECKLIST.md', *sorted((ROOT / 'docs').glob('*.md'))]


def slug(title):
    """The anchor that GitHub makes from a heading."""
    return re.sub(r'[^\w\- ]', '', title.strip().lower()).replace(' ', '-')


def anchors(path):
    return {slug(m) for m in re.findall(r'^#+ (.+)$', path.read_text(encoding='utf-8'), re.M)}


class Guide(unittest.TestCase):
    def test_internal_links(self):
        for page in PAGES:
            for target in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding='utf-8')):
                if re.match(r'https?://', target):
                    continue
                name, _, anchor = target.partition('#')
                file = (page.parent / name).resolve() if name else page
                self.assertTrue(file.is_file(), f'{page.name}: {target}')
                if anchor:
                    self.assertIn(anchor, anchors(file), f'{page.name}: {target}')

    def test_only_secure_links(self):
        for page in PAGES:
            self.assertNotRegex(page.read_text(encoding='utf-8'), r'http://', page.name)

    def test_tables(self):
        for page in PAGES:
            width = None
            for n, line in enumerate(page.read_text(encoding='utf-8').splitlines(), 1):
                row = line.strip()
                if not row.startswith('|'):
                    width = None
                    continue
                cells = row.replace('\\|', '').count('|') - 1
                width = width or cells
                self.assertEqual(cells, width, f'{page.name} line {n}')

    def test_chapters_are_chained(self):
        chapters = sorted((ROOT / 'docs').glob('[0-9]*.md'))
        self.assertEqual([int(c.name[:2]) for c in chapters], list(range(1, 16)))
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        for i, c in enumerate(chapters):
            text = c.read_text(encoding='utf-8')
            self.assertTrue(text.startswith(f'# {i + 1}. '), c.name)
            self.assertIn(f'docs/{c.name}', readme)
            for other in chapters[max(0, i - 1):i] + chapters[i + 1:i + 2]:
                self.assertIn(f'({other.name})', text.split('\n\n')[1], c.name)

    def test_swapped_number(self):
        text = (ROOT / 'docs/07-graphics.md').read_text(encoding='utf-8')
        self.assertIn('0x3E9B0007', text)
        self.assertIn(bytes.fromhex('3E9B0007')[::-1].hex().upper(), text)

    def test_no_serials(self):
        for page in PAGES:
            self.assertNotRegex(page.read_text(encoding='utf-8'), r'\b(C02|F5K|W8)[A-Z0-9]{8,9}\b', page.name)


if __name__ == '__main__':
    unittest.main()
