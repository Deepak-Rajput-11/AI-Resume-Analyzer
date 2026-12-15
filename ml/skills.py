SKILL_CATEGORIES = {
    "Programming Languages": [
        "Python",
        "C",
        "C++",
        "Java",
        "JavaScript",
        "TypeScript",
        "C#",
        "PHP",
        "Go",
        "R",
    ],
    "Frameworks and Libraries": [
        "Flask",
        "Django",
        "FastAPI",
        "React",
        "Angular",
        "Node.js",
        "Express.js",
        "Spring Boot",
        "Bootstrap",
        "Tailwind CSS",
    ],
    "Databases": [
        "SQL",
        "MySQL",
        "PostgreSQL",
        "SQLite",
        "MongoDB",
        "Redis",
        "Firebase",
        "Microsoft SQL Server",
    ],
    "Development Tools": [
        "Git",
        "GitHub",
        "Docker",
        "Linux",
        "VS Code",
        "Postman",
        "Jupyter Notebook",
        "Bash",
    ],
    "Web Technologies": [
        "HTML",
        "CSS",
        "REST API",
        "JSON",
        "XML",
    ],
    "Computer Science Fundamentals": [
        "OOP",
        "Data Structures",
        "Algorithms",
        "Data Structures and Algorithms",
        "DBMS",
        "Operating Systems",
        "Computer Networks",
        "Networking",
    ],
    "Data Science": [
        "NumPy",
        "Pandas",
        "Matplotlib",
        "Seaborn",
        "SciPy",
        "Statistics",
        "Data Analysis",
        "Data Visualization",
        "Apache Spark",
    ],
    "AI and Machine Learning": [
        "Machine Learning",
        "Deep Learning",
        "Natural Language Processing",
        "Computer Vision",
        "Scikit-learn",
        "TensorFlow",
        "PyTorch",
        "Generative AI",
    ],
    "Cloud and Deployment": [
        "AWS",
        "Microsoft Azure",
        "Google Cloud",
        "CI/CD",
        "GitHub Actions",
        "Heroku",
        "Render",
    ],
    "Testing and Software Engineering": [
        "Pytest",
        "Unit Testing",
        "Integration Testing",
        "Software Testing",
        "Debugging",
        "Agile",
        "SDLC",
    ],
}


SKILL_ALIASES = {
    "JS": "JavaScript",
    "TS": "TypeScript",
    "NodeJS": "Node.js",
    "Postgres": "PostgreSQL",
    "OOPs": "OOP",
    "Object-Oriented Programming": "OOP",
    "Object Oriented Programming": "OOP",
    "DSA": "Data Structures and Algorithms",
    "ML": "Machine Learning",
    "DL": "Deep Learning",
    "NLP": "Natural Language Processing",
    "sklearn": "Scikit-learn",
    "scikit learn": "Scikit-learn",
    "GCP": "Google Cloud",
    "Azure": "Microsoft Azure",
    "RESTful API": "REST API",
    "REST APIs": "REST API",
    "API Development": "REST API",
    "Object Oriented Programming (OOP)": "OOP",
    "MSSQL": "Microsoft SQL Server",
    "MS SQL Server": "Microsoft SQL Server",
    "Apache Spark": "Apache Spark",
}


# Combine all categorized skills into one flat list.
# This keeps compatibility with the existing analyzer.

SKILLS = [
    skill for category_skills in SKILL_CATEGORIES.values() for skill in category_skills
]


ALTERNATIVE_SKILL_GROUPS = [
    ["Flask", "Django"],
    ["MySQL", "PostgreSQL"],
    ["Data Structures", "Data Structures and Algorithms"],
]
