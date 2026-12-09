import re

from ml.skills import SKILL_ALIASES


def extract_skills(text, skills):
    found_skills = set()

    # Check canonical skill names.
    for skill in skills:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.add(skill)

    # Check aliases and convert them to canonical names.
    for alias, canonical_skill in SKILL_ALIASES.items():
        pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.add(canonical_skill)

    return [skill for skill in skills if skill in found_skills]
