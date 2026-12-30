
from skill_extractor import extract_skills

resume_text = """
I am a BCA student with knowledge of Python,
SQL, MySQL, Excel, Power BI, Pandas,
NumPy, Matplotlib, Git and GitHub.
"""

skills = extract_skills(resume_text)

print("\n========== EXTRACTED SKILLS ==========\n")

for category, skill_list in skills.items():
    print(category)
    for skill in skill_list:
        print("-", skill)
    print()

print("Total skills found:",
      sum(len(v) for v in skills.values()))
