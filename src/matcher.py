"""
Matcher Module for Resume Screening System.
Implements TF-IDF + Cosine Similarity scoring, skill gap analysis,
and multi-factor candidate ranking.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.text_cleaner import TextCleaner
from src.skills_db import get_category_for_skill


class Matcher:
    """Scores and ranks resumes against a job description."""

    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            stop_words='english',
            max_features=5000,
            ngram_range=(1, 2)  # Captures bigrams like "machine learning"
        )

    def calculate_tfidf_score(self, resume_text, job_description):
        """
        Calculates text similarity using TF-IDF vectorization
        and cosine similarity.
        """
        if not resume_text or not job_description:
            return 0.0

        cleaned_resume = TextCleaner.normalize_text(resume_text)
        cleaned_jd = TextCleaner.normalize_text(job_description)

        try:
            tfidf_matrix = self.vectorizer.fit_transform([cleaned_resume, cleaned_jd])
            score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
            return round(float(score[0][0]) * 100, 2)
        except Exception as e:
            print(f"TF-IDF scoring error: {e}")
            return 0.0

    def calculate_skill_match_score(self, resume_skills, jd_skills):
        """
        Calculates what percentage of required skills the candidate has.
        Returns a 0-100 score.
        """
        if not jd_skills:
            return 100.0

        resume_set = set(s.lower() for s in resume_skills)
        jd_set = set(s.lower() for s in jd_skills)

        if not jd_set:
            return 100.0

        matched = resume_set.intersection(jd_set)
        score = (len(matched) / len(jd_set)) * 100
        return round(score, 2)

    def identify_skill_gap(self, resume_skills, jd_skills):
        """
        Compares resume skills against job requirements.
        Returns matched, missing, and bonus skills.
        """
        resume_set = set(s.lower() for s in resume_skills)
        jd_set = set(s.lower() for s in jd_skills)

        matched = sorted(resume_set.intersection(jd_set))
        missing = sorted(jd_set - resume_set)
        bonus = sorted(resume_set - jd_set)

        return {
            "matched_skills": matched,
            "missing_skills": missing,
            "bonus_skills": bonus,
            "match_count": len(matched),
            "required_count": len(jd_set),
            "coverage_percent": round((len(matched) / max(len(jd_set), 1)) * 100, 1)
        }

    def calculate_composite_score(self, resume_text, job_description,
                                   resume_skills, jd_skills,
                                   experience_years=None, required_years=None):
        """
        Multi-factor scoring that combines:
        - TF-IDF text similarity (40% weight)
        - Skill coverage (45% weight)
        - Experience alignment (15% weight)
        """
        # Text similarity score
        tfidf_score = self.calculate_tfidf_score(resume_text, job_description)

        # Skill match score
        skill_score = self.calculate_skill_match_score(resume_skills, jd_skills)

        # Experience alignment score
        exp_score = 100.0
        if required_years and experience_years:
            max_exp = max(experience_years) if experience_years else 0
            if max_exp >= required_years:
                exp_score = 100.0
            elif max_exp > 0:
                exp_score = round((max_exp / required_years) * 100, 2)
            else:
                exp_score = 0.0

        # Weighted composite
        composite = (tfidf_score * 0.40) + (skill_score * 0.45) + (exp_score * 0.15)

        return {
            "composite_score": round(composite, 2),
            "tfidf_score": tfidf_score,
            "skill_score": skill_score,
            "experience_score": exp_score,
            "weights": {
                "tfidf": 0.40,
                "skill": 0.45,
                "experience": 0.15
            }
        }

    def rank_candidates(self, candidates):
        """
        Ranks a list of scored candidates by composite score.
        Input: list of dicts with at least 'composite_score' key.
        Returns sorted list with rank numbers added.
        """
        sorted_candidates = sorted(
            candidates,
            key=lambda x: x.get("composite_score", 0),
            reverse=True
        )

        for i, candidate in enumerate(sorted_candidates, 1):
            candidate["rank"] = i

            # Assign tier label
            score = candidate.get("composite_score", 0)
            if score >= 75:
                candidate["tier"] = "Excellent Match"
                candidate["tier_color"] = "#22c55e"
            elif score >= 55:
                candidate["tier"] = "Good Match"
                candidate["tier_color"] = "#3b82f6"
            elif score >= 35:
                candidate["tier"] = "Moderate Match"
                candidate["tier_color"] = "#f59e0b"
            else:
                candidate["tier"] = "Low Match"
                candidate["tier_color"] = "#ef4444"

        return sorted_candidates


if __name__ == "__main__":
    matcher = Matcher()

    # Quick test
    resume = "Experienced Python developer with expertise in Django, Flask, machine learning and data analysis"
    jd = "Looking for a Python developer with experience in Django, REST APIs, and machine learning"

    scores = matcher.calculate_composite_score(
        resume, jd,
        ["python", "django", "flask", "machine learning", "data analysis"],
        ["python", "django", "rest apis", "machine learning", "sql"],
        experience_years=[5],
        required_years=3
    )
    print(f"Composite Score: {scores['composite_score']}%")

    gap = matcher.identify_skill_gap(
        ["python", "django", "flask", "machine learning"],
        ["python", "django", "rest apis", "machine learning", "sql"]
    )
    print(f"Matched: {gap['matched_skills']}")
    print(f"Missing: {gap['missing_skills']}")
