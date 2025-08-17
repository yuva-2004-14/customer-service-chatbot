from __future__ import annotations
import os
import joblib
import numpy as np
import pandas as pd
from typing import Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class FAQModel:
    def __init__(self, vectorizer: TfidfVectorizer, matrix, questions, answers):
        self.vectorizer = vectorizer
        self.matrix = matrix
        self.questions = questions
        self.answers = answers

    @classmethod
    def train_from_csv(cls, csv_path: str) -> 'FAQModel':
        df = pd.read_csv(csv_path)
        questions = df['question'].fillna("").tolist()
        answers = df['answer'].fillna("").tolist()
        vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1,2), min_df=1)
        matrix = vectorizer.fit_transform(questions)
        return cls(vectorizer, matrix, questions, answers)

    def save(self, folder: str):
        os.makedirs(folder, exist_ok=True)
        joblib.dump(self.vectorizer, os.path.join(folder, 'tfidf_vectorizer.joblib'))
        joblib.dump(self.matrix, os.path.join(folder, 'faq_matrix.joblib'))
        joblib.dump({'questions': self.questions, 'answers': self.answers}, os.path.join(folder, 'faq_qna.joblib'))

    @classmethod
    def load(cls, folder: str) -> 'FAQModel':
        vectorizer = joblib.load(os.path.join(folder, 'tfidf_vectorizer.joblib'))
        matrix = joblib.load(os.path.join(folder, 'faq_matrix.joblib'))
        qa = joblib.load(os.path.join(folder, 'faq_qna.joblib'))
        return cls(vectorizer, matrix, qa['questions'], qa['answers'])

    def best_match(self, query: str) -> Tuple[int, float]:
        vec = self.vectorizer.transform([query])
        sims = cosine_similarity(vec, self.matrix)[0]
        idx = int(np.argmax(sims))
        return idx, float(sims[idx])

    def top_k(self, query: str, k=3):
        vec = self.vectorizer.transform([query])
        sims = cosine_similarity(vec, self.matrix)[0]
        order = np.argsort(-sims)[:k]
        return [(int(i), float(sims[i]), self.questions[int(i)], self.answers[int(i)]) for i in order]
