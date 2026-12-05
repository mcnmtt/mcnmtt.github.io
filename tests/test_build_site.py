from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import unquote

from scripts.build_site import build_site, COURSE_PATH, LIST_END, LIST_START


class DownloadLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.downloads = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "a" and "download" in attributes:
            self.downloads.append(attributes["href"])


class BuildSiteTests(unittest.TestCase):
    def setUp(self):
        self.temporary = TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.course = self.root / COURSE_PATH
        self.course.mkdir(parents=True)
        (self.root / "index.html").write_text("<h1>Homepage</h1>", encoding="utf-8")
        (self.root / "style.css").write_text("body { color: black; }", encoding="utf-8")
        (self.course / "index.html").write_text(
            f"<!doctype html><html><body>{LIST_START}Old list{LIST_END}</body></html>",
            encoding="utf-8",
        )

    def test_empty_course_has_clear_message_and_excludes_source_files(self):
        (self.root / "README.md").write_text("Documentation", encoding="utf-8")
        (self.course / "README.md").write_text("Upload instructions", encoding="utf-8")
        output = build_site(self.root)
        page = (output / COURSE_PATH / "index.html").read_text(encoding="utf-8")
        self.assertIn("No presentations are available yet.", page)
        self.assertNotIn("Old list", page)
        self.assertFalse((output / "README.md").exists())
        self.assertFalse((output / COURSE_PATH / "README.md").exists())
        self.assertTrue((output / "index.html").is_file())
        self.assertTrue((output / "style.css").is_file())

    def test_downloads_are_sorted_encoded_and_match_copied_files(self):
        names = ["10 - Language models.pptx", "2 - RAG & sicurezza è.PPTX", "extra/3 - Agent's notes.pptx", "1 - Incontro.PDF"]
        for name in names:
            path = self.course / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"Presentation download content")
        (self.course / "notes.txt").write_text("Not a presentation", encoding="utf-8")
        output = build_site(self.root)
        page = (output / COURSE_PATH / "index.html").read_text(encoding="utf-8")
        parser = DownloadLinks()
        parser.feed(page)
        self.assertEqual([unquote(href) for href in parser.downloads], [names[3], names[1], names[0], names[2]])
        self.assertIn("RAG &amp; sicurezza è.PPTX", page)
        self.assertIn("%26", parser.downloads[1])
        self.assertIn("(PDF, ", page)
        self.assertIn("(PPTX, ", page)
        self.assertNotIn("notes.txt", page)
        for href in parser.downloads:
            relative = unquote(href)
            self.assertEqual((output / COURSE_PATH / relative).read_bytes(), (self.course / relative).read_bytes())

    def test_rebuild_removes_deleted_presentations(self):
        presentation = self.course / "01 - Introduction.pptx"
        presentation.write_bytes(b"Download content")
        output = build_site(self.root)
        self.assertTrue((output / COURSE_PATH / presentation.name).exists())
        presentation.unlink()
        output = build_site(self.root)
        self.assertFalse((output / COURSE_PATH / presentation.name).exists())
        self.assertIn("No presentations are available yet.",
                      (output / COURSE_PATH / "index.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
