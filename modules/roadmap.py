def get_missing_skills(user_skills, career_skills):
    user_skill_list = [skill.strip().lower() for skill in user_skills.split(",")]
    career_skill_list = [skill.strip().lower() for skill in career_skills.split(",")]

    missing = [skill for skill in career_skill_list if skill not in user_skill_list]
    return missing