JOB_ROLES = {
    "junior python developer": {
        "required_skills": [
            "Python",
            "Flask",
            "Django",
            "SQL",
            "MySQL",
            "PostgreSQL",
            "REST API",
            "Git",
            "GitHub",
            "HTML",
            "CSS",
            "JavaScript",
            "OOP",
            "DSA",
            "Debugging",
            "Unit Testing",
            "Pytest",
        ]
    }
}


def get_job_requirements(role):
    role = role.strip().lower()

    return JOB_ROLES.get(role)


if __name__ == "__main__":
    print(get_job_requirements("Junior Python Developer"))
    print(get_job_requirements("Unknown Role"))
