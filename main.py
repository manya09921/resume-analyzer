import os
import re
from werkzeug.utils import secure_filename
from flask import Flask, request, render_template
from PyPDF2 import PdfReader
import docx2txt
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity
from llm_feedback import generate_feedback
import requests
import numpy as np
import time
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

HF_API_TOKEN = os.environ.get("HF_API_TOKEN")
HF_EMBEDDING_URL = "https://router.huggingface.co/hf-inference/models/sentence-transformers/all-MiniLM-L6-v2/pipeline/feature-extraction"

def get_embeddings(texts, retries=3):
    headers = {"Authorization": f"Bearer {HF_API_TOKEN}"}
    for attempt in range(retries):
        try:
            response = requests.post(
                HF_EMBEDDING_URL,
                headers=headers,
                json={"inputs": texts, "options": {"wait_for_model": True}},
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            embeddings = []
            for item in data:
                arr = np.array(item)
                if arr.ndim == 2:
                    arr = arr.mean(axis=0)
                embeddings.append(arr)
            return embeddings
        except Exception as e:
            print(f"HF embedding attempt {attempt+1} failed: {e}")
            time.sleep(2)
    return [np.zeros(384) for _ in texts]

def cosine_sim(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

def extract_pdf(file_path):
    text=""
    with open(file_path, 'rb') as file:
        reader = PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() or ""
        return text

def extract_docx(file_path):
    return docx2txt.process(file_path)

def extract_txt(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def extract_text(file_path):
    if file_path.endswith('.pdf'):
        return extract_pdf(file_path)
    elif file_path.endswith('.docx'):
        return extract_docx(file_path)
    elif file_path.endswith('.txt'):
        return extract_txt(file_path)
    else:
        return ""
def tokenize(text):
    words = re.findall(r'\b[a-zA-Z][a-zA-Z0-9\+\#\.]*\b', text.lower())
    return set(w for w in words if w not in ENGLISH_STOP_WORDS and len(w) > 1)

@app.route('/')
def matchresume():
    return render_template('matchresume.html')
@app.route('/matcher',methods=['GET','POST'])
def matcher():
    if request.method =='POST':
        job_description= request.form.get('job_description')
        resume_files = request.files.getlist('resumes')

        resumes = []
        filenames = []
        for resume_file in resume_files:
            if resume_file.filename == '':
                continue

            filename = secure_filename(resume_file.filename)

            filepath = os.path.join(app.config['UPLOAD_FOLDER'],filename)

            resume_file.save(filepath)

            resume_text = extract_text(filepath)

            resumes.append(resume_text)
            filenames.append(resume_file.filename)
            os.remove(filepath)
        if not resumes or not job_description:
            return render_template(
                'matchresume.html',
                message="Please upload resumes and enter job description"
            )
        vectorizer = TfidfVectorizer(stop_words='english')

        vectors = vectorizer.fit_transform(
            [job_description] + resumes
        )

        vectors = vectors.toarray()

        job_vector = vectors[0]
        resume_vectors = vectors[1:]

        similarities = cosine_similarity(
            [job_vector],
            resume_vectors
        )[0]
        feedbacks = []

        results = []

        jd_embedding = get_embeddings([job_description])[0]
        blended_scores = []

        for i, score in enumerate(similarities):
            jd_words = tokenize(job_description)
            resume_words = tokenize(resumes[i])
            matched_keywords = sorted(jd_words & resume_words)[:10]
            missing_keywords = sorted(jd_words - resume_words)[:10]
            chunks = [resumes[i][j:j + 800] for j in range(0, len(resumes[i]), 800)]
            if not chunks:
                chunks = [resumes[i]]
            chunk_embeddings = get_embeddings(chunks)
            chunk_scores = [cosine_sim(jd_embedding, ce) for ce in chunk_embeddings]
            chunk_scores.sort(reverse=True)
            top_k = min(3, len(chunk_scores))
            semantic_score = sum(chunk_scores[:top_k]) / top_k
            score = (0.4 * score) + (0.6 * semantic_score)
            feedback = generate_feedback(
                resume_text=resumes[i],
                job_description=job_description,
                match_score=float(score),
                matched_keywords=matched_keywords,
                missing_keywords=missing_keywords
            )
            feedbacks.append(feedback)
            results.append({
                "filename": filenames[i],
                "score": round(score * 100, 2)
            })
            blended_scores.append(score)

        MIN_BATCH_FOR_NORMALIZATION = 5

        if len(blended_scores) >= MIN_BATCH_FOR_NORMALIZATION:
            min_score = min(blended_scores)
            max_score = max(blended_scores)
            if max_score > min_score:
                blended_scores = [(s - min_score) / (max_score - min_score) for s in blended_scores]
            else:
                blended_scores = [1.0 for _ in blended_scores]

        for idx, r in enumerate(results):
            r["score"] = round(blended_scores[idx] * 100, 2)
        results.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        top_n = min(3, len(blended_scores))
        top_indices = sorted(range(len(blended_scores)), key=lambda i: blended_scores[i], reverse=True)[:top_n]
        top_resumes = [filenames[i] for i in top_indices]
        similarity_score = [round(blended_scores[i] * 100, 2) for i in top_indices]

        return render_template(
            'matchresume.html',
            message= "Resume matching completed successfully. ", top_resumes=top_resumes,
            similarity_score=similarity_score,
            feedbacks=feedbacks
        )
    return render_template('matchresume.html')

if __name__ == '__main__':
    app.run(debug=True)