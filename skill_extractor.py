import re
import pandas as pd

def load_skill_dictionary(csv_path="data/skill_dictionary.csv"):
    return pd.read_csv(csv_path)

def extract_skills(cleaned_text, skill_df):
    found_skills = []
    categorized = {}

    for _, row in skill_df.iterrows():
        skill = str(row["skill"]).lower().strip()
        category = str(row["category"]).strip()
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, cleaned_text):
            found_skills.append(skill)
            categorized.setdefault(category, []).append(skill)

    return found_skills, categorized