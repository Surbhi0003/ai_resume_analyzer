import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def load_job_roles(csv_path="data/job_roles.csv"):
    return pd.read_csv(csv_path)

def evaluate_roles(cleaned_resume, found_skills, roles_df):
    results = []
    found_set = set(found_skills)

    for _, row in roles_df.iterrows():
        role = row["role"]
        req_skills = [s.strip().lower() for s in row["required_skills"].split(",")]
        req_set = set(req_skills)

        # 1. Skill overlap score
        matched = sorted(list(found_set.intersection(req_set)))
        missing = sorted(list(req_set - found_set))
        skill_score = (len(matched) / len(req_set)) if req_set else 0

        # 2. TF-IDF Cosine Similarity score
        role_corpus = f"{role} {row['required_skills']} {row['description']}"
        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf = vectorizer.fit_transform([cleaned_resume, role_corpus])
        sim_score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]

        # Weighted final match score (70% explicit skill match + 30% TF-IDF context)
        final_score = round((0.7 * skill_score + 0.3 * sim_score) * 100, 1)

        results.append({
            "role": role,
            "score": final_score,
            "matched_skills": matched,
            "missing_skills": missing
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results