skills_list = [
    "python","java","c++","machine learning","deep learning",
    "nlp","data analysis","sql","pandas","numpy",
    "tensorflow","excel","power bi","tableau","ai"
]

def extract_skills(text):
    found_skills = []
    for skill in skills_list:
        if skill in str(text).lower():
            found_skills.append(skill)
    return found_skills

def missing_skills(resume_skills, job_skills):
    return list(set(job_skills) - set(resume_skills))
