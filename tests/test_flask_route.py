from app import app
from io import BytesIO

client = app.test_client()


def test_analyze_resume_route():
    jd_text = """
    Python Developer

    Required Skills:
    Python, SQL, Flask, Git, Pandas
    """

    with open("Main_Resume.pdf", "rb") as resume:
        response = client.post(
            "/analyze",
            data={
                "resume": (BytesIO(resume.read()), "Main_Resume.pdf"),
                "jd_text": jd_text,
            },
            content_type="multipart/form-data",
        )

    assert response.status_code == 200

    results = response.get_json()

    assert "resume_skills" in results
    assert "matching_skills" in results
    assert "missing_skills" in results
    assert "match_percentage" in results
    assert "suggestions" in results


def test_analyze_resume_with_job_role():
    with open("Main_Resume.pdf", "rb") as resume:
        response = client.post(
            "/analyze",
            data={
                "resume": (BytesIO(resume.read()), "Main_Resume.pdf"),
                "role": "Junior Python Developer",
            },
            content_type="multipart/form-data",
        )

    assert response.status_code == 200

    results = response.get_json()

    assert "Python" in results["jd_skills"]
    assert "Flask" in results["jd_skills"]


def test_analyze_resume_with_unknown_role():
    with open("Main_Resume.pdf", "rb") as resume:
        response = client.post(
            "/analyze",
            data={
                "resume": (BytesIO(resume.read()), "Main_Resume.pdf"),
                "role": "Unknown Role",
            },
            content_type="multipart/form-data",
        )

    assert response.status_code == 400
    assert response.get_data(as_text=True) == (
        "Job description or valid job role is required."
    )


def test_missing_jd_and_role():
    with open("Main_Resume.pdf", "rb") as resume:
        response = client.post(
            "/analyze",
            data={
                "resume": (BytesIO(resume.read()), "Main_Resume.pdf"),
            },
            content_type="multipart/form-data",
        )

    assert response.status_code == 400
    assert "job description or job role" in response.get_data(as_text=True)
