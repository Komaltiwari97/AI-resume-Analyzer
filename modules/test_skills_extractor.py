SKILLS = {
    "Programming": [
        "Python",
        "Java",
        "C++",
        "SQL"
    ],

    "Data Analysis": [
        "Excel",
        "Power BI",
        "Tableau",
        "Pandas",
        "NumPy"
    ],

    "Machine Learning": [
        "Machine Learning",
        "Scikit-learn",
        "Deep Learning"
    ],

    "Database": [
        "MySQL",
        "PostgreSQL",
        "MongoDB"
    ]
}


def extract_skills(resume_text):

    extracted_skills = {}

    text = resume_text.lower()

    for category, skills in SKILLS.items():

        found_skills = []

        for skill in skills:

            if skill.lower() in text:
                found_skills.append(skill)

        if found_skills:
            extracted_skills[category] = found_skills

    return extracted_skills


# Testing
resume_text = """
I have knowledge of Python, MySQL, Excel,
Power BI, Pandas and Machine Learning.
"""

result = extract_skills(resume_text)

print("Extracted Skills:")
print(result)