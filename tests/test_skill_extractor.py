from ml.skill_extractor import extract_skills


def test_extracts_canonical_skills():
    text = "Experienced in Python and Flask."

    result = extract_skills(text, ["Python", "Flask"])

    assert result == ["Python", "Flask"]


def test_extracts_skill_aliases():
    text = "Experienced in JS, ML, and NLP."

    result = extract_skills(
        text,
        ["JavaScript", "Machine Learning", "Natural Language Processing"],
    )

    assert result == [
        "JavaScript",
        "Machine Learning",
        "Natural Language Processing",
    ]


def test_matching_is_case_insensitive():
    text = "Experienced in python and JAVASCRIPT."

    result = extract_skills(text, ["Python", "JavaScript"])

    assert result == ["Python", "JavaScript"]


def test_does_not_return_duplicate_skills():
    text = "Python and JS JavaScript."

    result = extract_skills(text, ["JavaScript"])

    assert result == ["JavaScript"]


def test_does_not_match_partial_words():
    text = "Experience with CSS."

    result = extract_skills(text, ["C", "CSS"])

    assert result == ["CSS"]
