from app import app
from io import BytesIO

client = app.test_client()


def test_missing_resume():
    response = client.post("/analyze", data={"jd_text": "Python developer"})

    assert response.status_code == 400
    assert b"Resume and job description are required!" in response.data


def test_missing_jd():
    response = client.post(
        "/analyze", data={"resume": (BytesIO(b"sample pdf"), "resume.pdf")}
    )

    assert response.status_code == 400
    assert b"Resume and job description are required!" in response.data


def test_non_pdf_file():
    response = client.post(
        "/analyze",
        data={
            "resume": (BytesIO(b"sample file"), "resume.txt"),
            "jd_text": "Python developer",
        },
    )

    assert response.status_code == 400
    assert b"Only PDF files are allowed!" in response.data


def test_empty_file():
    response = client.post(
        "/analyze",
        data={
            "resume": (BytesIO(b""), "resume.pdf"),
            "jd_text": "Python developer",
        },
    )

    assert response.status_code == 400
    assert b"Uploaded file is empty!" in response.data
