from parser import extract_text_from_pdf
from analyzer import extract_skills
from analyzer import calculate_score
from analyzer import find_missing_skills
from analyzer import match_job_description
file_path = "resume.pdf"

text = extract_text_from_pdf(file_path)

print("----- RESUME TEXT -----\n")
print(text)

skills = extract_skills(text)

print("\n----- SKILLS FOUND -----\n")
print(skills)

score = calculate_score(skills)

print("\n----- RESUME SCORE -----\n")
print(score, "/100")

missing = find_missing_skills(skills)

print("\n----- MISSING SKILLS -----\n")
print(missing)

job_desc = """
Looking for a Python developer with knowledge of SQL, Machine Learning and Data Structures.
"""

match = match_job_description(text, job_desc)

print("\n----- JOB MATCH -----\n")
print(match, "%")