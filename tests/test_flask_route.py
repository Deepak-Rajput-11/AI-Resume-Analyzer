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
