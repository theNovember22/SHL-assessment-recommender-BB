import pandas as pd

from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load CSV
df = pd.read_csv("shl_assessments.csv")
df = df.fillna("")

documents = []

for _, row in df.iterrows():

    content = f"""
Assessment Name: {row['name']}

Duration: {row['duration']}

Test Type: {row['test_type']}

Remote Testing: {row['remote_testing']}

Adaptive IRT: {row['adaptive_irt']}
"""

    documents.append(
        Document(
            page_content=content,
            metadata={
                "name": row["name"],
                "url": row["url"],
                "duration": row["duration"],
                "test_type": row["test_type"],
                "remote_testing": row["remote_testing"],
                "adaptive_irt": row["adaptive_irt"],
            },
        )
    )

print(f"Loaded {len(documents)} assessments")

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.from_documents(
    documents,
    embedding
)

db.save_local("vectorstore")

print("✅ FAISS index created successfully!")