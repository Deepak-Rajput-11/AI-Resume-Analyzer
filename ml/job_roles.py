def create_role(description, required_skills):
    job_description = (
        f"{description}\n\n" f"Required Skills:\n{', '.join(required_skills)}"
    )

    return {
        "job_description": job_description,
        "required_skills": required_skills,
    }


JOB_ROLES = {
    "junior python developer": create_role(
        """
        Junior Python Developer

        Job Description:
        We are looking for a motivated Junior Python Developer to develop
        and maintain applications using Python.

        Responsibilities:
        - Build backend applications using Python frameworks.
        - Work with relational databases and REST APIs.
        - Write clean, maintainable, and reusable code.
        - Debug applications and perform unit testing.
        - Collaborate with developers using version control.
        - Understand object-oriented programming and data structures.
        """,
        [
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
            "Data Structures and Algorithms",
            "Debugging",
            "Unit Testing",
            "Pytest",
        ],
    ),
    "java developer": create_role(
        """
        Java Developer

        Job Description:
        We are looking for a Java Developer to build and maintain
        reliable backend applications using Java technologies.

        Responsibilities:
        - Develop applications using Java and Spring Boot.
        - Build and integrate REST APIs.
        - Work with relational databases.
        - Apply object-oriented programming principles.
        - Write unit tests and debug application issues.
        - Maintain code using Git and GitHub.
        """,
        [
            "Java",
            "Spring Boot",
            "SQL",
            "MySQL",
            "PostgreSQL",
            "REST API",
            "OOP",
            "Data Structures and Algorithms",
            "Git",
            "GitHub",
            "Unit Testing",
            "Debugging",
        ],
    ),
    "c++ developer": create_role(
        """
        C++ Developer

        Job Description:
        We are looking for a C++ Developer with strong programming
        fundamentals and problem-solving abilities.

        Responsibilities:
        - Develop and maintain applications using C++.
        - Apply object-oriented programming concepts.
        - Implement efficient data structures and algorithms.
        - Write clean and optimized code.
        - Debug programs and perform unit testing.
        - Work with databases and version control tools.
        """,
        [
            "C++",
            "OOP",
            "Data Structures and Algorithms",
            "Algorithms",
            "SQL",
            "Git",
            "GitHub",
            "Debugging",
            "Unit Testing",
        ],
    ),
    "software engineer": create_role(
        """
        Software Engineer

        Job Description:
        We are looking for a Software Engineer to design, develop,
        test, and maintain software applications.

        Responsibilities:
        - Develop software using programming languages.
        - Apply data structures and algorithms to solve problems.
        - Design and work with databases.
        - Follow software development best practices.
        - Debug applications and write automated tests.
        - Collaborate using Agile development practices.
        - Understand the software development life cycle.
        """,
        [
            "Python",
            "Java",
            "C++",
            "OOP",
            "Data Structures and Algorithms",
            "Algorithms",
            "SQL",
            "Git",
            "GitHub",
            "Debugging",
            "Unit Testing",
            "Agile",
            "SDLC",
        ],
    ),
    "frontend developer": create_role(
        """
        Frontend Developer

        Job Description:
        We are looking for a Frontend Developer to create responsive,
        interactive, and user-friendly web applications.

        Responsibilities:
        - Build web interfaces using HTML, CSS, and JavaScript.
        - Develop applications using modern frontend frameworks.
        - Create responsive layouts and reusable components.
        - Integrate frontend applications with REST APIs.
        - Work with JSON data and version control tools.
        """,
        [
            "HTML",
            "CSS",
            "JavaScript",
            "TypeScript",
            "React",
            "Angular",
            "Bootstrap",
            "Tailwind CSS",
            "REST API",
            "JSON",
            "Git",
            "GitHub",
        ],
    ),
    "backend developer": create_role(
        """
        Backend Developer

        Job Description:
        We are looking for a Backend Developer to develop server-side
        applications, APIs, and database-driven services.

        Responsibilities:
        - Build backend applications using Python and JavaScript technologies.
        - Develop and maintain REST APIs.
        - Work with SQL and NoSQL databases.
        - Manage application data and server-side logic.
        - Use Docker and Linux development environments.
        - Write tests, debug applications, and maintain code.
        """,
        [
            "Python",
            "Flask",
            "Django",
            "FastAPI",
            "Node.js",
            "Express.js",
            "SQL",
            "MySQL",
            "PostgreSQL",
            "MongoDB",
            "REST API",
            "JSON",
            "Git",
            "GitHub",
            "Docker",
            "Linux",
            "Unit Testing",
            "Debugging",
        ],
    ),
    "full stack developer": create_role(
        """
        Full Stack Developer

        Job Description:
        We are looking for a Full Stack Developer who can develop
        both frontend and backend web applications.

        Responsibilities:
        - Build responsive interfaces using frontend technologies.
        - Develop backend services and application logic.
        - Integrate frontend components with REST APIs.
        - Work with relational and NoSQL databases.
        - Manage application code using Git and GitHub.
        - Deploy and maintain applications using Docker.
        """,
        [
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "Node.js",
            "Express.js",
            "Python",
            "Flask",
            "SQL",
            "MySQL",
            "MongoDB",
            "REST API",
            "Git",
            "GitHub",
            "Docker",
            "OOP",
        ],
    ),
    "web developer": create_role(
        """
        Web Developer

        Job Description:
        We are looking for a Web Developer to design, build,
        and maintain functional and responsive websites.

        Responsibilities:
        - Develop websites using HTML, CSS, and JavaScript.
        - Create responsive layouts and interactive interfaces.
        - Use frontend frameworks and styling libraries.
        - Build backend functionality using Python frameworks.
        - Integrate websites with databases and REST APIs.
        - Maintain projects using version control.
        """,
        [
            "HTML",
            "CSS",
            "JavaScript",
            "Bootstrap",
            "React",
            "Python",
            "Flask",
            "Django",
            "SQL",
            "REST API",
            "Git",
            "GitHub",
        ],
    ),
    "data analyst": create_role(
        """
        Data Analyst

        Job Description:
        We are looking for a Data Analyst to collect, clean,
        analyze, and interpret data to generate useful insights.

        Responsibilities:
        - Analyze datasets using Python and SQL.
        - Clean and manipulate data using Pandas and NumPy.
        - Perform statistical analysis.
        - Create visualizations using Matplotlib and Seaborn.
        - Prepare reports and communicate data-driven insights.
        - Work with Jupyter Notebook for data analysis.
        """,
        [
            "Python",
            "SQL",
            "MySQL",
            "PostgreSQL",
            "NumPy",
            "Pandas",
            "Matplotlib",
            "Seaborn",
            "Statistics",
            "Data Analysis",
            "Data Visualization",
            "Jupyter Notebook",
        ],
    ),
    "data scientist": create_role(
        """
        Data Scientist

        Job Description:
        We are looking for a Data Scientist to analyze complex datasets
        and develop machine learning solutions.

        Responsibilities:
        - Collect, preprocess, and analyze data using Python.
        - Apply statistical methods to understand data patterns.
        - Build and evaluate machine learning models.
        - Use Scikit-learn for model development.
        - Create visualizations and communicate findings.
        - Work with scientific computing and data analysis libraries.
        """,
        [
            "Python",
            "SQL",
            "NumPy",
            "Pandas",
            "Matplotlib",
            "Seaborn",
            "SciPy",
            "Statistics",
            "Data Analysis",
            "Data Visualization",
            "Machine Learning",
            "Scikit-learn",
            "Jupyter Notebook",
        ],
    ),
    "data engineer": create_role(
        """
        Data Engineer

        Job Description:
        We are looking for a Data Engineer to build and maintain
        reliable data pipelines and data processing systems.

        Responsibilities:
        - Develop data processing solutions using Python and SQL.
        - Work with relational and NoSQL databases.
        - Process large datasets using Apache Spark.
        - Build and maintain data pipelines.
        - Use cloud platforms and containerization tools.
        - Work with Linux and version control systems.
        """,
        [
            "Python",
            "SQL",
            "MySQL",
            "PostgreSQL",
            "MongoDB",
            "Apache Spark",
            "Pandas",
            "Data Analysis",
            "Linux",
            "Docker",
            "AWS",
            "Google Cloud",
            "Git",
        ],
    ),
    "machine learning engineer": create_role(
        """
        Machine Learning Engineer

        Job Description:
        We are looking for a Machine Learning Engineer to develop,
        train, evaluate, and maintain machine learning models.

        Responsibilities:
        - Prepare and preprocess datasets using Python.
        - Apply machine learning and deep learning techniques.
        - Develop models using Scikit-learn and deep learning frameworks.
        - Evaluate model performance and improve accuracy.
        - Work with numerical and scientific computing libraries.
        - Manage experiments and datasets using development tools.
        """,
        [
            "Python",
            "NumPy",
            "Pandas",
            "Matplotlib",
            "SciPy",
            "Statistics",
            "Machine Learning",
            "Deep Learning",
            "Scikit-learn",
            "TensorFlow",
            "PyTorch",
            "SQL",
            "Git",
            "GitHub",
            "Jupyter Notebook",
        ],
    ),
    "ai engineer": create_role(
        """
        AI Engineer

        Job Description:
        We are looking for an AI Engineer to develop and integrate
        artificial intelligence solutions into real-world applications.

        Responsibilities:
        - Develop AI solutions using Python.
        - Apply machine learning and deep learning techniques.
        - Work with natural language processing and generative AI.
        - Build and integrate AI models into applications.
        - Use machine learning frameworks and REST APIs.
        - Work with databases and version control tools.
        """,
        [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "Natural Language Processing",
            "Generative AI",
            "TensorFlow",
            "PyTorch",
            "Scikit-learn",
            "REST API",
            "SQL",
            "Git",
            "GitHub",
        ],
    ),
    "nlp engineer": create_role(
        """
        NLP Engineer

        Job Description:
        We are looking for an NLP Engineer to build applications
        that process, analyze, and understand human language.

        Responsibilities:
        - Develop NLP solutions using Python.
        - Apply text preprocessing and language analysis techniques.
        - Build machine learning and deep learning models.
        - Work with NLP and generative AI applications.
        - Use machine learning frameworks and data processing libraries.
        - Evaluate models and maintain development workflows.
        """,
        [
            "Python",
            "Natural Language Processing",
            "Machine Learning",
            "Deep Learning",
            "Scikit-learn",
            "TensorFlow",
            "PyTorch",
            "Generative AI",
            "NumPy",
            "Pandas",
            "Statistics",
            "Git",
        ],
    ),
    "computer vision engineer": create_role(
        """
        Computer Vision Engineer

        Job Description:
        We are looking for a Computer Vision Engineer to develop
        systems that analyze and interpret visual information.

        Responsibilities:
        - Develop computer vision applications using Python.
        - Process and analyze image data.
        - Apply machine learning and deep learning techniques.
        - Build image classification and object detection solutions.
        - Use deep learning frameworks for model development.
        - Evaluate models and visualize results.
        """,
        [
            "Python",
            "Computer Vision",
            "Deep Learning",
            "Machine Learning",
            "TensorFlow",
            "PyTorch",
            "Scikit-learn",
            "NumPy",
            "Pandas",
            "Matplotlib",
            "Git",
            "Jupyter Notebook",
        ],
    ),
    "qa engineer": create_role(
        """
        QA Engineer

        Job Description:
        We are looking for a QA Engineer to ensure software quality
        through testing, debugging, and validation.

        Responsibilities:
        - Create and execute software test cases.
        - Perform unit and integration testing.
        - Automate tests using Python and Pytest.
        - Test REST APIs using Postman.
        - Identify, document, and report software defects.
        - Follow Agile practices and the software development life cycle.
        """,
        [
            "Python",
            "Pytest",
            "Unit Testing",
            "Integration Testing",
            "Software Testing",
            "Debugging",
            "Postman",
            "REST API",
            "Git",
            "GitHub",
            "SDLC",
            "Agile",
        ],
    ),
    "software test engineer": create_role(
        """
        Software Test Engineer

        Job Description:
        We are looking for a Software Test Engineer to verify
        application functionality and improve software reliability.

        Responsibilities:
        - Design and execute software test cases.
        - Perform manual and automated testing.
        - Write automated tests using Python and Java.
        - Perform unit and integration testing.
        - Test APIs and database functionality.
        - Identify defects and maintain testing documentation.
        """,
        [
            "Python",
            "Java",
            "Pytest",
            "Unit Testing",
            "Integration Testing",
            "Software Testing",
            "Debugging",
            "Postman",
            "SQL",
            "Git",
            "GitHub",
            "SDLC",
        ],
    ),
    "devops engineer": create_role(
        """
        DevOps Engineer

        Job Description:
        We are looking for a DevOps Engineer to automate software
        development, deployment, and infrastructure workflows.

        Responsibilities:
        - Manage Linux environments and automation scripts.
        - Use Docker to containerize applications.
        - Work with cloud infrastructure and services.
        - Build and maintain CI/CD pipelines.
        - Automate workflows using GitHub Actions.
        - Collaborate with development teams using Agile practices.
        """,
        [
            "Linux",
            "Docker",
            "AWS",
            "Microsoft Azure",
            "Google Cloud",
            "CI/CD",
            "Git",
            "GitHub",
            "GitHub Actions",
            "Python",
            "Bash",
            "Agile",
            "SDLC",
        ],
    ),
    "cloud engineer": create_role(
        """
        Cloud Engineer

        Job Description:
        We are looking for a Cloud Engineer to deploy, manage,
        and maintain cloud-based infrastructure and applications.

        Responsibilities:
        - Work with AWS, Microsoft Azure, and Google Cloud.
        - Manage Linux environments and cloud resources.
        - Deploy applications using Docker.
        - Configure CI/CD workflows and automation.
        - Monitor cloud infrastructure and troubleshoot issues.
        - Understand networking and version control.
        """,
        [
            "AWS",
            "Microsoft Azure",
            "Google Cloud",
            "Linux",
            "Docker",
            "CI/CD",
            "Git",
            "GitHub",
            "Python",
            "Networking",
            "GitHub Actions",
        ],
    ),
    "sql developer": create_role(
        """
        SQL Developer

        Job Description:
        We are looking for a SQL Developer to design, manage,
        and maintain relational databases.

        Responsibilities:
        - Write and optimize SQL queries.
        - Design and maintain relational database structures.
        - Work with database management systems.
        - Manage data using relational database platforms.
        - Debug database queries and troubleshoot issues.
        - Use Python and version control for database-related development.
        """,
        [
            "SQL",
            "MySQL",
            "PostgreSQL",
            "SQLite",
            "Microsoft SQL Server",
            "DBMS",
            "Python",
            "Git",
            "Debugging",
        ],
    ),
}


def get_job_requirements(role):
    role = role.strip().lower()
    return JOB_ROLES.get(role)


if __name__ == "__main__":
    print("Available job roles:", len(JOB_ROLES))
    print(get_job_requirements("Junior Python Developer"))
    print(get_job_requirements("Data Analyst"))
    print(get_job_requirements("Unknown Role"))
