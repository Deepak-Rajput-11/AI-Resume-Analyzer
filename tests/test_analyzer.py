from ml.analyzer import analyze_resume


def test_analyze_resume():
    resume_path = "Main_Resume.pdf"

    jd_text = """
    Python Developer

    Required Skills:
    Python, Flask, SQL, Django, Git, Pandas
    """

    results = analyze_resume(resume_path, jd_text)

    assert "resume_skills" in results
    assert "jd_skills" in results
    assert "matching_skills" in results
    assert "missing_skills" in results
    assert "match_percentage" in results
    assert "text_similarity" in results
    assert "semantic_similarity" in results
    assert "suggestions" in results

    assert isinstance(results["resume_skills"], list)
    assert isinstance(results["matching_skills"], list)
    assert isinstance(results["missing_skills"], list)
    assert isinstance(results["suggestions"], list)


def test_analyze_resume_invalid_path():
    jd_text = "Python Developer with Flask and SQL skills."

    try:
        analyze_resume("missing_resume.pdf", jd_text)
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
        assert True


def test_analyze_resume_empty_jd():
    import pytest

    with pytest.raises(ValueError, match="Job description cannot be empty."):
        analyze_resume("Main_Resume.pdf", "   ")
