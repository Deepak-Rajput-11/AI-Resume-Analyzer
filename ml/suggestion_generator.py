def generate_suggestions(missing_skills):

    suggestions = []

    for skill in missing_skills:
        suggestion = (
            f"Consider highlighting a project, coursework, or practical experience "
            f"that demonstrates your knowledge of {skill}."
        )

        suggestions.append(suggestion)

    return suggestions
