import re

# Job Description (you can change later)
job_desc = """
Machine Learning Engineer with skills in Python, Machine Learning, Data Analysis, Pandas
"""

# Convert job skills into words
job_skills = set(job_desc.lower().split())

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    return text

# Main function
def analyze_resume(text):
    text = clean_text(text)
    words = set(text.split())

    matched = words.intersection(job_skills)
    missing = job_skills - words

    score = len(matched)

    return score, matched, missing