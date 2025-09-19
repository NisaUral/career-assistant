import os
from dotenv import load_dotenv
from openai import OpenAI
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from typing import List, Dict, Any

# Load .env and initialize OpenAI client
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load existing vector store
def load_vector_store(path: str = "chroma_db", collection: str = "kariyer") -> Chroma:
    embeddings = OpenAIEmbeddings()
    return Chroma(persist_directory=path, embedding_function=embeddings, collection_name=collection)

vectordb = load_vector_store()
retriever = vectordb.as_retriever(search_kwargs={"k": 3})

def evaluate_mbti(answers: List[str]) -> Dict[str, Any]:
    """
    Derives MBTI type and recommends 3 careers with bullet‑point skills.
    Returns type, raw formatted text, and list of recommendations.
    """
    prompt = (
        "Kullanıcının MBTI test cevapları:\n"
        + "\n".join(f"{i+1}. {ans}" for i, ans in enumerate(answers))
        + "\n\n1) Karakter tipini belirtin.\n"
        + "2) Bu tipe uygun 3 meslek önerin ve her meslek altına madde madde yetenekleri yazın."
    )
    # RAG: en ilgili doküman parçalarını çek
    docs = retriever.get_relevant_documents(prompt)
    context = "\n\n".join(d.page_content for d in docs)

    messages = [
        {"role": "system", "content": "Sen bir kariyer danışmanı asistanısın."},
        {"role": "system", "content": context},
        {"role": "user",   "content": prompt}
    ]
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7,
        max_tokens=600
    )
    text = resp.choices[0].message.content.strip()
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    mbti_type = lines[0] if lines else ""
    rec_lines = lines[1:]

    return {
        "type": mbti_type,
        "formatted": text,
        "recommendations": rec_lines
    }


def recommend_profile(interests: str, skills: str, experience: str = "") -> Dict[str, Any]:
    """
    Recommends 3 careers based on profile, each with bullet-point skills.
    Returns both raw formatted text and list of recommendation lines.
    """
    prompt = f"İlgi alanları: {interests}\nYetenekler: {skills}\n"
    if experience:
        prompt += f"Ek bilgiler: {experience}\n"
    prompt += "\n10 meslek önerin ve her meslek altına madde madde 2-3 yetenek yazın."
    docs = retriever.get_relevant_documents(prompt)
    context = "\n\n".join(d.page_content for d in docs)
    messages = [
        {"role": "system", "content": "Sen bir meslek öneri asistanısın."},
        {"role": "system", "content": context},
        {"role": "user",   "content": prompt}
    ]
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7,
        max_tokens=400
    )
    text = resp.choices[0].message.content.strip()
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    return {"formatted": text, "recommendations": lines}
