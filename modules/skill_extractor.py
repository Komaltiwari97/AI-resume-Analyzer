
import json
import re
from pathlib import Path


def extract_skills(resume_text):

    dictionary_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "skills_dictionary.json"
    )

    with open(dictionary_path, "r", encoding="utf-8") as file:
        skills_dictionary = json.load(file)

    extracted_skills = {}

    for category, skills in skills_dictionary.items():

        found_skills = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, resume_text, re.IGNORECASE):
                found_skills.append(skill)

        if found_skills:
            extracted_skills[category] = found_skills

    return extracted_skills
