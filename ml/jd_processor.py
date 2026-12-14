from ml.text_preprocessor import clean_text
from ml.job_roles import get_job_requirements


def process_job_description(jd_text=None, role=None):

    if jd_text:
        return clean_text(jd_text)

    if role:
        requirements = get_job_requirements(role)

        if requirements:
            skills = requirements["required_skills"]
            role_text = " ".join(skills)

            return clean_text(role_text)

    return ""
