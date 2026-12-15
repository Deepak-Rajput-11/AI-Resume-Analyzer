from ml.job_roles import JOB_ROLES, get_job_requirements
from ml.skills import SKILLS


def test_all_job_roles_are_registered():
    assert len(JOB_ROLES) == 20


def test_all_job_roles_have_required_skills():
    for role, requirements in JOB_ROLES.items():
        assert requirements["required_skills"]


def test_all_job_role_skills_are_supported():
    unsupported_skills = set()

    for requirements in JOB_ROLES.values():
        for skill in requirements["required_skills"]:
            if skill not in SKILLS:
                unsupported_skills.add(skill)

    assert not unsupported_skills, f"Unsupported skills found: {unsupported_skills}"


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
