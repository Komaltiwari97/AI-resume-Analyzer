
from modules.skill_extractor import extract_skills


def analyze_job_description(job_description):

    required_skills = extract_skills(job_description)

    total_required_skills = sum(
        len(skills)
        for skills in required_skills.values()
    )

    return required_skills, total_required_skills
