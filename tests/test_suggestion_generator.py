from ml.suggestion_generator import generate_suggestions


def test_known_skill_suggestion():

    result = generate_suggestions(["Flask"])

    assert len(result) == 1
    assert "Flask project" in result[0]


def test_unknown_skill_fallback():

    result = generate_suggestions(["Kubernetes"])

    assert len(result) == 1
    assert "Kubernetes" in result[0]


def test_empty_missing_skills():

    result = generate_suggestions([])

    assert result == []


def test_django_suggestion():
    result = generate_suggestions(["Django"])

    assert "Django application" in result[0]


def test_postgresql_suggestion():
    result = generate_suggestions(["PostgreSQL"])

    assert "PostgreSQL database" in result[0]


def test_pytest_suggestion():
    result = generate_suggestions(["Pytest"])

    assert "automated tests" in result[0]


def test_numpy_suggestion():
    result = generate_suggestions(["NumPy"])

    assert "numerical computing" in result[0]
