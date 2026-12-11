"""
Filters for printing Typst markup from jinja templates.
"""

import re

# Characters with meaning in Typst markup. `/` is included so `//` cannot open a comment;
# `-`, `+`, `=` only matter at the start of a line (list or heading markers).
TYPST_SPECIAL = re.compile(r'([\\#$*_@<>\[\]`~/])|^([-+=])', re.MULTILINE)


def escape_typst(value):
    """
    Escape Typst markup characters so data renders as literal text
    """
    return TYPST_SPECIAL.sub(lambda m: "\\" + (m.group(1) or m.group(2)), str(value))


def select_by_attr_name(array, attr, value):
    for d in array:
        if d[attr] == value:
            return d


def sort_by_attr(array, attr, reverse=False):
    if type(attr) is list:
        sorted_array = sorted(array, key=lambda x: tuple(str(x[a]) for a in attr), reverse=reverse)
    else:
        sorted_array = sorted(array, key=lambda x: str(x[a] for a in attr), reverse=reverse)
    return sorted_array


def sort_first_year(array, attr, reverse=False):
    return sorted(array, key=lambda x: int(re.findall(r'^\d{4}', str(x[attr]))[0]), reverse=reverse)


def extract_year(date_str):
    """
    Extract year from date string (supports YYYY-MM-DD, YYYY-MM, or YYYY formats)
    """
    if not date_str:
        return ""
    year_match = re.findall(r'^\d{4}', str(date_str))
    return year_match[0] if year_match else str(date_str)


def trim_university(name):
    """
    Remove "University" from university names for more concise display
    e.g., "Rice University" -> "Rice", "Columbia University" -> "Columbia"
    """
    if not name:
        return ""
    return re.sub(r'\s+University$', '', name)


def format_collaborators(collaborators: list[dict], my_role: str) -> str:
    """Format collaborator list for CV display.

    Returns a string like "PI: Elke Weber, with Robert Keohane and Sara Constantino"
    or just "with Name1, Name2, and Name3" when there's no separate PI to call out.
    """
    if not collaborators:
        return ""

    # Separate PI(s) from others
    pis = [c for c in collaborators if c.get("role") == "PI"]
    others = [c for c in collaborators if c.get("role") != "PI"]

    parts = []

    if pis and my_role != "PI":
        # Call out PI(s) when you're not a PI yourself
        pi_names = _join_names([c["name"] for c in pis])
        parts.append(f"PI: {pi_names}")
        if others:
            other_names = _join_names([c["name"] for c in others])
            parts.append(f"with {other_names}")
    else:
        # You're PI — list everyone (including other PIs) as "with"
        all_names = _join_names([c["name"] for c in collaborators])
        if all_names:
            parts.append(f"with {all_names}")

    return ", ".join(parts)


TERM_RANK = {"Spring": 1, "Summer": 2, "Fall": 3}


def sort_by_term(entries: list[dict], reverse: bool = True) -> list[dict]:
    """Sort by `year`, then by the term named in `period` (Spring < Summer < Fall).

    A `period` that names no term (e.g. "2024-2025") ranks with Spring, since an
    academic year ends in spring.
    """

    def key(e: dict) -> tuple[int, int]:
        term = next((t for t in TERM_RANK if t in str(e.get("period", ""))), "Spring")
        return (int(e["year"]), TERM_RANK[term])

    return sorted(entries, key=key, reverse=reverse)


# "NH31A - Advances in Urban Flood Risk ... I Oral" -> code, series title, part
SESSION_RE = re.compile(
    r"^(?P<code>[A-Z]+\d+[A-Z]?)\s*[-–]+\s*(?P<title>.*?)"
    r"(?:\s+(?:[IVX]+))?(?:\s+(?:Oral|Poster Summary Session|Poster))?$"
)


def group_sessions(entries: list[dict]) -> list[dict]:
    """Merge the parts of one session series at one meeting into a single entry.

    Entries sharing role, event, year, location and series title become one dict
    with `series`, `codes` (unique, in order) and `n` (number of sessions).
    Entries whose session name has no AGU-style code pass through with n = 1.
    """
    groups: dict[tuple, dict] = {}
    for e in sorted(entries, key=lambda e: e["date"]):
        m = SESSION_RE.match(e["session"])
        series = m.group("title") if m else e["session"]
        k = (e["role"], e["event"], e["date"][:4], e["location"], series)
        g = groups.setdefault(k, {**e, "series": series, "codes": [], "n": 0})
        g["n"] += 1
        if m and m.group("code") not in g["codes"]:
            g["codes"].append(m.group("code"))
    return sorted(groups.values(), key=lambda g: g["date"], reverse=True)


def sum_awards(grants: list[dict]) -> int:
    """Total of `total_award` over grants that are not in-kind."""
    return sum(
        int(g["total_award"])
        for g in grants
        if g.get("total_award") and str(g.get("in_kind", "")).lower() != "true"
    )


def _join_names(names: list[str]) -> str:
    """Join names with Oxford comma: 'A', 'A and B', 'A, B, and C'."""
    if len(names) == 0:
        return ""
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]} and {names[1]}"
    return ", ".join(names[:-1]) + f", and {names[-1]}"
