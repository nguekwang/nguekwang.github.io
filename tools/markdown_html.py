"""Markdown to HTML for blog posts, written for this site with the standard library only.

It reads CommonMark (https://spec.commonmark.org/) and GitHub tables, the Markdown the posts in
data/posts/ and data/own-posts/ use, and writes plain HTML that static/style.css styles. What it
leaves out on purpose:

- Raw HTML in a post is shown as text, never passed through, so a post cannot bring an inline
  style or script (tools/security_check.py).
- Link reference definitions (`[a]: url`) are not read; no post uses them.
- A table cell's alignment becomes a class (`align-left`, `align-center`, `align-right`), never a
  style attribute, and every table sits in a `.table-wrap` box that scrolls sideways on its own,
  so a wide table never widens the page on a phone.

Usage: `render(text)` returns the HTML of one post body.
"""

import html
import re
import unicodedata
from html.entities import html5 as HTML5_ENTITIES

# Columns of a tab stop, and the indent that turns a line into indented code (CommonMark 2.2, 4.4).
TAB_COLUMNS = 4
CODE_INDENT = 4
# A list item's content may start at most this many spaces after its marker; more spaces mean
# the item starts with indented code (CommonMark 5.2).
MAX_MARKER_GAP = 4
# Spaces at the end of a line that make a hard line break (CommonMark 6.7).
HARD_BREAK_SPACES = 2
# Marks a lazy continuation line (CommonMark 5.1) handed to a container's own parser: such a line
# only continues the paragraph before it and never starts a block. NUL never stays in the text.
LAZY = "\0"

ATX_HEADING = re.compile(r" {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
SETEXT_UNDERLINE = re.compile(r" {0,3}(=+|-+)[ \t]*$")
THEMATIC_BREAK = re.compile(r" {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$")
FENCE_OPEN = re.compile(r"( {0,3})(`{3,}|~{3,})(.*)$")
BLOCKQUOTE = re.compile(r" {0,3}>")
LIST_MARKER = re.compile(r"( {0,3})([-+*]|(\d{1,9})([.)]))(?=[ \t]|$)")
TABLE_DELIMITER_CELL = re.compile(r":?-+:?")

ASCII_PUNCTUATION = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
ENTITY = re.compile(r"&(?:#[0-9]{1,7}|#[xX][0-9a-fA-F]{1,6}|[A-Za-z][A-Za-z0-9]{0,31});")
AUTOLINK = re.compile(r"<([A-Za-z][A-Za-z0-9.+-]{1,31}:[^<>\x00-\x20]*)>")
EMAIL_AUTOLINK = re.compile(
    r"<([a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
    r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*)>"
)
# Link schemes never written as links; data: only for images of these types.
BAD_SCHEME = re.compile(r"(?:vbscript|javascript|file|data):", re.IGNORECASE)
GOOD_DATA = re.compile(r"data:image/(?:gif|png|jpeg|webp);", re.IGNORECASE)
# Characters kept as they are in a link address; everything else is percent-encoded.
URL_SAFE = set(";/?:@&=+$,-_.!~*'()#")
PERCENT_ESCAPE = re.compile(r"%[0-9a-fA-F]{2}")
TAG = re.compile(r"<[^>]*>")


# ---------------------------------------------------------------------------------------------
# Lines and indentation


def indent_of(line):
    """Return (columns, characters) of the leading spaces and tabs of a line."""
    cols = 0
    for i, ch in enumerate(line):
        if ch == " ":
            cols += 1
        elif ch == "\t":
            cols += TAB_COLUMNS - cols % TAB_COLUMNS
        else:
            return cols, i
    return cols, len(line)


def strip_columns(line, n):
    """Remove n columns of indentation; a tab only partly removed becomes spaces."""
    cols = 0
    for i, ch in enumerate(line):
        if cols >= n:
            return line[i:]
        if ch == " ":
            cols += 1
        elif ch == "\t":
            width = TAB_COLUMNS - cols % TAB_COLUMNS
            if cols + width > n:
                return " " * (cols + width - n) + line[i + 1 :]
            cols += width
        else:
            return line[i:]
    return ""


