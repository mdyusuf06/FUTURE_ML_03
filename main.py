from data_loader import load_data
from text_preprocess import clean_text
from skill_extractor import extract_skills, missing_skills
from ranking import rank_resumes
from visualize import plot_top_candidates

df = load_data("C:/Users/asus/Downloads/Projects/resume/resume_dataset.csv")

df["cleaned_resume"] = df["Resume_str"].apply(clean_text)

print("\nResume text cleaned successfully")

#JOB DESCRIPTION
job_description = """
Looking for a Python developer with machine learning, NLP,
data analysis, pandas, numpy, SQL, deep learning and AI skills.
"""

cleaned_jd = clean_text(job_description)

print("\nJob description processed")

df["skills"] = df["Resume_str"].apply(extract_skills)

# Extract skills from job description
job_skills = extract_skills(job_description)

# Find missing skills
df["missing_skills"] = df["skills"].apply(lambda x: missing_skills(x, job_skills))

print("\nSkill extraction completed")

# RANK RESUMES
ranked_df = rank_resumes(df, cleaned_jd)

print("\n==============================")
print(" TOP 5 BEST CANDIDATES ")
print("==============================\n")

print(ranked_df[["skills", "missing_skills", "score"]].head(5))

#SHOW GRAPH
plot_top_candidates(ranked_df)

print("\n==============================")
print(" PROJECT COMPLETED SUCCESSFULLY ")
print("==============================")
