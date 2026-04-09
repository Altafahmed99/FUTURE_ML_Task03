"""
Text Cleaner Module for Resume Screening System.
Handles all text preprocessing: noise removal, normalization, and tokenization.
"""

import re
import string


class TextCleaner:
    """Cleans and normalizes raw resume/job description text."""

    # Common resume noise patterns
    NOISE_PATTERNS = [
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',  # Email
        r'https?://\S+',                                             # URLs
        r'\b\d{10,}\b',                                               # Phone numbers (10+ digits)
        r'\b\d{1,3}[-.\s]?\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b',        # Formatted phone
        r'linkedin\.com/\S+',                                        # LinkedIn URLs
        r'github\.com/\S+',                                          # GitHub URLs
    ]

    # Section headers commonly found in resumes
    SECTION_HEADERS = [
        'education', 'experience', 'skills', 'projects', 'certifications',
        'objective', 'summary', 'achievements', 'awards', 'references',
        'work experience', 'professional experience', 'technical skills',
        'core competencies', 'publications', 'interests', 'hobbies',
        'languages', 'volunteer', 'training', 'coursework'
    ]

    @staticmethod
    def clean_text(text):
        """
        Full cleaning pipeline for resume/JD text.
        Removes noise while preserving meaningful content.
        """
        if not text:
            return ""

        # Remove HTML tags (common in the Resume.csv dataset)
        cleaned = re.sub(r'<[^>]*>', ' ', text)

        # Remove noise patterns (emails, URLs, phone numbers)
        for pattern in TextCleaner.NOISE_PATTERNS:
            cleaned = re.sub(pattern, ' ', cleaned, flags=re.IGNORECASE)

        # Replace non-breaking spaces and special tabs
        cleaned = cleaned.replace('\xa0', ' ').replace('\u2022', ' ')

        # Normalize whitespace and line breaks
        cleaned = re.sub(r'\n+', '\n', cleaned)
        cleaned = re.sub(r'[ \t]+', ' ', cleaned).strip()

        # Remove special characters but keep punctuation that defines structure
        cleaned = re.sub(r'[^\w\s\-\./+#]', ' ', cleaned)

        # Final whitespace cleanup
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()

        return cleaned

    @staticmethod
    def clean_for_modeling(text):
        """
        Hyper-clean version for ML models (TF-IDF/Classification).
        Removes punctuation and numbers to focus on keywords.
        """
        cleaned = TextCleaner.clean_text(text).lower()
        # Remove numbers
        cleaned = re.sub(r'\d+', ' ', cleaned)
        # Remove punctuation
        cleaned = cleaned.translate(str.maketrans('', '', string.punctuation))
        # Final space normalize
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        return cleaned

    @staticmethod
    def normalize_text(text):
        """Lowercases and strips extra whitespace for comparison."""
        if not text:
            return ""
        return text.lower().strip()

    @staticmethod
    def extract_sections(text):
        """
        Attempts to split resume text into logical sections.
        Returns a dict of {section_name: section_content}.
        """
        sections = {}
        current_section = "header"
        current_content = []

        for line in text.split('\n'):
            line_stripped = line.strip()
            line_lower = line_stripped.lower()

            # Check if line is a section header
            is_header = False
            for header in TextCleaner.SECTION_HEADERS:
                if line_lower == header or line_lower.startswith(header + ':') or line_lower.startswith(header + ' :'):
                    # Save previous section
                    if current_content:
                        sections[current_section] = '\n'.join(current_content).strip()
                    current_section = header.replace(' ', '_')
                    current_content = []
                    is_header = True
                    break

            if not is_header and line_stripped:
                current_content.append(line_stripped)

        # Save last section
        if current_content:
            sections[current_section] = '\n'.join(current_content).strip()

        return sections

    @staticmethod
    def extract_years_of_experience(text):
        """
        Detects mentions of years of experience from text.
        Returns a list of detected values.
        """
        patterns = [
            r'(\d+)\+?\s*(?:years?|yrs?)[\s\-]*(?:of\s+)?(?:experience|exp)',
            r'(?:experience|exp)[\s\-:]*(\d+)\+?\s*(?:years?|yrs?)',
        ]

        years = []
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            years.extend([int(y) for y in matches])

        return years if years else []
