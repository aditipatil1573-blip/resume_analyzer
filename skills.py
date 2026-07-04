skills_db = [
    "python",
    "machine learning",
    "deep learning",
    "nlp",
    "sql",
    "fastapi",
    "streamlit",
    "docker",
    "aws",
    "git",
    "langchain",
    "rag",
    "genai",
    "tensorflow",
    "pytorch"
]

def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)

    return found_skills