def is_blank(line):
    return not line.strip(" \t")


# ---------------------------------------------------------------------------------------------
# Blocks


def list_marker(line):
    """Return (ordered, bullet or delimiter, start, content column, rest) of a list item line."""
    m = LIST_MARKER.match(line)
    if not m:
        return None
    marker_end = m.end()
    rest_line = line[marker_end:]
    if is_blank(rest_line):
        content_col = marker_end + 1
        rest = ""
    else:
        _, chars = indent_of(rest_line)
        # Columns are counted from the start of the line, so a tab reaches the next tab stop.
        gap = indent_of(" " * marker_end + rest_line)[0] - marker_end
        if gap > MAX_MARKER_GAP:
            content_col = marker_end + 1
            rest = strip_columns(" " * marker_end + rest_line, content_col)
        else:
            content_col = marker_end + gap
            rest = rest_line[chars:]
    ordered = m.group(3) is not None
    kind = m.group(4) if ordered else m.group(2)
    start = int(m.group(3)) if ordered else None
    return ordered, kind, start, content_col, rest


def table_cells(line):
    """Split a table row on pipes that are not escaped; drop an empty first and last cell."""
    cells, cell, i = [], "", 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            # The escape is resolved here, so a pipe inside a code span shows without it.
            cell += "|"
            i += 2
            continue
        if ch == "|":
            cells.append(cell)
            cell = ""
        else:
            cell += ch
        i += 1
    cells.append(cell)
    if cells and not cells[0].strip():
        cells.pop(0)
    if cells and not cells[-1].strip():
        cells.pop()
    return cells


def table_aligns(line):
    """Return the alignment of each column from a delimiter row, or None if it is not one."""
    text = line.strip()
    if not text or text[0] not in "|-:" or indent_of(line)[0] >= CODE_INDENT:
        return None
    if not set(text) <= set("|-: \t"):
        return None
    aligns = []
    for cell in table_cells(text):
        cell = cell.strip()
        if not TABLE_DELIMITER_CELL.fullmatch(cell):
            return None
        if cell.startswith(":") and cell.endswith(":"):
            aligns.append("center")
        elif cell.endswith(":"):
            aligns.append("right")
        elif cell.startswith(":"):
            aligns.append("left")
        else:
            aligns.append(None)
    return aligns


def table_starts(lines, i):
    """Return the column alignments when lines[i] is a table header, else None."""
    if i + 1 >= len(lines) or "|" not in lines[i] or indent_of(lines[i])[0] >= CODE_INDENT:
        return None
    aligns = table_aligns(lines[i + 1])
    if aligns is None or len(table_cells(lines[i].strip())) != len(aligns):
        return None
    return aligns


def starts_block(line, in_paragraph):
    """True when the line starts a block that ends a paragraph (or a lazy continuation)."""
    if indent_of(line)[0] >= CODE_INDENT:
        return False
    if ATX_HEADING.match(line) or THEMATIC_BREAK.match(line) or BLOCKQUOTE.match(line):
        return True
    if FENCE_OPEN.match(line) and not fence_info_has_backtick(line):
        return True
    marker = list_marker(line)
    if marker:
        ordered, _, start, _, rest = marker
        if not in_paragraph:
            return True
        # Only a non-empty item, and for an ordered list one starting at 1, ends a paragraph.
        return bool(rest.strip()) and (not ordered or start == 1)
    return False


def fence_info_has_backtick(line):
    m = FENCE_OPEN.match(line)
    return m.group(2)[0] == "`" and "`" in m.group(3)


