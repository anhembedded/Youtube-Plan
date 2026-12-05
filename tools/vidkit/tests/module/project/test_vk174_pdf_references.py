"""VK-174: project PDF page trees must refer to the actual page objects."""
from pathlib import Path
import re
import tempfile
import unittest

from PIL import Image
from vidkit.project.impl.chrome_html_renderer import PillowPdfBookletWriter


class TestPdfReferences(unittest.TestCase):
    def test_regression_pdf_kids_resolve_to_pages_and_images(self):
        """VK-174, EPIC-042E Owner Review 2026-12-05: Poppler rejected off-by-one references."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pngs = []
            for i, color in enumerate(('red', 'blue')):
                p = root/f'page-{i}.png'
                Image.new('RGB', (12, 17), color).save(p)
                pngs.append(p)
            data = PillowPdfBookletWriter().write_pdf(pngs, root/'booklet.pdf').read_bytes()
        objects = {int(n): body for n, body in re.findall(rb'(\d+) 0 obj\n(.*?)\nendobj', data, re.S)}
        kids = re.search(rb'/Kids \[(.*?)\]', objects[2]).group(1)
        page_ids = [int(n) for n in re.findall(rb'(\d+) 0 R', kids)]
        self.assertEqual(len(page_ids), 2)
        for page_id in page_ids:
            page = objects[page_id]
            self.assertIn(b'/Type /Page ', page)
            image_id = int(re.search(rb'/Im0 (\d+) 0 R', page).group(1))
            content_id = int(re.search(rb'/Contents (\d+) 0 R', page).group(1))
            self.assertIn(b'/Subtype /Image', objects[image_id])
            self.assertIn(b'/Width 12 /Height 17', objects[image_id])
            self.assertIn(b'/Im0 Do', objects[content_id])


if __name__ == '__main__':
    unittest.main()
