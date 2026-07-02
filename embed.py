import json

from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

with open("data/shl_product_catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

documents = []

for item in catalog:

    text = f"""
Assessment Name: {item.get("name","")}

Description:
{item.get("description","")}

Job Levels:
{", ".join(item.get("job_levels", []))}

Categories:
{", ".join(item.get("keys", []))}

Languages:
{", ".join(item.get("languages", []))}

Duration:
{item.get("duration","")}

Remote Testing:
{item.get("remote","")}

Adaptive:
{item.get("adaptive","")}
"""

    documents.append(
        Document(
            page_content=text,
            metadata={
                "name": item.get("name", ""),
                "url": item.get("link", ""),
                "duration": item.get("duration", ""),
                "test_type": ", ".join(item.get("keys", [])),
                "remote_testing": item.get("remote", ""),
                "adaptive_irt": item.get("adaptive", ""),
                "description": item.get("description", ""),
                "job_levels": item.get("job_levels", []),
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

print("✅ FAISS rebuilt successfully.")