class Blocks:
    """Parse lines into block nodes: (kind, ...) tuples rendered by render_blocks()."""

    def __init__(self, lines):
        self.lines = lines
        self.i = 0

    def parse(self):
        """Return (nodes, loose): loose when two nodes are separated by a blank line."""
        nodes, loose, blank_before = [], False, False
        while self.i < len(self.lines):
            line = self.lines[self.i]
            if is_blank(line):
                self.i += 1
                blank_before = bool(nodes)
                continue
            node = self.block()
            if node is None:
                continue
            if blank_before:
                loose = True
            nodes.append(node)
            blank_before = False
            if node[0] == "list" and node[5]:
                # A list that ended on a blank line leaves that blank line between it and
                # the next block.
                blank_before = True
        return nodes, loose

    def block(self):
        line = self.lines[self.i]
        cols, _ = indent_of(line)
        if cols >= CODE_INDENT:
            return self.indented_code()
        fence = FENCE_OPEN.match(line)
        if fence and not fence_info_has_backtick(line):
            return self.fenced_code(fence)
        heading = ATX_HEADING.match(line)
        if heading:
            self.i += 1
            return ("heading", len(heading.group(1)), (heading.group(2) or "").strip())
        if THEMATIC_BREAK.match(line):
            self.i += 1
            return ("hr",)
        if BLOCKQUOTE.match(line):
            return self.blockquote()
        if list_marker(line):
            return self.list()
        aligns = table_starts(self.lines, self.i)
        if aligns is not None:
            return self.table(aligns)
        return self.paragraph()

    def indented_code(self):
        body, blanks = [], []
        while self.i < len(self.lines):
            line = self.lines[self.i]
            if is_blank(line):
                blanks.append(strip_columns(line, CODE_INDENT))
            elif indent_of(line)[0] >= CODE_INDENT:
                body += blanks + [strip_columns(line, CODE_INDENT)]
                blanks = []
            else:
                break
            self.i += 1
        return ("code", "", "".join(b + "\n" for b in body))

    def fenced_code(self, fence):
        indent = len(fence.group(1))
        mark = fence.group(2)
        info = fence.group(3).strip()
        self.i += 1
        body = []
        closing = re.compile(r" {0,3}" + re.escape(mark[0]) + "{" + str(len(mark)) + r",}[ \t]*$")
        while self.i < len(self.lines):
            line = self.lines[self.i]
            self.i += 1
            if closing.match(line):
                break
            body.append(strip_columns(line, min(indent, indent_of(line)[0])))
        return ("code", info, "".join(b + "\n" for b in body))

    def paragraph(self):
        start = self.i
        taken = [self.lines[start]]
        self.i += 1
        while self.i < len(self.lines):
            line = self.lines[self.i]
            if line.startswith(LAZY):
                taken.append(line[len(LAZY) :])
                self.i += 1
                continue
            underline = SETEXT_UNDERLINE.match(line)
            if underline:
                self.i += 1
                level = 1 if underline.group(1)[0] == "=" else 2
                return ("heading", level, "\n".join(taken).strip())
            if (
                is_blank(line)
                or starts_block(line, True)
                or table_starts(self.lines, self.i) is not None
            ):
                break
            taken.append(line)
            self.i += 1
        # Leading spaces of later lines are skipped by inline(), outside code spans only.
        return ("paragraph", "\n".join(taken).strip())

    def blockquote(self):
        inner, lazy_ok = [], False
        while self.i < len(self.lines):
            line = self.lines[self.i]
            m = BLOCKQUOTE.match(line)
            if m:
                rest = line[m.end() :]
                if rest.startswith(" "):
                    rest = rest[1:]
                elif rest.startswith("\t"):
                    rest = strip_columns(" " * (m.end() + 0) + rest, m.end() + 1)
                inner.append(rest)
                lazy_ok = lazy_paragraph_open(inner)
            elif lazy_ok and not is_blank(line) and not starts_block(line, True):
                inner.append(line if line.startswith(LAZY) else LAZY + line)
            else:
                break
            self.i += 1
        nodes, _ = Blocks(inner).parse()
        return ("quote", nodes)

    def list(self):
        ordered, kind, start, _, _ = list_marker(self.lines[self.i])
        items, loose, ended_blank = [], False, False
        while self.i < len(self.lines):
            line = self.lines[self.i]
            marker = list_marker(line)
            if (
                not marker
                or marker[0] != ordered
                or marker[1] != kind
                or THEMATIC_BREAK.match(line)
            ):
                break
            if items and ended_blank:
                loose = True
            item_lines, ended_blank = self.list_item(marker)
            children, item_loose = Blocks(item_lines).parse()
            loose = loose or item_loose
            items.append(children)
            if ended_blank and (self.i >= len(self.lines) or not list_marker(self.lines[self.i])):
                break
        return ("list", ordered, start, items, not loose, ended_blank)

    def list_item(self, marker):
        """Collect the lines of one item, without its indentation; consume trailing blanks."""
        _, _, _, content_col, rest = marker
        first_blank = is_blank(rest)
        lines = [rest]
        self.i += 1
        pending = []
        while self.i < len(self.lines):
            line = self.lines[self.i]
            if is_blank(line):
                if first_blank and len(lines) == 1 and not lines[0]:
                    # An item can start with at most one blank line.
                    break
                pending.append(strip_columns(line, content_col))
                self.i += 1
                continue
            cols, _ = indent_of(line)
            if cols >= content_col:
                lines += pending + [strip_columns(line, content_col)]
                pending = []
                self.i += 1
                continue
            if (
                not pending
                and not list_marker(line)
                and lazy_paragraph_open(lines)
                and not starts_block(line, True)
            ):
                lines.append(line if line.startswith(LAZY) else LAZY + line)
                self.i += 1
                continue
            break
        if first_blank and lines == [""]:
            lines = []
        return lines, bool(pending)

    def table(self, aligns):
        head = [c.strip() for c in table_cells(self.lines[self.i].strip())]
        self.i += 2
        rows = []
        while self.i < len(self.lines):
            line = self.lines[self.i]
            if is_blank(line) or starts_block(line, False) or indent_of(line)[0] >= CODE_INDENT:
                break
            cells = table_cells(line.strip())
            rows.append([(cells[c].strip() if c < len(cells) else "") for c in range(len(aligns))])
            self.i += 1
        return ("table", aligns, head, rows)


