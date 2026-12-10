import re

from ml.skills import SKILL_ALIASES


def extract_skills(text, skills):
    matches = []

    # Find canonical skill names.
    for skill in skills:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        for match in re.finditer(pattern, text, re.IGNORECASE):
            matches.append((match.start(), match.end(), skill))

    # Find aliases and map them to canonical skill names.
    for alias, canonical_skill in SKILL_ALIASES.items():
        pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

        for match in re.finditer(pattern, text, re.IGNORECASE):
            matches.append((match.start(), match.end(), canonical_skill))

    # Give priority to longer matches.
    matches.sort(key=lambda item: item[1] - item[0], reverse=True)

    found_skills = set()
    used_spans = []

    for start, end, skill in matches:
        overlaps = any(
            start < used_end and end > used_start for used_start, used_end in used_spans
        )

        if not overlaps:
            found_skills.add(skill)
            used_spans.append((start, end))

    # Preserve the original skill database order.
    return [skill for skill in skills if skill in found_skills]
