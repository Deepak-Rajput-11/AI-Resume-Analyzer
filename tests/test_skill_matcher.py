from ml.skill_matcher import compare_skills, calculate_match_percentage


def test_compare_skills():
    resume_skills = ["Python", "Flask", "SQL"]
    jd_skills = ["Python", "Flask", "SQL", "Git"]

    matching, missing = compare_skills(resume_skills, jd_skills)

    assert matching == ["Python", "Flask", "SQL"]
    assert missing == ["Git"]


def test_alternative_skill_is_satisfied():
    resume_skills = ["Python", "Flask"]
    jd_skills = ["Python", "Flask", "Django"]

    matching, missing = compare_skills(resume_skills, jd_skills)

    assert matching == ["Python", "Flask"]
    assert missing == []


def test_alternative_skills_count_as_one_requirement():
    matching_skills = ["Python", "Flask"]
    jd_skills = ["Python", "Flask", "Django", "Git"]

    percentage = calculate_match_percentage(matching_skills, jd_skills)

    assert percentage == 66.67


def test_missing_alternative_group():
    resume_skills = ["Python"]
    jd_skills = ["Python", "Flask", "Django"]

    matching, missing = compare_skills(resume_skills, jd_skills)

    assert matching == ["Python"]
    assert missing == ["Flask"]


def test_empty_job_description():
    percentage = calculate_match_percentage([], [])

    assert percentage == 0


def test_resume_alternative_matches_single_jd_skill():
    resume_skills = ["Python", "Django"]
    jd_skills = ["Python", "Flask"]

    matching, missing = compare_skills(resume_skills, jd_skills)

    assert matching == ["Python", "Django"]
    assert missing == []


def test_alternative_skill_is_not_duplicated():
    resume_skills = ["Python", "Django"]
    jd_skills = ["Python", "Flask", "Django"]

    matching, missing = compare_skills(resume_skills, jd_skills)

    assert matching == ["Python", "Django"]
    assert missing == []