def lazy_paragraph_open(lines):
    """True when the lines collected so far end inside a paragraph, so a lazy line continues it."""
    nodes_text = [ln for ln in lines]
    if not nodes_text or is_blank(nodes_text[-1]):
        return False
    in_fence = None
    last_is_text = False
    for ln in nodes_text:
        if in_fence:
            if re.match(
                r" {0,3}" + re.escape(in_fence[0]) + "{" + str(len(in_fence)) + r",}[ \t]*$", ln
            ):
                in_fence = None
            last_is_text = False
            continue
        fence = FENCE_OPEN.match(ln)
        if fence and not fence_info_has_backtick(ln):
            in_fence = fence.group(2)
            last_is_text = False
            continue
        if is_blank(ln):
            last_is_text = False
            continue
        stripped = ln
        while BLOCKQUOTE.match(stripped):
            stripped = stripped[BLOCKQUOTE.match(stripped).end() :].lstrip(" ")
        marker = list_marker(stripped)
        if marker:
            stripped = marker[4]
        if (
            ATX_HEADING.match(stripped)
            or THEMATIC_BREAK.match(stripped)
            or is_blank(stripped)
            or (indent_of(ln)[0] >= CODE_INDENT and not last_is_text)
        ):
            last_is_text = False
            continue
        last_is_text = True
    return last_is_text and not in_fence


# ---------------------------------------------------------------------------------------------
# Inline text


def escape(text):
    return html.escape(text, quote=True).replace("&#x27;", "'")


def decode_entity(entity):
    """Return the character of an entity reference, or None when it is not a real one."""
    if entity.startswith("&#"):
        number = entity[2:-1]
        code = int(number[1:], 16) if number[:1] in "xX" else int(number)
        if code == 0 or code > 0x10FFFF or 0xD800 <= code <= 0xDFFF:
            return "\ufffd"
        return chr(code)
    return HTML5_ENTITIES.get(entity[1:])


def unescape_text(text):
    """Resolve backslash escapes and entity references in a link address or title."""
    out, i = [], 0
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text) and text[i + 1] in ASCII_PUNCTUATION:
            out.append(text[i + 1])
            i += 2
            continue
        if ch == "&":
            m = ENTITY.match(text, i)
            if m and decode_entity(m.group(0)) is not None:
                out.append(decode_entity(m.group(0)))
                i = m.end()
                continue
        out.append(ch)
        i += 1
    return "".join(out)


