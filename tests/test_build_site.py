from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import unquote

from scripts.build_site import build_site, MATERIALS_PATH, LIST_END, LIST_START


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
        self.course = self.root / MATERIALS_PATH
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
        page = (output / MATERIALS_PATH / "index.html").read_text(encoding="utf-8")
        self.assertIn("No materials are available yet.", page)
        self.assertNotIn("Old list", page)
        self.assertFalse((output / "README.md").exists())
        self.assertFalse((output / MATERIALS_PATH / "README.md").exists())
        self.assertTrue((output / "index.html").is_file())
        self.assertTrue((output / "style.css").is_file())

    def test_downloads_are_sorted_encoded_and_match_copied_files(self):
        names = ["10 - Language models.pptx", "2 - RAG & sicurezza è.PPTX", "extra/3 - Agent's notes.pptx", "1 - Incontro.PDF", "4 - Notes.txt"]
        for name in names:
            path = self.course / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"Presentation download content")
        (self.course / ".draft.pptx").write_text("Hidden draft", encoding="utf-8")
        (self.course / "README.md").write_text("Upload instructions", encoding="utf-8")
        output = build_site(self.root)
        page = (output / MATERIALS_PATH / "index.html").read_text(encoding="utf-8")
        parser = DownloadLinks()
        parser.feed(page)
        self.assertEqual([unquote(href) for href in parser.downloads], [names[3], names[1], names[4], names[0], names[2]])
        self.assertIn("RAG &amp; sicurezza è.PPTX", page)
        self.assertIn("%26", parser.downloads[1])
        self.assertIn("(PDF, ", page)
        self.assertIn("(PPTX, ", page)
        self.assertIn("(TXT, ", page)
        self.assertNotIn(".draft.pptx", page)
        self.assertNotIn("README.md", page)
        for href in parser.downloads:
            relative = unquote(href)
            self.assertEqual((output / MATERIALS_PATH / relative).read_bytes(), (self.course / relative).read_bytes())

    def test_rebuild_removes_deleted_presentations(self):
        presentation = self.course / "01 - Introduction.pptx"
        presentation.write_bytes(b"Download content")
        output = build_site(self.root)
        self.assertTrue((output / MATERIALS_PATH / presentation.name).exists())
        presentation.unlink()
        output = build_site(self.root)
        self.assertFalse((output / MATERIALS_PATH / presentation.name).exists())
        self.assertIn("No materials are available yet.",
                      (output / MATERIALS_PATH / "index.html").read_text(encoding="utf-8"))

    def test_nonempty_folders_become_named_sections(self):
        for name in ["Corso & Ricerca/01 - Introduzione.pdf", "Corso & Ricerca/extra/02 - Risorse.zip", "Secondo corso/Slides.pptx"]:
            path = self.course / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"Course resource")
        empty = self.course / "Corso vuoto"
        empty.mkdir()
        (empty / "README.md").write_text("Instructions", encoding="utf-8")
        output = build_site(self.root)
        page = (output / MATERIALS_PATH / "index.html").read_text(encoding="utf-8")
        self.assertIn(">Corso &amp; Ricerca</h2>", page)
        self.assertIn(">Secondo corso</h2>", page)
        self.assertNotIn("Corso vuoto", page)
        self.assertNotIn("General materials", page)
        self.assertIn("(ZIP, ", page)
        self.assertLess(page.index(">Corso &amp; Ricerca</h2>"), page.index("Introduzione.pdf"))
        self.assertLess(page.index("Risorse.zip"), page.index(">Secondo corso</h2>"))

    def test_moving_a_folder_updates_heading_and_download_path(self):
        original = self.course / "Old course"
        original.mkdir()
        (original / "Slides.pdf").write_bytes(b"Course resource")
        build_site(self.root)
        original.rename(self.course / "New course")
        output = build_site(self.root)
        page = (output / MATERIALS_PATH / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("Old course", page)
        self.assertNotIn("Old%20course", page)
        self.assertIn(">New course</h2>", page)
        self.assertIn('href="New%20course/Slides.pdf"', page)
        self.assertFalse((output / MATERIALS_PATH / "Old course").exists())
        self.assertTrue((output / MATERIALS_PATH / "New course/Slides.pdf").is_file())


if __name__ == "__main__":
    unittest.main()
