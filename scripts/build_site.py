"""Build the static site and group downloadable resources by materials folder."""

import html
from pathlib import Path
import re
import shutil
from urllib.parse import quote


MATERIALS_PATH = Path("materials")
LIST_START = "<!-- materials:start -->"
LIST_END = "<!-- materials:end -->"
IGNORED_NAMES = {"readme.md", "thumbs.db"}


def natural_key(path: Path):
    return [int(part) if part.isdigit() else part.casefold()
            for part in re.split(r"(\d+)", path.as_posix())]


def file_size(size: int) -> str:
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / (1024 * 1024):.1f} MB"


def materials_sections(materials_dir: Path) -> str:
    files = sorted(
        (path.relative_to(materials_dir) for path in materials_dir.rglob("*")
         if path.is_file() and path.name.casefold() not in IGNORED_NAMES | {"index.html"}
         and not any(part.startswith(".") for part in path.relative_to(materials_dir).parts)),
        key=natural_key,
    )
    if not files:
        return "      <p>No materials are available yet.</p>"

    groups = {}
    for relative in files:
        folder = relative.parts[0] if len(relative.parts) > 1 else None
        groups.setdefault(folder, []).append(relative)

    folders = sorted((folder for folder in groups if folder is not None),
                     key=lambda folder: natural_key(Path(folder)))
    if None in groups:
        folders.insert(0, None)

    sections = []
    for number, folder in enumerate(folders, 1):
        title = html.escape(folder if folder is not None else "General materials")
        heading_id = f"materials-group-{number}"
        lines = [f'      <section aria-labelledby="{heading_id}">',
                 f'        <h2 id="{heading_id}">{title}</h2>',
                 '        <ul class="materials-list">']
        for relative in groups[folder]:
            label = html.escape(relative.name)
            href = html.escape(quote(relative.as_posix(), safe="/"), quote=True)
            size = file_size((materials_dir / relative).stat().st_size)
            file_type = html.escape(relative.suffix.removeprefix(".").upper() or "FILE")
            lines.append(f'          <li><a href="{href}" download>{label}</a> ({file_type}, {size})</li>')
        lines.extend(["        </ul>", "      </section>"])
        sections.append("\n".join(lines))
    return "\n\n".join(sections)


def ignored_public_files(directory, names):
    return [name for name in names if name.startswith(".") or name.casefold() in IGNORED_NAMES]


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
            shutil.copytree(source, output / directory, ignore=ignored_public_files)

    source_materials = root / MATERIALS_PATH
    target_page = output / MATERIALS_PATH / "index.html"
    template = target_page.read_text(encoding="utf-8")
    if template.count(LIST_START) != 1 or template.count(LIST_END) != 1:
        raise ValueError("The materials page must contain one pair of materials list markers.")
    before, remaining = template.split(LIST_START)
    _, after = remaining.split(LIST_END)
    target_page.write_text(
        before + LIST_START + "\n" + materials_sections(source_materials) + "\n      " + LIST_END + after,
        encoding="utf-8",
        newline="\n",
    )
    return output


if __name__ == "__main__":
    destination = build_site(Path(__file__).resolve().parents[1])
    print(f"Static site built in {destination}")
