def rank_resume(score, match_score):

    final_score = (score * 0.6) + (match_score * 0.4)

    if final_score >= 85:
        rank = "Excellent Candidate 🏆"

    elif final_score >= 70:
        rank = "Strong Candidate ⭐"

    elif final_score >= 50:
        rank = "Average Candidate 👍"

    else:
        rank = "Needs Improvement 📚"

    return round(final_score, 2), rank