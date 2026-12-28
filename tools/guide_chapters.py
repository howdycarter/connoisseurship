"""Render the Markdown used in chapters/ into the standalone field guide."""
from html import escape
from itertools import groupby
import re


# Only the source formats used in the chapters. Raw HTML always stays text.
INLINE = re.compile(
    r"`([^`]+)`|\*\*([^*]+)\*\*|\*([^*]+)\*|"
    r"\[([^\]]+)\]\(([^)]+)\)|(https?://[^\s<>\"]+)"
)


def inline(text, chapters, repo):
    parts = []
    start = 0
    for match in INLINE.finditer(text):
        code, bold, italic, title, path, url = match.groups()
        parts.append(escape(text[start:match.start()]))
        start = match.end()
        if code:
            parts.append(f"<code>{escape(code)}</code>")
        elif bold:
            parts.append(f"<strong>{escape(bold)}</strong>")
        elif italic:
            parts.append(f"<em>{escape(italic)}</em>")
        elif url:
            parts.append(f'<a href="{escape(url)}">{escape(url)}</a>')
        elif path in chapters:
            parts.append(f'<a href="#chapter-{chapters[path]}">{escape(title)}</a>')
        elif re.fullmatch(r"\.\./(?:[\w-]+/)*[\w-]+\.md", path):
            parts.append(f'<a href="{repo}/{path[3:]}">{escape(title)}</a>')
        else:
            parts.append(escape(match[0]))
    parts.append(escape(text[start:]))
    return "".join(parts)


def block_type(line):
    if line.startswith("- [ ] "):
        return "checklist"
    if line.startswith("- "):
        return "ul"
    if re.match(r"\d+\. ", line):
        return "ol"
    if line.startswith("| "):
        return "table"
    if line.startswith("#"):
        return "heading"
    return "p" if line else "blank"


def table(lines, heading, render):
    def cells(line):
        return [cell.strip() for cell in line.strip("|").split("|")]

    headers, separator, *rows = map(cells, lines)
    if separator != ["---"] * len(headers) or any(len(r) != len(headers) for r in rows):
        raise ValueError(f"Invalid chapter table under {heading}")
    yield f'<div class="chapter-table" role="region" tabindex="0" aria-label="{escape(heading)}">'
    yield "<table><thead><tr>"
    for column in headers:
        yield f'<th scope="col">{render(column)}</th>'
    yield "</tr></thead><tbody>"
    for row in rows:
        yield "<tr>"
        for column, cell in zip(headers, row):
            yield f'<td data-label="{escape(column)}">{render(cell)}</td>'
        yield "</tr>"
    yield "</tbody></table></div>"


def chapter_blocks(source, chapters, repo):
    def render(text):
        return inline(text, chapters, repo)

    # The game rules use hanging indents for continuation lines.
    lines = re.sub(r"\n  +", " ", source).splitlines()
    heading = ""
    for kind, group in groupby(lines, block_type):
        if kind == "blank":
            continue
        if kind == "heading":
            for line in group:
                hashes, _, heading = line.partition(" ")
                level = min(6, len(hashes) + 2)
                yield f"<h{level}>{render(heading)}</h{level}>"
        elif kind == "table":
            yield from table(group, heading, render)
        elif kind == "p":
            yield f'<p>{render(" ".join(group))}</p>'
        elif kind == "checklist":
            yield '<ul class="checklist">'
            for line in group:
                yield f'<li><label><input type="checkbox"> {render(line[6:])}</label></li>'
            yield "</ul>"
        else:
            yield f"<{kind}>"
            for line in group:
                yield f'<li>{render(line.split(" ", 1)[1])}</li>'
            yield f"</{kind}>"


def render_chapters(root, questions, label, repo):
    chapters = {f"{key}.md": key for key in questions}
    sections = []
    for key, question in questions.items():
        source = (root / "chapters" / f"{key}.md").read_text(encoding="utf-8")
        body = "\n".join(chapter_blocks(source, chapters, repo))
        sections.append(f"""<details id="chapter-{key}" class="chapter">
  <summary><b>{escape(label(key))}</b><span>{escape(question)}</span></summary>
  <div class="chapter-body">
{body}
    <div class="references">
      <a href="#chapters">Back to chapters</a>
      <a href="{repo}/chapters/{key}.md">Read {escape(label(key))} on GitHub</a>
    </div>
  </div>
</details>""")
    return "\n".join(sections)