def normalize_url(url):
    """Percent-encode a link address, keeping escapes and the characters URLs use."""
    out, i = [], 0
    while i < len(url):
        m = PERCENT_ESCAPE.match(url, i)
        if m:
            out.append(m.group(0))
            i = m.end()
            continue
        ch = url[i]
        if ch.isascii() and (ch.isalnum() or ch in URL_SAFE):
            out.append(ch)
        else:
            out.append("".join(f"%{b:02X}" for b in ch.encode("utf-8")))
        i += 1
    return "".join(out)


def safe_url(url, image=False):
    """Return the normalized address, or None for a scheme that is never linked."""
    head = url.strip().lower()
    if BAD_SCHEME.match(head) and not (image and GOOD_DATA.match(head)):
        return None
    return normalize_url(url)


def is_punctuation(ch):
    return ch in ASCII_PUNCTUATION or unicodedata.category(ch).startswith(("P", "S"))


def is_space(ch):
    return ch.isspace() or ch == ""


class Delimiter:
    """A run of * or _ that may open or close emphasis (CommonMark 6.2)."""

    def __init__(self, ch, count, can_open, can_close):
        self.ch = ch
        self.count = count
        self.original = count
        self.can_open = can_open
        self.can_close = can_close

    def html(self):
        return self.ch * self.count


class Bracket:
    """A [ or ![ that may open a link or an image."""

    def __init__(self, image):
        self.image = image
        self.active = True

    def html(self):
        return "![" if self.image else "["


def render_nodes(nodes):
    return "".join(n if isinstance(n, str) else n.html() for n in nodes)


def process_emphasis(nodes):
    """Turn matching delimiter runs into <em> and <strong>, in place."""
    i = 0
    while i < len(nodes):
        closer = nodes[i]
        if not (isinstance(closer, Delimiter) and closer.can_close and closer.count):
            i += 1
            continue
        j = i - 1
        while j >= 0:
            opener = nodes[j]
            if (
                isinstance(opener, Delimiter)
                and opener.ch == closer.ch
                and opener.can_open
                and opener.count
            ):
                odd_match = (opener.can_close or closer.can_open) and (
                    (opener.original + closer.original) % 3 == 0
                    and not (opener.original % 3 == 0 and closer.original % 3 == 0)
                )
                if not odd_match:
                    break
            j -= 1
        if j < 0:
            i += 1
            continue
        opener = nodes[j]
        use = 2 if opener.count >= 2 and closer.count >= 2 else 1
        tag = "strong" if use == 2 else "em"
        inner = render_nodes(nodes[j + 1 : i])
        opener.count -= use
        closer.count -= use
        nodes[j + 1 : i] = [f"<{tag}>{inner}</{tag}>"]
        i = j + 2
        if opener.count == 0:
            del nodes[j]
            i -= 1
        if closer.count == 0:
            del nodes[i]


def link_destination(text, i):
    """Parse (destination "title") from text[i] == '('; return (dest, title, end) or None."""
    n = len(text)
    i += 1
    while i < n and text[i] in " \t\n":
        i += 1
    dest = ""
    if i < n and text[i] == "<":
        j = i + 1
        while j < n and text[j] not in "<>\n":
            j += 2 if text[j] == "\\" and j + 1 < n else 1
        if j >= n or text[j] != ">":
            return None
        dest = text[i + 1 : j]
        i = j + 1
    else:
        depth, j = 0, i
        while j < n:
            ch = text[j]
            if ch == "\\" and j + 1 < n and text[j + 1] in ASCII_PUNCTUATION:
                j += 2
                continue
            if ch.isspace() or ord(ch) < 0x20:
                break
            if ch == "(":
                depth += 1
            elif ch == ")":
                if depth == 0:
                    break
                depth -= 1
            j += 1
        if depth:
            return None
        dest = text[i:j]
        i = j
    title = None
    k = i
    while k < n and text[k] in " \t\n":
        k += 1
    if k < n and k > i and text[k] in "\"'(":
        close = ")" if text[k] == "(" else text[k]
        j = k + 1
        while j < n and text[j] != close:
            j += 2 if text[j] == "\\" and j + 1 < n else 1
        if j < n:
            title = text[k + 1 : j]
            k = j + 1
            while k < n and text[k] in " \t\n":
                k += 1
            i = k
    else:
        i = k
    if i >= n or text[i] != ")":
        return None
    return dest, title, i + 1


