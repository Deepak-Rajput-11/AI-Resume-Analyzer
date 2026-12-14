from ml.jd_processor import process_job_description


def test_process_job_description():
    result = process_job_description("Python Developer with Flask")

    assert "Python" in result
    assert "Flask" in result


def test_process_job_description_from_job_role():
    result = process_job_description(role="Junior Python Developer")

    assert "Python" in result
    assert "Flask" in result
    assert "Django" in result


def test_unknown_job_role():
    result = process_job_description(role="Unknown Role")

    assert result == ""


def test_empty_job_description_and_role():
    result = process_job_description()

    assert result == ""
