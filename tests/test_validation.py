from app import app
from io import BytesIO

client = app.test_client()


def test_missing_resume():
    response = client.post("/analyze", data={"jd_text": "Python developer"})

    assert response.status_code == 400
    assert b"Resume and job description or job role are required!" in response.data


def test_missing_jd():
    response = client.post(
        "/analyze", data={"resume": (BytesIO(b"sample pdf"), "resume.pdf")}
    )

    assert response.status_code == 400
    assert b"Resume and job description or job role are required!" in response.data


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


def test_file_too_large():
    large_file = BytesIO(b"a" * (11 * 1024 * 1024))

    response = client.post(
        "/analyze",
        data={
            "resume": (large_file, "large_resume.pdf"),
            "jd_text": "Python developer",
        },
        content_type="multipart/form-data",
    )

    assert response.status_code == 413
    assert b"File size must not exceed 10 MB!" in response.data


def test_invalid_pdf_file():
    response = client.post(
        "/analyze",
        data={
            "resume": (BytesIO(b"This is not a PDF"), "resume.pdf"),
            "jd_text": "Python developer",
        },
    )

    assert response.status_code == 400
    assert b"Invalid PDF file!" in response.data
