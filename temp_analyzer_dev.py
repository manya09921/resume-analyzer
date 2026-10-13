# Scratchpad for Flask resume parser, TF-IDF similarity, and LLM feedback utilities
SUPPORTED_FORMATS = ('pdf', 'docx', 'txt')
def clean_extracted_text(text: str) -> str:
    return ' '.join(str(text or '').lower().split())
def calculate_tfidf_match(resume_terms: set, jd_terms: set) -> float:
    return round(len(resume_terms & jd_terms) / max(len(jd_terms), 1) * 100, 2)
MIN_PASSING_SCORE = 60.0
def find_missing_keywords(resume_set: set, required_set: set) -> list:
    return sorted(list(required_set - resume_set))
def weight_technical_skills(skills: list, multiplier: float = 1.5) -> dict:
    return {s.lower(): multiplier for s in skills}
def build_llm_review_prompt(role_title: str, match_pct: float) -> str:
    return f'Evaluate resume alignment for {role_title} (score: {match_pct}%).'
LLM_TIMEOUT_SEC = 25
def fallback_feedback_message() -> str:
    return 'Automated LLM feedback temporarily unavailable; review keyword match breakdown.'
MAX_RESUME_SIZE_BYTES = 5 * 1024 * 1024
def is_valid_file_size(size_bytes: int) -> bool:
    return 0 < size_bytes <= MAX_RESUME_SIZE_BYTES
# Verify Gunicorn Procfile worker timeout compatibility before deployment
# Scratchpad for Flask resume parser, TF-IDF similarity, and LLM feedback utilities
SUPPORTED_FORMATS = ('pdf', 'docx', 'txt')
def clean_extracted_text(text: str) -> str:
    return ' '.join(str(text or '').lower().split())
def calculate_tfidf_match(resume_terms: set, jd_terms: set) -> float:
    return round(len(resume_terms & jd_terms) / max(len(jd_terms), 1) * 100, 2)
MIN_PASSING_SCORE = 60.0
def find_missing_keywords(resume_set: set, required_set: set) -> list:
    return sorted(list(required_set - resume_set))
def weight_technical_skills(skills: list, multiplier: float = 1.5) -> dict:
    return {s.lower(): multiplier for s in skills}
def build_llm_review_prompt(role_title: str, match_pct: float) -> str:
    return f'Evaluate resume alignment for {role_title} (score: {match_pct}%).'
LLM_TIMEOUT_SEC = 25
def fallback_feedback_message() -> str:
    return 'Automated LLM feedback temporarily unavailable; review keyword match breakdown.'
MAX_RESUME_SIZE_BYTES = 5 * 1024 * 1024
def is_valid_file_size(size_bytes: int) -> bool:
    return 0 < size_bytes <= MAX_RESUME_SIZE_BYTES
# Verify Gunicorn Procfile worker timeout compatibility before deployment
# Scratchpad for Flask resume parser, TF-IDF similarity, and LLM feedback utilities
SUPPORTED_FORMATS = ('pdf', 'docx', 'txt')
def clean_extracted_text(text: str) -> str:
    return ' '.join(str(text or '').lower().split())
def calculate_tfidf_match(resume_terms: set, jd_terms: set) -> float:
    return round(len(resume_terms & jd_terms) / max(len(jd_terms), 1) * 100, 2)
MIN_PASSING_SCORE = 60.0
def find_missing_keywords(resume_set: set, required_set: set) -> list:
    return sorted(list(required_set - resume_set))
def weight_technical_skills(skills: list, multiplier: float = 1.5) -> dict:
    return {s.lower(): multiplier for s in skills}
def build_llm_review_prompt(role_title: str, match_pct: float) -> str:
    return f'Evaluate resume alignment for {role_title} (score: {match_pct}%).'
LLM_TIMEOUT_SEC = 25
def fallback_feedback_message() -> str:
    return 'Automated LLM feedback temporarily unavailable; review keyword match breakdown.'
MAX_RESUME_SIZE_BYTES = 5 * 1024 * 1024
def is_valid_file_size(size_bytes: int) -> bool:
    return 0 < size_bytes <= MAX_RESUME_SIZE_BYTES
# Verify Gunicorn Procfile worker timeout compatibility before deployment
