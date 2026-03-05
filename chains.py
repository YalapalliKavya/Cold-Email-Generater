import os
import pandas as pd
from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.documents import Document

load_dotenv()



# ========== LOAD LLM ==========
def load_llm():
    import os
    key = "GROQ_API_KEY"
    print("KEY BEING USED:", key)
    print("ENV KEY:", os.getenv("GROQ_API_KEY"))

    return ChatGroq(
        groq_api_key=key,
        model_name="llama-3.3-70b-versatile"
    )





# ========== CREATE VECTOR DB ==========
def create_vector_db():
    df = pd.read_csv("portfolio.csv")

    documents = []

    for _, row in df.iterrows():
        content = f"""
        Tech Stack: {row['tech_stack']}
        Use Case: {row['use_case']}
        Results: {row['results']}
        Link: {row['link']}
        """
        documents.append(Document(page_content=content))

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectordb = FAISS.from_documents(documents, embeddings)

    return vectordb



# ========== RETRIEVE BEST MATCH ==========
def retrieve_case_study(query):
    vectordb = create_vector_db()
    results = vectordb.similarity_search(query, k=1)

    document = results[0]
    score = 0.9  # assume high match

    return document.page_content, score



# ========== GENERATE EMAIL ==========
def generate_email(job_description, case_study, score, tone="Professional"):

    llm = load_llm()

    if score > 0.5:
        case_section = f"""
        We recently worked on a similar project:
        {case_study}
        """
    else:
        case_section = """
        While we don't have an identical case study,
        our team has extensive experience solving similar challenges.
        """

    prompt = PromptTemplate(
        input_variables=["job_description", "case_section", "tone"],
        template="""
You are a Sales Development Representative at AtliQ Technologies.

Write a {tone} cold email.

Job Description:
{job_description}

Relevant Experience:
{case_section}

Rules:
- Keep it under 150 words
- Make it personalized
- End with a clear CTA
"""
    )

    chain = prompt | llm

    response = chain.invoke({
        "job_description": job_description,
        "case_section": case_section,
        "tone": tone
    })

    return response.content

