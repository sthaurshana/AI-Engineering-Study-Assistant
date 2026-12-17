
import os
import pandas as pd
from dotenv import load_dotenv
from google import genai
from datasets import Dataset
from ragas import evaluate
from ragas.llms import llm_factory
from ragas.metrics import (
    Faithfulness,
    ContextPrecision,
    ContextRecall
)

from rag import retrieve_notes
from chatbot import get_response

# Load Gemini API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Gemini model for evaluation
evaluator_llm = llm_factory(
    "gemini-3.5-flash-lite",
    provider="google",
    client=client
)

# Questions and reference answers from the PDF
test_data = [
    {
        "question": "What is fixed cost?",
        "reference": "Fixed costs are expenses that remain the same no matter how much a company produces. Examples include rent, property tax and insurance."
    },
    {
        "question": "What is variable cost?",
        "reference": "Variable costs change based on how much a company produces and sells. Examples include labour, raw materials and transportation expenditure."
    },
    {
        "question": "What is prime cost and what are its elements?",
        "reference": "Prime cost is the aggregate of direct material cost, direct labour cost and direct expenses."
    },
    {
        "question": "What is indirect cost?",
        "reference": "Indirect costs are related to a particular object but cannot be traced to a specific unit of production. They include indirect material, indirect labour and indirect expenses."
    },
    {
        "question": "What is non-manufacturing cost?",
        "reference": "Non-manufacturing cost includes costs associated with activities carried out in support of manufacturing operations, such as research and development, selling and marketing, distribution and administrative work."
    }
]

questions = []
answers = []
contexts = []
references = []

print("Starting chatbot evaluation...")

# Get chatbot answers and retrieved notes
for item in test_data:

    question = item["question"]

    print("\nTesting:", question)

    retrieved_chunks = retrieve_notes(question)

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
    Answer using only the following study notes.
    If the answer is not available, say so.

    STUDY NOTES:
    {context}

    QUESTION:
    {question}
    """

    answer = get_response(prompt, [])

    questions.append(question)
    answers.append(answer)
    contexts.append(retrieved_chunks)
    references.append(item["reference"])

    print("Answer generated.")

# Prepare dataset for RAGAS
data = {
    "question": questions,
    "answer": answers,
    "contexts": contexts,
    "ground_truth": references
}

dataset = Dataset.from_dict(data)

# RAGAS evaluation metrics
metrics = [
    Faithfulness(llm=evaluator_llm),
    ContextPrecision(llm=evaluator_llm),
    ContextRecall(llm=evaluator_llm)
]

print("\nRunning RAGAS evaluation. Please wait...")

# Evaluate chatbot
results = evaluate(
    dataset=dataset,
    metrics=metrics
)

# Display results
print("\nRAGAS Evaluation Results:")
print(results)

# Save results to CSV
results_df = results.to_pandas()
results_df.to_csv("ragas_results.csv", index=False)

print("\nEvaluation completed!")
print("Results saved in ragas_results.csv")
