import pandas as pd

def load_data():
    return pd.read_csv("careers.csv")

def recommend_career(user_skills, interest):
    df = load_data()
    user_skills = [skill.strip().lower() for skill in user_skills.split(",")]

    best_match = None
    best_score = -1

    for _, row in df.iterrows():
        career_skills = [skill.strip().lower() for skill in row["Skills"].split(",")]
        score = len(set(user_skills) & set(career_skills))

        if interest.lower() in row["Career"].lower() or interest.lower() in row["Description"].lower():
            score += 2

        if score > best_score:
            best_score = score
            best_match = row

    return best_match