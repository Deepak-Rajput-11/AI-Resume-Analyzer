from ml.skills import ALTERNATIVE_SKILL_GROUPS


def compare_skills(resume_skills, jd_skills):
    matching_skills = []
    missing_skills = []
    processed_groups = set()

    # Find exact matches and alternative matches.
    for skill in jd_skills:
        if skill in resume_skills:
            if skill not in matching_skills:
                matching_skills.append(skill)
            continue

        group = next(
            (group for group in ALTERNATIVE_SKILL_GROUPS if skill in group), None
        )

        if group:
            for alternative in group:
                if alternative in resume_skills and alternative not in matching_skills:
                    matching_skills.append(alternative)

    # Find missing requirements.
    for skill in jd_skills:
        group = next(
            (group for group in ALTERNATIVE_SKILL_GROUPS if skill in group), None
        )

        if group:
            group_key = tuple(group)

            if group_key in processed_groups:
                continue

            processed_groups.add(group_key)

            if not any(item in resume_skills for item in group):
                missing_skills.append(skill)

        elif skill not in resume_skills:
            missing_skills.append(skill)

    return matching_skills, missing_skills


def calculate_match_percentage(matching_skills, jd_skills):
    if not jd_skills:
        return 0

    total_requirements = 0
    matched_requirements = 0
    processed_groups = set()

    for skill in jd_skills:
        group = next(
            (group for group in ALTERNATIVE_SKILL_GROUPS if skill in group), None
        )

        if group:
            group_key = tuple(group)

            if group_key in processed_groups:
                continue

            processed_groups.add(group_key)
            total_requirements += 1

            if any(item in matching_skills for item in group):
                matched_requirements += 1

        else:
            total_requirements += 1

            if skill in matching_skills:
                matched_requirements += 1

    percentage = (matched_requirements / total_requirements) * 100

    return round(percentage, 2)
