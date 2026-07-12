# Scratchpad for Flask resume parser, TF-IDF similarity, and LLM feedback utilities
SUPPORTED_FORMATS = ('pdf', 'docx', 'txt')
def clean_extracted_text(text: str) -> str:
    return ' '.join(str(text or '').lower().split())
