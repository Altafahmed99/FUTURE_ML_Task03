"""
NLP Engine for Resume Screening System.
Uses spaCy for entity recognition and custom pattern matching for skill extraction.
Falls back to regex-based extraction if spaCy is unavailable.
"""

import re
import joblib
import os
try:
    import spacy
    from spacy.matcher import PhraseMatcher
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False

from src.skills_db import get_all_skills, get_category_for_skill
from src.text_cleaner import TextCleaner


class NLPEngine:
    """Extracts skills, entities, and structured information from resume text."""

    def __init__(self, model_name="en_core_web_sm"):
        self.nlp = None
        self.model_name = model_name
        self.cleaner = TextCleaner()

        # Load Classifier Model if it exists (using absolute path)
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.model_path = os.path.join(base_dir, "models", "resume_classifier.joblib")
        
        self.classifier = None
        if os.path.exists(self.model_path):
            try:
                self.classifier = joblib.load(self.model_path)
                print(f"AI Classifier loaded successfully from {self.model_path}")
            except Exception as e:
                print(f"Error loading classifier: {e}")

        if SPACY_AVAILABLE:
            try:
                self.nlp = spacy.load(model_name)
                print(f"spaCy model '{model_name}' loaded successfully.")
            except OSError:
                print(f"spaCy model '{model_name}' not found. Using regex fallback.")
                print(f"To install: python -m spacy download {model_name}")
        else:
            print("spaCy not installed. Using regex-based extraction.")

    def extract_entities(self, text):
        """
        Extracts named entities (Person, Organization, Location, Date).
        Falls back to regex patterns if spaCy is unavailable.
        """
        if self.nlp:
            doc = self.nlp(text)
            entities = {
                "names": list(set(ent.text for ent in doc.ents if ent.label_ == "PERSON")),
                "organizations": list(set(ent.text for ent in doc.ents if ent.label_ == "ORG")),
                "locations": list(set(ent.text for ent in doc.ents if ent.label_ == "GPE")),
                "dates": list(set(ent.text for ent in doc.ents if ent.label_ == "DATE")),
            }
            return entities

        # Regex fallback
        return self._regex_entity_extraction(text)

    def _regex_entity_extraction(self, text):
        """Basic entity extraction using regex patterns."""
        entities = {
            "names": [],
            "organizations": [],
            "locations": [],
            "dates": [],
        }

        # Extract email-based name guess (first part of email)
        email_match = re.findall(r'([a-zA-Z.]+)@', text)
        if email_match:
            name = email_match[0].replace('.', ' ').title()
            entities["names"].append(name)

        # Extract dates
        date_patterns = [
            r'\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|'
            r'Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|'
            r'Dec(?:ember)?)\s+\d{4}\b',
            r'\b\d{4}\s*[-–]\s*(?:\d{4}|present|current)\b',
        ]
        for pattern in date_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            entities["dates"].extend(matches)

        return entities

    def extract_skills(self, text, custom_skill_list=None):
        """
        Extracts technical and soft skills from text.
        Uses spaCy PhraseMatcher when available, falls back to regex.
        """
        skill_list = custom_skill_list or get_all_skills()
        text_lower = text.lower()

        if self.nlp:
            return self._spacy_skill_extraction(text_lower, skill_list)
        else:
            return self._regex_skill_extraction(text_lower, skill_list)

    def _spacy_skill_extraction(self, text_lower, skill_list):
        """Uses spaCy PhraseMatcher for accurate skill detection."""
        matcher = PhraseMatcher(self.nlp.vocab, attr="LOWER")

        # Create patterns in batches to avoid memory issues
        patterns = [self.nlp.make_doc(skill) for skill in skill_list]
        matcher.add("SKILLS", patterns)

        doc = self.nlp(text_lower)
        matches = matcher(doc)

        found_skills = set()
        for match_id, start, end in matches:
            skill_text = doc[start:end].text.lower()
            found_skills.add(skill_text)

        return list(found_skills)

    def _regex_skill_extraction(self, text_lower, skill_list):
        """Fallback: uses regex word-boundary matching for skill detection."""
        found_skills = set()

        for skill in skill_list:
            # Escape special regex characters in skill names
            escaped = re.escape(skill.lower())
            pattern = r'\b' + escaped + r'\b'
            if re.search(pattern, text_lower):
                found_skills.add(skill.lower())

        return list(found_skills)

    def extract_education(self, text):
        """Detects education qualifications from resume text."""
        education_keywords = [
            r"bachelor'?s?", r"master'?s?", r"phd", r"ph\.d",
            r"b\.?tech", r"m\.?tech", r"b\.?e\.?", r"m\.?e\.?",
            r"b\.?sc", r"m\.?sc", r"b\.?a\.?", r"m\.?a\.?",
            r"mba", r"bba", r"b\.?com", r"m\.?com",
            r"bca", r"mca", r"diploma", r"associate'?s?",
            r"computer science", r"engineering", r"information technology",
            r"data science", r"artificial intelligence",
        ]

        found = set()
        for keyword in education_keywords:
            if re.search(keyword, text, re.IGNORECASE):
                match = re.search(keyword, text, re.IGNORECASE)
                found.add(match.group().lower())

        return list(found)

    def analyze_resume(self, text):
        """
        Full analysis pipeline for a single resume.
        Returns a structured dict with all extracted information.
        """
        cleaned = TextCleaner.clean_text(text)
        sections = TextCleaner.extract_sections(text)
        entities = self.extract_entities(cleaned)
        skills = self.extract_skills(cleaned)
        education = self.extract_education(cleaned)
        experience_years = TextCleaner.extract_years_of_experience(cleaned)

        # Categorize found skills
        categorized = {}
        for skill in skills:
            cat = get_category_for_skill(skill)
            if cat not in categorized:
                categorized[cat] = []
            categorized[cat].append(skill)

        # Predict Category using our trained AI model
        predicted_category = "General"
        if self.classifier:
            try:
                # Use hyper-clean text for modeling
                modeling_text = self.cleaner.clean_for_modeling(text)
                predicted_category = self.classifier.predict([modeling_text])[0]
            except Exception as e:
                print(f"Prediction error: {e}")

        return {
            "entities": entities,
            "skills": skills,
            "skills_categorized": categorized,
            "education": education,
            "experience_years": experience_years,
            "predicted_category": predicted_category,
            "sections": list(sections.keys()),
            "cleaned_text": cleaned,
        }


if __name__ == "__main__":
    engine = NLPEngine()
    sample = "Experienced Python developer with 5 years of experience in Django, Flask, and machine learning. MSc in Computer Science."
    result = engine.analyze_resume(sample)
    print("Skills found:", result["skills"])
    print("Education:", result["education"])
    print("Experience:", result["experience_years"])
