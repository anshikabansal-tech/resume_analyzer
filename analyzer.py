from skills import skills_list

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills

def calculate_score(resume_skills, job_desc_skills):
    matched = set(resume_skills) & set(job_desc_skills)
    total = set(job_desc_skills)

    if len(total) == 0:
        return 0

    score = (len(matched) / len(total)) * 100
    return round(score, 2)

def find_missing_skills(found_skills):
    from skills import skills_list
    
    missing = []
    
    for skill in skills_list:
        if skill not in found_skills:
            missing.append(skill)
    
    return missing

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_job_description(resume_text, job_desc):
    vectorizer = TfidfVectorizer()
    
    vectors = vectorizer.fit_transform([resume_text, job_desc])
    
    similarity = cosine_similarity(vectors[0], vectors[1])
    
    return round(similarity[0][0] * 100, 2)