def generate_suggestions(missing_skills):

    skill_suggestions = {
        "Python": "Highlight Python projects demonstrating problem-solving, data handling, or automation.",
        "Flask": "Showcase a Flask project demonstrating routes, request handling, and backend integration.",
        "SQL": "Highlight experience with database queries, joins, filtering, and data manipulation.",
        "Docker": "Showcase a project where you containerized an application using Docker.",
        "Git": "Highlight collaborative development, version control, and meaningful Git usage.",
        "Pandas": "Include projects demonstrating data cleaning, manipulation, and analysis using Pandas.",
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
    }

    suggestions = []

    for skill in missing_skills:
        suggestion = skill_suggestions.get(
            skill,
            f"Highlight a project, coursework, or practical experience demonstrating your knowledge of {skill}.",
        )

        suggestions.append(suggestion)

    return suggestions
