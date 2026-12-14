from ml.job_roles import get_job_requirements


def test_known_job_role():
    result = get_job_requirements("Junior Python Developer")

    assert result is not None
    assert "Python" in result["required_skills"]


def test_job_role_case_insensitive():
    result = get_job_requirements("junior python developer")

    assert result is not None


def test_unknown_job_role():
    result = get_job_requirements("Unknown Role")

    assert result is None


def test_job_role_with_extra_spaces():
    result = get_job_requirements("  Junior Python Developer  ")

    assert result is not None
