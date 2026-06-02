def match_score(user_skills, job_skills):

    if not job_skills:
        return 0

    user_set = set(user_skills)
    job_set = set(job_skills)

    matched = user_set.intersection(job_set)

    match_count = len(matched)
    total_job_skills = len(job_set)

    # weighted score
    score = (match_count / total_job_skills) * 100

    # bonus if strong match exists
    if match_count >= 3:
        score += 10

    return min(round(score, 2), 100)
