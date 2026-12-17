# Personality-Based AI Study Assistant with RAG

## Project Description
The AI Engineering Study Assistant is a chatbot designed to help Computer Engineering students understand their study materials. Students can upload PDF notes, ask questions, and receive answers in simple English.

The system uses Generative AI and Retrieval-Augmented Generation (RAG) to answer questions based on uploaded study notes.

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- ChromaDB
- Gemini Embeddings
- RAGAS
- PyPDF

## Main Features
1. AI chatbot with a custom personality.
2. Conversation memory during a session.
3. Chat history during a session.
4. PDF upload and text extraction.
5. Text chunking and embedding generation.
6. Vector storage using ChromaDB.
7. RAG-based question answering.
8. PDF summarization.
9. RAGAS-based evaluation.

## System Architecture
1. User uploads a PDF.
2. The system extracts text from the PDF.
3. The text is divided into smaller chunks.
4. Gemini generates embeddings for the chunks.
5. ChromaDB stores the embeddings.
6. When the user asks a question, relevant chunks are retrieved.
7. Gemini generates an answer using the retrieved information.
8. The answer is displayed through the Streamlit interface.

## RAGAS Evaluation Results

| Metric | Score |
|---|---:|
| Faithfulness | 1.00 |
| Context Precision | 0.80 |
| Context Recall | 1.00 |

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

Add your Gemini API key to a `.env` file:

```text
GEMINI_API_KEY=your_api_key_here
```

## Run the Project

```bash
python -m streamlit run app.py
```

## Project Goal
The goal is to make engineering study easier by helping students understand their notes through an AI-powered study assistant.