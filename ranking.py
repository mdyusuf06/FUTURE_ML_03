from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(df, job_description):
    vectorizer = TfidfVectorizer()

    all_text = df["cleaned_resume"].tolist() + [job_description]
    tfidf_matrix = vectorizer.fit_transform(all_text)

    resume_vectors = tfidf_matrix[:-1]
    jd_vector = tfidf_matrix[-1]

    scores = cosine_similarity(resume_vectors, jd_vector)
    df["score"] = scores

    ranked = df.sort_values(by="score", ascending=False)
    return ranked