def inline(text):
    """Render the inline Markdown of a paragraph, heading or table cell."""
    nodes = []
    buf = []
    n = len(text)
    i = 0

    def flush():
        if buf:
            nodes.append(escape("".join(buf)))
            buf.clear()

    while i < n:
        ch = text[i]
        if ch == "\\":
            if i + 1 < n and text[i + 1] in ASCII_PUNCTUATION:
                buf.append(text[i + 1])
                i += 2
                continue
            if i + 1 < n and text[i + 1] == "\n":
                flush()
                nodes.append("<br />\n")
                i += 2
                while i < n and text[i] in " \t":
                    i += 1
                continue
            buf.append(ch)
            i += 1
            continue
        if ch == "`":
            run = len(re.match(r"`+", text[i:]).group(0))
            close = re.compile(r"(?<!`)" + "`" * run + r"(?!`)")
            m = close.search(text, i + run)
            if not m:
                buf.append("`" * run)
                i += run
                continue
            code = text[i + run : m.start()].replace("\n", " ")
            if code.startswith(" ") and code.endswith(" ") and code.strip(" "):
                code = code[1:-1]
            flush()
            nodes.append(f"<code>{escape(code)}</code>")
            i = m.end()
            continue
        if ch == "<":
            m = AUTOLINK.match(text, i) or EMAIL_AUTOLINK.match(text, i)
            if m:
                target = m.group(1)
                href = target if m.re is AUTOLINK else "mailto:" + target
                url = safe_url(href)
                if url is not None:
                    flush()
                    nodes.append(f'<a href="{escape(url)}">{escape(target)}</a>')
                    i = m.end()
                    continue
            buf.append(ch)
            i += 1
            continue
        if ch == "&":
            m = ENTITY.match(text, i)
            if m and decode_entity(m.group(0)) is not None:
                buf.append(decode_entity(m.group(0)))
                i = m.end()
                continue
            buf.append(ch)
            i += 1
            continue
        if ch in "*_":
            run = len(re.match(re.escape(ch) + "+", text[i:]).group(0))
            before = text[i - 1] if i > 0 else ""
            after = text[i + run] if i + run < n else ""
            left = not is_space(after) and (
                not is_punctuation(after) or is_space(before) or is_punctuation(before)
            )
            right = not is_space(before) and (
                not is_punctuation(before) or is_space(after) or is_punctuation(after)
            )
            if ch == "*":
                can_open, can_close = left, right
            else:
                can_open = left and (not right or is_punctuation(before))
                can_close = right and (not left or is_punctuation(after))
            flush()
            nodes.append(Delimiter(ch, run, can_open, can_close))
            i += run
            continue
        if ch == "!" and i + 1 < n and text[i + 1] == "[":
            flush()
            nodes.append(Bracket(True))
            i += 2
            continue
        if ch == "[":
            flush()
            nodes.append(Bracket(False))
            i += 1
            continue
        if ch == "]":
            flush()
            i = close_bracket(text, i, nodes)
            continue
        if ch == "\n":
            spaces = 0
            while buf and buf[-1] == " ":
                buf.pop()
                spaces += 1
            flush()
            nodes.append("<br />\n" if spaces >= HARD_BREAK_SPACES else "\n")
            i += 1
            while i < n and text[i] in " \t":
                i += 1
            continue
        buf.append(ch)
        i += 1
    flush()
    process_emphasis(nodes)
    return render_nodes(nodes)


