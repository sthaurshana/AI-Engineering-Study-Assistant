
import os
import chromadb
from google import genai
from dotenv import load_dotenv

# Load Gemini API key
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Create ChromaDB database
chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = chroma_client.get_or_create_collection(
    name="study_notes"
)


# Step 1: Split text into small chunks
def split_text(text, chunk_size=500, overlap=50):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# Step 2: Generate embeddings using Gemini
def create_embedding(text, task_type):

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
        config={
            "task_type": task_type,
            "output_dimensionality": 768
        }
    )

    return response.embeddings[0].values


# Step 3: Store PDF chunks in ChromaDB
def store_pdf(text):

    chunks = split_text(text)

    if not chunks:
        raise ValueError("No readable text found in the PDF.")

    # Remove previous notes
    existing = collection.get()

    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    embeddings = []

    for chunk in chunks:
        embedding = create_embedding(
            chunk,
            "RETRIEVAL_DOCUMENT"
        )

        embeddings.append(embedding)

    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings
    )

    return len(chunks)


# Step 4: Retrieve relevant notes
def retrieve_notes(question, number=3):

    question_embedding = create_embedding(
        question,
        "RETRIEVAL_QUERY"
    )

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(number, collection.count())
    )

    return results["documents"][0]
