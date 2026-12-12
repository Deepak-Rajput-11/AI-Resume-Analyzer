def generate_suggestions(missing_skills):

    skill_suggestions = {
        "Python": "Highlight Python projects demonstrating problem-solving, data handling, or automation.",
        "Flask": "Showcase a Flask project demonstrating routes, request handling, and backend integration.",
        "Django": "Showcase a Django application demonstrating models, views, URL routing, and database integration.",
        "SQL": "Highlight experience with database queries, joins, filtering, and data manipulation.",
        "MySQL": "Showcase a project using MySQL databases, queries, joins, and relational data management.",
        "PostgreSQL": "Highlight a project using PostgreSQL databases, relational queries, and data management.",
        "Docker": "Showcase a project where you containerized an application using Docker.",
        "Git": "Highlight collaborative development, version control, and meaningful Git usage.",
        "Pandas": "Include projects demonstrating data cleaning, manipulation, and analysis using Pandas.",
        "NumPy": "Showcase numerical computing projects involving NumPy arrays, operations, and data manipulation.",
        "Machine Learning": "Showcase ML projects involving data preprocessing, model training, and evaluation.",
        "HTML": "Highlight web projects demonstrating structured and accessible HTML.",
        "CSS": "Showcase web projects demonstrating responsive layouts and styling.",
        "JavaScript": "Highlight interactive web applications built using JavaScript.",
        "REST API": "Showcase an application where you designed or integrated REST API endpoints.",
        "Java": "Highlight Java projects demonstrating object-oriented programming and application development.",
        "C++": "Showcase C++ projects demonstrating data structures, algorithms, or problem-solving.",
        "React": "Highlight projects demonstrating reusable components and frontend application development.",
        "MongoDB": "Showcase projects demonstrating document storage, queries, and database integration.",
        "Linux": "Highlight practical experience with Linux commands, scripting, or application environments.",
        "Pytest": "Showcase projects where you wrote automated tests using Pytest to verify application functionality.",
        "Unit Testing": "Highlight projects where you tested individual functions and components to catch errors early.",
        "Integration Testing": "Showcase tests that verify multiple application components work correctly together.",
        "Software Testing": "Highlight practical experience creating and running tests to improve application reliability.",
        "Debugging": "Showcase examples of identifying, investigating, and fixing bugs in your applications.",
        "Django": "Showcase a Django application demonstrating models, views, URL routing, and database integration.",
    }

    suggestions = []

    for skill in missing_skills:
        suggestion = skill_suggestions.get(
            skill,
            f"Highlight a project, coursework, or practical experience demonstrating your knowledge of {skill}.",
        )

        suggestions.append(suggestion)

    return suggestions
