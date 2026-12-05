"""Build the static site and generate the course's PPTX and PDF download list."""

import html
from pathlib import Path
import re
import shutil
from urllib.parse import quote


COURSE_PATH = Path("materials")
LIST_START = "<!-- presentations:start -->"
LIST_END = "<!-- presentations:end -->"
DOWNLOAD_TYPES = {".pptx": "PPTX", ".pdf": "PDF"}


def natural_key(path: Path):
    return [int(part) if part.isdigit() else part.casefold()
            for part in re.split(r"(\d+)", path.as_posix())]


def file_size(size: int) -> str:
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / (1024 * 1024):.1f} MB"


def presentation_list(course_dir: Path) -> str:
    files = sorted(
        (path.relative_to(course_dir) for path in course_dir.rglob("*")
         if path.is_file() and path.suffix.casefold() in DOWNLOAD_TYPES
         and not any(part.startswith(".") for part in path.relative_to(course_dir).parts)),
        key=natural_key,
    )
    if not files:
        return "      <p>No presentations are available yet.</p>"

    items = []
    for relative in files:
        label = html.escape(relative.name)
        href = html.escape(quote(relative.as_posix(), safe="/"), quote=True)
        size = file_size((course_dir / relative).stat().st_size)
        file_type = DOWNLOAD_TYPES[relative.suffix.casefold()]
        items.append(f'        <li><a href="{href}" download>{label}</a> ({file_type}, {size})</li>')
    return '      <ul class="materials-list">\n' + "\n".join(items) + "\n      </ul>"


def build_site(root: Path) -> Path:
    root = root.resolve()
    output = root / "_site"
    # Only replace this known generated directory inside the source checkout.
    if output.resolve() != output:
        raise ValueError("The _site output directory must not be a symbolic link.")
    if output.exists():
        shutil.rmtree(output)
    output.mkdir()

    for pattern in ("*.html", "*.css", "*.js", "*.ico", "robots.txt", "sitemap.xml", ".nojekyll"):
        for path in root.glob(pattern):
            if path.is_file():
                shutil.copy2(path, output / path.name)
    for directory in ("assets", "materials"):
        source = root / directory
        if source.is_dir():
            shutil.copytree(source, output / directory,
                            ignore=shutil.ignore_patterns("README.md", ".gitkeep", ".DS_Store", "Thumbs.db"))

    source_course = root / COURSE_PATH
    target_page = output / COURSE_PATH / "index.html"
    template = target_page.read_text(encoding="utf-8")
    if template.count(LIST_START) != 1 or template.count(LIST_END) != 1:
        raise ValueError("The materials page must contain one pair of presentation list markers.")
    before, remaining = template.split(LIST_START)
    _, after = remaining.split(LIST_END)
    target_page.write_text(
        before + LIST_START + "\n" + presentation_list(source_course) + "\n      " + LIST_END + after,
        encoding="utf-8",
        newline="\n",
    )
    return output


if __name__ == "__main__":
    destination = build_site(Path(__file__).resolve().parents[1])
    print(f"Static site built in {destination}")
