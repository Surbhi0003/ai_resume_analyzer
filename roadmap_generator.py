def generate_roadmap(missing_skills, skill_df):
    if not missing_skills:
        return ["All core required skills are present! Focus on building end-to-end portfolio projects."]

    tip_map = dict(zip(skill_df["skill"].str.lower(), skill_df["roadmap_tip"]))
    roadmap = []
    for idx, skill in enumerate(missing_skills, start=1):
        tip = tip_map.get(skill, f"Learn core concepts and build a mini-project using {skill}.")
        roadmap.append(f"**Week {idx} — {skill.upper()}:** {tip}")
    return roadmap