def close_bracket(text, i, nodes):
    """Handle a ] at text[i]: make a link or image, or keep it as text. Return the next index."""
    opener_at = None
    for k in range(len(nodes) - 1, -1, -1):
        if isinstance(nodes[k], Bracket):
            opener_at = k
            break
    if opener_at is None:
        nodes.append("]")
        return i + 1
    opener = nodes[opener_at]
    parsed = (
        link_destination(text, i + 1)
        if opener.active and i + 1 < len(text) and text[i + 1] == "("
        else None
    )
    url = None
    if parsed:
        url = safe_url(unescape_text(parsed[0]), image=opener.image)
    if parsed is None or url is None:
        nodes[opener_at] = opener.html()
        nodes.append("]")
        return i + 1
    dest, title, end = parsed
    inner = nodes[opener_at + 1 :]
    process_emphasis(inner)
    content = render_nodes(inner)
    title_attr = f' title="{escape(unescape_text(title))}"' if title is not None else ""
    if opener.image:
        alt = html.unescape(TAG.sub("", content))
        result = f'<img src="{escape(url)}" alt="{escape(alt)}"{title_attr} />'
    else:
        result = f'<a href="{escape(url)}"{title_attr}>{content}</a>'
        # Links cannot hold links: earlier [ openers become text.
        for node in nodes[:opener_at]:
            if isinstance(node, Bracket) and not node.image:
                node.active = False
    del nodes[opener_at:]
    nodes.append(result)
    return end


# ---------------------------------------------------------------------------------------------
# Rendering


def render_blocks(nodes, tight=False):
    out = []
    for k, node in enumerate(nodes):
        kind = node[0]
        if kind == "paragraph":
            if tight:
                out.append(inline(node[1]))
            else:
                out.append(f"<p>{inline(node[1])}</p>\n")
            continue
        # In a tight item a block starts on a new line, except code right after text.
        if tight and (k == 0 or (nodes[k - 1][0] == "paragraph" and kind != "code")):
            out.append("\n")
        out.append(render_block(node))
    return "".join(out)


def render_block(node):
    kind = node[0]
    if kind == "heading":
        level = node[1]
        return f"<h{level}>{inline(node[2])}</h{level}>\n"
    if kind == "hr":
        return "<hr />\n"
    if kind == "code":
        info = unescape_text(node[1].split()[0]) if node[1].split() else ""
        lang = f' class="language-{escape(info)}"' if info else ""
        return f"<pre><code{lang}>{escape(node[2])}</code></pre>\n"
    if kind == "quote":
        return f"<blockquote>\n{render_blocks(node[1])}</blockquote>\n"
    if kind == "list":
        _, ordered, start, items, tight, _ = node
        tag = "ol" if ordered else "ul"
        attr = f' start="{start}"' if ordered and start != 1 else ""
        body = []
        for children in items:
            if not children:
                body.append("<li></li>\n")
            elif tight:
                body.append(f"<li>{render_blocks(children, tight=True)}</li>\n")
            else:
                body.append(f"<li>\n{render_blocks(children)}</li>\n")
        return f"<{tag}{attr}>\n{''.join(body)}</{tag}>\n"
    if kind == "table":
        _, aligns, head, rows = node

        def row(cells, cell_tag):
            parts = []
            for align, cell in zip(aligns, cells, strict=True):
                cls = f' class="align-{align}"' if align else ""
                parts.append(f"<{cell_tag}{cls}>{inline(cell)}</{cell_tag}>\n")
            return "<tr>\n" + "".join(parts) + "</tr>\n"

        body = f"<tbody>\n{''.join(row(r, 'td') for r in rows)}</tbody>\n" if rows else ""
        return (
            f'<div class="table-wrap"><table>\n<thead>\n{row(head, "th")}</thead>\n'
            f"{body}</table>\n</div>\n"
        )
    raise ValueError(f"unknown block {kind}")


def render(text):
    """Return the HTML of a Markdown post body."""
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\0", "\ufffd")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        # The line break that ends the last line starts no new line.
        lines.pop()
    nodes, _ = Blocks(lines).parse()
    return render_blocks(nodes)
