"""Build category pages and group downloadable materials by course."""

import html
from pathlib import Path
import re
import shutil
from urllib.parse import quote


MATERIALS_PATH = Path("materials")
LIST_START = "<!-- materials:start -->"
LIST_END = "<!-- materials:end -->"
HOME_START = "<!-- materials-categories:start -->"
HOME_END = "<!-- materials-categories:end -->"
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


def resource_files(materials_dir: Path):
    return sorted(
        (path.relative_to(materials_dir) for path in materials_dir.rglob("*")
         if path.is_file() and path.name.casefold() not in IGNORED_NAMES | {"index.html"}
         and not any(part.startswith(".") for part in path.relative_to(materials_dir).parts)),
        key=natural_key,
    )


def materials_sections(materials_dir: Path, files=None) -> str:
    if files is None:
        files = resource_files(materials_dir)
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


def category_title(name: str) -> str:
    words = re.sub(r"[-_]+", " ", name).split()
    return " ".join(word[:1].upper() + word[1:] for word in words)


def category_links(categories, prefix="") -> str:
    if not categories:
        return "      <p>No materials are available yet.</p>"
    return "\n".join(
        f'      <p><a href="{html.escape(prefix + quote(category.name, safe="") + "/", quote=True)}">'
        f'{html.escape(category_title(category.name))}</a></p>'
        for category in categories
    )


def replace_block(template: str, start: str, end: str, contents: str) -> str:
    if template.count(start) != 1 or template.count(end) != 1:
        raise ValueError(f"Expected one pair of {start} and {end} markers.")
    before, remaining = template.split(start)
    _, after = remaining.split(end)
    return before + start + "\n" + contents + "\n      " + end + after


def category_page(category: Path) -> str:
    title = html.escape(category_title(category.name))
    canonical = html.escape("https://mcnmtt.github.io/materials/" + quote(category.name, safe="") + "/", quote=True)
    return f'''<!doctype html>
<html lang="it">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Materiali scaricabili dei corsi: {title}.">
  <title>{title} — Materials</title>
  <link rel="canonical" href="{canonical}">
  <link rel="stylesheet" href="../../style.css">
</head>
<body class="document">
  <main>
    <h1>{title}</h1>
    <p>Materiali dei corsi. Seleziona un file per scaricarlo.</p>
{materials_sections(category)}
  </main>
  <p><a href="../">Tutte le categorie</a></p>
  <p><a href="../../">Torna alla homepage</a></p>
</body>
</html>
'''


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
    categories = sorted(
        (directory for directory in source_materials.iterdir()
         if directory.is_dir() and not directory.name.startswith(".") and resource_files(directory)),
        key=lambda directory: natural_key(Path(directory.name)),
    )
    for category in categories:
        (output / MATERIALS_PATH / category.name / "index.html").write_text(
            category_page(category), encoding="utf-8", newline="\n")

    target_page = output / MATERIALS_PATH / "index.html"
    root_files = [path for path in resource_files(source_materials) if len(path.parts) == 1]
    contents = category_links(categories)
    if root_files:
        contents = (contents + "\n\n" if categories else "") + materials_sections(source_materials, root_files)
    target_page.write_text(replace_block(target_page.read_text(encoding="utf-8"), LIST_START, LIST_END, contents),
                           encoding="utf-8", newline="\n")

    homepage = output / "index.html"
    homepage.write_text(replace_block(homepage.read_text(encoding="utf-8"), HOME_START, HOME_END,
                                     category_links(categories, "materials/")),
                        encoding="utf-8", newline="\n")
    return output


if __name__ == "__main__":
    destination = build_site(Path(__file__).resolve().parents[1])
    print(f"Static site built in {destination}")
