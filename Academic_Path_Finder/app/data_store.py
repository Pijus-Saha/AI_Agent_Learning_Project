# app/data_store.py
from typing import List, Dict, Any

MOCK_ACADEMIC_DATA: List[Dict[str, Any]] = [
    {
        "id": "univ-001",
        "title": "M.Sc. in Data Science - Technical University of Munich (TUM)",
        "content": "The Master of Science in Data Science at TUM is a 2-year English-taught program spanning computer science and statistics. Requirements: Bachelor's degree in Computer Science or Mathematics with a high CGPA, TOEFL iBT minimum score of 88 or IELTS minimum band of 6.5. Tuition: €0 per semester, with standard semester student union fees of approximately €150. Visa pathway: Requires a German Student Visa backed by a blocked account containing a minimum of €11,904 per year.",
        "metadata": {
            "country": "Germany", 
            "degree": "Master", 
            "discipline": "Computer Science", 
            "min_toefl": 88,
            "min_ielts": 6.5,
            "funding_type": "Tuition-Based"
        }
    },
    {
        "id": "univ-002",
        "title": "Master of Computing (AI Specialization) - National University of Singapore (NUS)",
        "content": "The National University of Singapore offers an advanced Master of Computing track specializing in Artificial Intelligence, covering deep learning, computer vision, and natural language processing. Requirements: A solid computing honors degree, minimum GRE score of 320, and English proficiency demonstrating either a TOEFL score of 85 or an IELTS band of 6.0. Annual tuition is roughly SGD 55,000. Exceptional candidates can apply for the ASEAN Graduate Scholarship to offset costs.",
        "metadata": {
            "country": "Singapore", 
            "degree": "Master", 
            "discipline": "Artificial Intelligence", 
            "min_toefl": 85,
            "min_ielts": 6.0,
            "funding_type": "Partial"
        }
    },
    {
        "id": "scholar-101",
        "title": "Fulbright Foreign Student Program (USA)",
        "content": "The Fulbright Foreign Student Program provides completely free graduate study opportunities in the United States for international students. It targets applicants pursuing a Master's or Ph.D. across all disciplines except clinical medical research. The award covers full university tuition, round-trip international airfare, a competitive monthly living stipend, and basic health insurance. Applicants must showcase stellar academic transcripts, distinct leadership potential, and an institutional English benchmark (typically TOEFL iBT 90+ or IELTS 7.0+).",
        "metadata": {
            "country": "USA", 
            "degree": "Mixed", 
            "discipline": "All", 
            "min_toefl": 90,
            "min_ielts": 7.0,
            "funding_type": "Fully-Funded"
        }
    }
]